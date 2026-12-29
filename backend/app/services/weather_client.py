import logging
from typing import Any

import httpx

logger = logging.getLogger(__name__)

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
HOURLY_VARIABLES = (
    "temperature_2m",
    "relative_humidity_2m",
    "dew_point_2m",
    "wind_speed_10m",
    "wind_direction_10m",
    "surface_pressure",
    "precipitation",
    "cloud_cover",
    "boundary_layer_height",
    "shortwave_radiation",
)


class DataSourceError(RuntimeError):
    """Raised when the weather forecast provider cannot be queried."""


def normalize_hourly(hourly: dict[str, Any]) -> list[dict[str, Any]]:
    times = hourly.get("time")
    if not isinstance(times, list):
        raise DataSourceError("The Open-Meteo response did not contain hourly timestamps.")

    records = []
    for index, timestamp in enumerate(times):
        record = {"time": timestamp}
        for variable in HOURLY_VARIABLES:
            values = hourly.get(variable)
            record[variable] = (
                values[index]
                if isinstance(values, list) and index < len(values)
                else None
            )
        records.append(record)
    return records


def fetch_weather_forecast(
    latitude: float = 28.6139,
    longitude: float = 77.2090,
    forecast_hours: int = 72,
    past_hours: int = 0,
) -> dict[str, Any]:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": ",".join(HOURLY_VARIABLES),
        "forecast_hours": forecast_hours,
        "timezone": "Asia/Kolkata",
        "wind_speed_unit": "ms",
    }
    if past_hours > 0:
        params["past_hours"] = past_hours

    try:
        with httpx.Client(
            timeout=25.0,
            headers={"User-Agent": "VAAYU-Weather-Research/0.1"},
        ) as client:
            response = client.get(FORECAST_URL, params=params)
            response.raise_for_status()
            payload = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        logger.exception("Open-Meteo forecast request failed (%s)", type(exc).__name__)
        if isinstance(exc, httpx.HTTPStatusError):
            detail = f"HTTP {exc.response.status_code}"
        else:
            detail = f"{type(exc).__name__}: {exc}"
        raise DataSourceError(f"Could not retrieve the Open-Meteo forecast ({detail}).") from exc

    if not isinstance(payload, dict) or not isinstance(payload.get("hourly"), dict):
        raise DataSourceError("The Open-Meteo response did not contain hourly forecast data.")

    return {
        "source": "Open-Meteo Forecast API",
        "source_url": FORECAST_URL,
        "location": {
            "requested_latitude": latitude,
            "requested_longitude": longitude,
            "grid_latitude": payload.get("latitude"),
            "grid_longitude": payload.get("longitude"),
            "elevation_m": payload.get("elevation"),
        },
        "timezone": payload.get("timezone"),
        "timezone_abbreviation": payload.get("timezone_abbreviation"),
        "forecast_hours": forecast_hours,
        "past_hours": past_hours,
        "units": payload.get("hourly_units", {}),
        "records": normalize_hourly(payload["hourly"]),
        "generation_time_ms": payload.get("generationtime_ms"),
        "notice": (
            "These are numerical weather-model forecast fields from Open-Meteo, "
            "not local station observations. Boundary-layer height is a model "
            "diagnostic and must not be interpreted as a measured inversion strength."
        ),
    }
