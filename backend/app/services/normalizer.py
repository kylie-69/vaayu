from datetime import datetime, timezone
from typing import Any


def _number(value: Any) -> float | None:
    if value is None or str(value).strip() in {"", "-", "NA", "N/A"}:
        return None
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if result >= 0 else None


def normalize_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    retrieved_at = datetime.now(timezone.utc).isoformat()
    normalized = []

    for row in records:
        normalized.append({
            "source": "CPCB via data.gov.in",
            "retrieved_at_utc": retrieved_at,
            "country": row.get("country"),
            "state": row.get("state"),
            "city": row.get("city"),
            "station": row.get("station"),
            "latitude": _number(row.get("latitude")),
            "longitude": _number(row.get("longitude")),
            "last_update": row.get("last_update"),
            "pollutant": row.get("pollutant_id"),
            "minimum": _number(row.get("pollutant_min")),
            "maximum": _number(row.get("pollutant_max")),
            "average": _number(row.get("pollutant_avg")),
        })

    return normalized
