from typing import Any

import httpx

LEADERBOARD_URL = "https://oaq.pages.dev/index.json"

# National Capital Region cities/districts represented in the station feed.
NCR_CITIES = {
    "delhi", "new delhi", "gurugram", "gurgaon", "faridabad",
    "ghaziabad", "noida", "greater noida", "gautam buddha nagar",
    "meerut", "baghpat", "hapur", "bulandshahr", "muzaffarnagar",
    "shamli", "sonipat", "sonepat", "panipat", "rohtak",
    "jhajjar", "rewari", "palwal", "nuh", "alwar", "bhiwadi",
}


class DataSourceError(RuntimeError):
    """Raised when the public air-quality feed cannot be queried."""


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
        raise DataSourceError(f"Could not retrieve the OAQ air-quality snapshot: {exc}") from exc

    stations = payload.get("stations")
    if not isinstance(stations, list):
        raise DataSourceError("The OAQ response did not contain a stations list.")

    if city.strip().lower() in {"delhi ncr", "ncr"}:
        filtered = [
            station for station in stations
            if str(station.get("city", "")).strip().lower() in NCR_CITIES
        ]
    else:
        target = city.strip().lower()
        filtered = [
            station for station in stations
            if target in str(station.get("city", "")).strip().lower()
        ]

    return {
        "source": "OAQ Data Broker mirror (CPCB / Airnet / Aurassure)",
        "source_url": LEADERBOARD_URL,
        "generated_at": payload.get("generated_at"),
        "station_count": len(filtered),
        "stations": filtered,
    }
