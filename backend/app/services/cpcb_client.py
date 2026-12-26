import os
from typing import Any

import httpx
from dotenv import load_dotenv

load_dotenv()

RESOURCE_URL = "https://api.data.gov.in/resource/3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69"


class DataSourceError(RuntimeError):
    """Raised when the upstream air-quality source cannot be queried."""


def fetch_air_quality(city: str = "Delhi", limit: int = 1000) -> list[dict[str, Any]]:
    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:
        raise DataSourceError(
            "DATA_GOV_IN_API_KEY is missing. Add your data.gov.in API key to backend/.env."
        )

    params = {
        "api-key": api_key,
        "format": "json",
        "filters[city]": city,
        "limit": min(max(limit, 1), 1000),
        "offset": 0,
    }

    try:
        with httpx.Client(timeout=25.0) as client:
            response = client.get(RESOURCE_URL, params=params)
            response.raise_for_status()
            payload = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        raise DataSourceError(f"Could not retrieve air-quality data: {exc}") from exc

    records = payload.get("records")
    if not isinstance(records, list):
        raise DataSourceError("The upstream response did not contain a records list.")

    return records
