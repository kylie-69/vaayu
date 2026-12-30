import logging
import time
from datetime import datetime, timezone
from typing import Any
from zoneinfo import ZoneInfo

import httpx

logger = logging.getLogger(__name__)

LEADERBOARD_URL = "https://oaq.pages.dev/index.json"
CPCB_API_URL = "https://api.dharun.dev/v1/air-quality"
NCR_CITIES = {
    "delhi", "new delhi", "gurugram", "gurgaon", "faridabad",
    "ghaziabad", "noida", "greater noida", "gautam buddha nagar",
    "meerut", "baghpat", "hapur", "bulandshahr", "muzaffarnagar",
    "shamli", "sonipat", "sonepat", "panipat", "rohtak",
    "jhajjar", "rewari", "palwal", "nuh", "alwar", "bhiwadi",
}
NCR_CPCB_QUERIES = ("Delhi", "Gurugram", "Faridabad", "Ghaziabad", "Noida", "Greater Noida")
POLLUTANT_KEYS = {
    "pm2.5": "pm25", "pm25": "pm25", "pm10": "pm10",
    "no2": "no2", "no₂": "no2", "o3": "o3", "ozone": "o3",
    "so2": "so2", "co": "co", "nh3": "nh3",
}
INDIA_TZ = ZoneInfo("Asia/Kolkata")


class DataSourceError(RuntimeError):
    """Raised when no supported live air-quality source can be queried."""


def filter_stations(stations: list[dict[str, Any]], city: str = "Delhi NCR") -> list[dict[str, Any]]:
    target = city.strip().lower()
    if target in {"delhi ncr", "ncr"}:
        return [
            station for station in stations
            if str(station.get("city") or "").strip().lower() in NCR_CITIES
        ]
    return [
        station for station in stations
        if target in str(station.get("city") or "").strip().lower()
    ]


def _cpcb_timestamp(value: Any) -> str | None:
    if not isinstance(value, str) or not value.strip():
        return None
    raw = value.strip()
    try:
        parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        try:
            parsed = datetime.strptime(raw, "%Y-%m-%d %H:%M").replace(tzinfo=INDIA_TZ)
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=INDIA_TZ)
    return parsed.isoformat()


def normalize_cpcb_station(record: dict[str, Any]) -> dict[str, Any]:
    raw_pollutants = record.get("pollutants") or {}
    pollutants = {}
    if isinstance(raw_pollutants, dict):
        for name, values in raw_pollutants.items():
            key = POLLUTANT_KEYS.get(str(name).strip().lower())
            if not key or not isinstance(values, dict):
                continue
            average = values.get("avg")
            pollutants[key] = average
    station_name = record.get("station") or "Unknown CPCB station"
    return {
        "id": station_name,
        "provider": "CPCB",
        "name": station_name,
        "city": record.get("city"),
        "state": record.get("state"),
        "lat": record.get("latitude"),
        "lon": record.get("longitude"),
        "aqi": record.get("aqi"),
        "band": record.get("category"),
        "ts": _cpcb_timestamp(record.get("updated")),
        "pollutants": pollutants,
    }


def _cpcb_city_queries(city: str) -> tuple[str, ...]:
    target = city.strip().lower()
    if target in {"delhi ncr", "ncr"}:
        return NCR_CPCB_QUERIES
    if target in {"new delhi", "delhi"}:
        return ("Delhi",)
    if target in {"gurgaon", "gurugram"}:
        return ("Gurugram",)
    return (city.strip(),)


def _get_with_retries(
    client: httpx.Client,
    url: str,
    params: dict[str, str],
    attempts: int = 3,
) -> httpx.Response:
    for attempt in range(attempts):
        try:
            response = client.get(url, params=params)
            response.raise_for_status()
            return response
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            retryable = status == 429 or status >= 500
            if not retryable or attempt == attempts - 1:
                raise
        except httpx.TransportError:
            if attempt == attempts - 1:
                raise
        time.sleep(2 ** attempt)
    raise RuntimeError("Air-quality request retry loop exited unexpectedly.")


def _fetch_cpcb_fallback(client: httpx.Client, city: str) -> list[dict[str, Any]]:
    stations = []
    seen = set()
    for city_query in _cpcb_city_queries(city):
        response = _get_with_retries(
            client,
            CPCB_API_URL,
            params={"city": city_query},
        )
        payload = response.json()
        if not isinstance(payload, dict) or not isinstance(payload.get("data"), list):
            raise DataSourceError("CPCB fallback response did not contain a data list.")
        for item in payload["data"]:
            if not isinstance(item, dict):
                continue
            station = normalize_cpcb_station(item)
            if station["id"] not in seen:
                seen.add(station["id"])
                stations.append(station)
    return stations


def fetch_air_quality(city: str = "Delhi NCR") -> dict[str, Any]:
    headers = {"User-Agent": "VAAYU-AirQuality-Research/0.1"}
    primary_error = None
    with httpx.Client(timeout=25.0, headers=headers) as client:
        try:
            response = client.get(LEADERBOARD_URL)
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict) or not isinstance(payload.get("stations"), list):
                raise DataSourceError("OAQ response did not contain a stations list.")
            stations = [item for item in payload["stations"] if isinstance(item, dict)]
            filtered = filter_stations(stations, city)
            if filtered:
                return {
                    "source": "OAQ Data Broker mirror (CPCB / Airnet / Aurassure)",
                    "source_url": LEADERBOARD_URL,
                    "generated_at": payload.get("generated_at"),
                    "station_count": len(filtered),
                    "stations": filtered,
                }
            primary_error = "OAQ returned no stations for the requested city."
        except (httpx.HTTPError, ValueError, DataSourceError) as exc:
            primary_error = str(exc)
            logger.warning("Primary OAQ snapshot unavailable; trying CPCB fallback: %s", primary_error)

        try:
            fallback_stations = _fetch_cpcb_fallback(client, city)
        except (httpx.HTTPError, ValueError, DataSourceError) as exc:
            logger.exception("CPCB fallback request failed (%s)", type(exc).__name__)
            if isinstance(exc, httpx.HTTPStatusError):
                fallback_detail = f"HTTP {exc.response.status_code}"
            else:
                fallback_detail = f"{type(exc).__name__}: {exc}"
            raise DataSourceError(
                f"Air-quality sources unavailable. OAQ: {primary_error}; "
                f"CPCB fallback: {fallback_detail}."
            ) from exc

    filtered = filter_stations(fallback_stations, city)
    if not filtered:
        raise DataSourceError(
            f"Air-quality sources returned no stations for {city}. "
            f"OAQ primary issue: {primary_error}"
        )
    return {
        "source": "CPCB monitoring stations via India API (data.gov.in)",
        "source_url": CPCB_API_URL,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "station_count": len(filtered),
        "stations": filtered,
        "notice": (
            "CPCB station AQI and pollutant sub-index values are sourced from "
            "data.gov.in through the India API. Pollutant avg values are CPCB "
            "sub-indices, not raw concentration measurements."
        ),
    }
