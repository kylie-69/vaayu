import logging
import os
from datetime import datetime
from typing import Any

import httpx

logger = logging.getLogger(__name__)

BASE_URL = "https://api.openaq.org/v3"
# Bounding box covering Delhi NCR: west, south, east, north.
NCR_BBOX = "76.5,27.5,78.5,29.5"
MAX_LOCATIONS = 40


class DataSourceError(RuntimeError):
    """Raised when the OpenAQ air-quality feed cannot be queried."""


def _utc_timestamp(value: Any) -> str | None:
    if isinstance(value, dict):
        return value.get("utc") or value.get("local")
    return value if isinstance(value, str) else None


def _latest_by_parameter(records: list[dict[str, Any]]) -> tuple[dict[str, Any], str | None]:
    pollutants: dict[str, Any] = {}
    timestamps: list[str] = []
    for record in records:
        parameter = record.get("parameter") or {}
        name = parameter.get("name") or parameter.get("displayName")
        if not name or record.get("value") is None:
            continue
        pollutants[str(name).lower()] = {
            "value": record["value"],
            "unit": parameter.get("units"),
        }
        timestamp = _utc_timestamp(record.get("datetime"))
        if timestamp:
            timestamps.append(timestamp)
    return pollutants, max(timestamps) if timestamps else None


def fetch_air_quality(city: str = "Delhi NCR") -> dict[str, Any]:
    api_key = os.getenv("OPENAQ_API_KEY")
    if not api_key:
        raise DataSourceError("OPENAQ_API_KEY is not configured.")

    headers = {
        "X-API-Key": api_key,
        "User-Agent": "VAAYU-AirQuality-Research/0.1",
    }
    try:
        with httpx.Client(base_url=BASE_URL, timeout=25.0, headers=headers) as client:
            response = client.get(
                "/locations",
                params={"bbox": NCR_BBOX, "iso": "IN", "limit": MAX_LOCATIONS, "page": 1},
            )
            response.raise_for_status()
            payload = response.json()
            locations = payload.get("results", []) if isinstance(payload, dict) else []
            if not isinstance(locations, list):
                raise DataSourceError("OpenAQ locations response did not contain a results list.")

            stations = []
            for location in locations[:MAX_LOCATIONS]:
                if not isinstance(location, dict) or not location.get("id"):
                    continue
                latest_response = client.get(f"/locations/{location['id']}/latest", params={"limit": 100})
                latest_response.raise_for_status()
                latest_payload = latest_response.json()
                latest = latest_payload.get("results", []) if isinstance(latest_payload, dict) else []
                pollutants, observed_at = _latest_by_parameter(
                    [item for item in latest if isinstance(item, dict)]
                )
                coordinates = location.get("coordinates") or {}
                provider = location.get("provider") or {}
                country = location.get("country") or {}
                stations.append({
                    "id": str(location["id"]),
                    "provider": provider.get("name"),
                    "name": location.get("name"),
                    "city": location.get("locality") or location.get("name"),
                    "state": country.get("name"),
                    "lat": coordinates.get("latitude"),
                    "lon": coordinates.get("longitude"),
                    # OpenAQ reports physical pollutant concentrations, not AQI.
                    "aqi": None,
                    "band": None,
                    "ts": observed_at,
                    "pollutants": pollutants,
                })
    except (httpx.HTTPError, ValueError, KeyError) as exc:
        logger.exception("OpenAQ request failed (%s)", type(exc).__name__)
        if isinstance(exc, httpx.HTTPStatusError):
            detail = f"HTTP {exc.response.status_code}"
        else:
            detail = f"{type(exc).__name__}: {exc}"
        raise DataSourceError(f"Could not retrieve OpenAQ air-quality data ({detail}).") from exc

    return {
        "source": "OpenAQ API v3",
        "source_url": f"{BASE_URL}/locations",
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "station_count": len(stations),
        "stations": stations,
    }
