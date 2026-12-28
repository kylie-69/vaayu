import logging
from typing import Any

import httpx

logger = logging.getLogger(__name__)

LEADERBOARD_URL = "https://oaq.pages.dev/index.json"

# NCR cities/districts represented in the public station feed.
NCR_CITIES = {
    "delhi", "new delhi", "gurugram", "gurgaon", "faridabad",
    "ghaziabad", "noida", "greater noida", "gautam buddha nagar",
    "meerut", "baghpat", "hapur", "bulandshahr", "muzaffarnagar",
    "shamli", "sonipat", "sonepat", "panipat", "rohtak",
    "jhajjar", "rewari", "palwal", "nuh", "alwar", "bhiwadi",
}


class DataSourceError(RuntimeError):
    """Raised when the public air-quality feed cannot be queried."""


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


def fetch_air_quality(city: str = "Delhi NCR") -> dict[str, Any]:
    try:
        with httpx.Client(
            timeout=25.0,
            headers={"User-Agent": "VAAYU-AirQuality-Research/0.1"},
        ) as client:
            response = client.get(LEADERBOARD_URL)
            response.raise_for_status()
            payload = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        logger.exception("OAQ snapshot request failed (%s)", type(exc).__name__)
        if isinstance(exc, httpx.HTTPStatusError):
            detail = f"HTTP {exc.response.status_code}"
        else:
            detail = f"{type(exc).__name__}: {exc}"
        raise DataSourceError(f"Could not retrieve the OAQ air-quality snapshot ({detail}).") from exc

    if not isinstance(payload, dict):
        raise DataSourceError("The OAQ response was not a JSON object.")

    stations = payload.get("stations")
    if not isinstance(stations, list):
        raise DataSourceError("The OAQ response did not contain a stations list.")

    valid_stations = [station for station in stations if isinstance(station, dict)]
    filtered = filter_stations(valid_stations, city)

    return {
        "source": "OAQ Data Broker mirror (CPCB / Airnet / Aurassure)",
        "source_url": LEADERBOARD_URL,
        "generated_at": payload.get("generated_at"),
        "station_count": len(filtered),
        "stations": filtered,
    }
