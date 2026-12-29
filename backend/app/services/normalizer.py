from datetime import datetime, timezone
from typing import Any


def normalize_stations(
    stations: list[dict[str, Any]],
    source_time: str | None,
    source_name: str = "OAQ Data Broker mirror",
) -> list[dict[str, Any]]:
    retrieved_at = datetime.now(timezone.utc).isoformat()
    normalized = []

    for station in stations:
        pollutants = station.get("pollutants")
        if not isinstance(pollutants, dict):
            pollutants = {}

        normalized.append({
            "source": source_name,
            "retrieved_at_utc": retrieved_at,
            "source_snapshot_time": source_time,
            "station_id": station.get("id"),
            "provider": station.get("provider"),
            "station_name": station.get("name"),
            "city": station.get("city"),
            "state": station.get("state"),
            "latitude": station.get("lat"),
            "longitude": station.get("lon"),
            "aqi": station.get("aqi"),
            "aqi_band": station.get("band"),
            "observation_time": station.get("ts"),
            "pollutants": pollutants,
        })

    return normalized
