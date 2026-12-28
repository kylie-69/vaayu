from datetime import datetime, timezone, tzinfo
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from math import asin, cos, radians, sin, sqrt
from typing import Any

WEATHER_FIELDS = (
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


def parse_timestamp(
    value: str | None, default_timezone: tzinfo = timezone.utc
) -> datetime | None:
    if not value or not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=default_timezone)
    return parsed.astimezone(timezone.utc)


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    earth_radius_km = 6371.0088
    lat_delta = radians(lat2 - lat1)
    lon_delta = radians(lon2 - lon1)
    value = (
        sin(lat_delta / 2) ** 2
        + cos(radians(lat1)) * cos(radians(lat2)) * sin(lon_delta / 2) ** 2
    )
    return 2 * earth_radius_km * asin(sqrt(min(1.0, value)))


def align_station_weather(
    stations: list[dict[str, Any]],
    weather: dict[str, Any],
    max_time_difference_minutes: int = 30,
) -> dict[str, Any]:
    location = weather.get("location") or {}
    grid_lat = location.get("grid_latitude")
    grid_lon = location.get("grid_longitude")
    weather_records = weather.get("records") or []

    weather_timezone = weather.get("timezone") or "UTC"
    try:
        default_weather_timezone = ZoneInfo(weather_timezone)
    except ZoneInfoNotFoundError:
        default_weather_timezone = timezone.utc

    parsed_weather = []
    for record in weather_records:
        timestamp = parse_timestamp(record.get("time"), default_weather_timezone)
        if timestamp is not None:
            parsed_weather.append((timestamp, record))

    aligned = []
    unmatched = 0

    for station in stations:
        station_time = parse_timestamp(station.get("observation_time"))
        match = None
        difference_minutes = None

        if station_time is not None and parsed_weather:
            candidate_time, candidate_record = min(
                parsed_weather,
                key=lambda item: abs((item[0] - station_time).total_seconds()),
            )
            candidate_difference = abs(
                (candidate_time - station_time).total_seconds()
            ) / 60
            if candidate_difference <= max_time_difference_minutes:
                match = candidate_record
                difference_minutes = round(candidate_difference, 2)

        station_lat = station.get("latitude")
        station_lon = station.get("longitude")
        distance_km = None
        if (
            isinstance(station_lat, (int, float))
            and isinstance(station_lon, (int, float))
            and isinstance(grid_lat, (int, float))
            and isinstance(grid_lon, (int, float))
        ):
            distance_km = round(
                haversine_km(station_lat, station_lon, grid_lat, grid_lon), 2
            )

        if match is None:
            unmatched += 1
            weather_values = {field: None for field in WEATHER_FIELDS}
            matched_time = None
            status = "unmatched"
        else:
            weather_values = {
                field: match.get(field) for field in WEATHER_FIELDS
            }
            matched_time = match.get("time")
            status = "matched"

        aligned.append({
            "station_id": station.get("station_id"),
            "station_name": station.get("station_name"),
            "city": station.get("city"),
            "latitude": station_lat,
            "longitude": station_lon,
            "observation_time": station.get("observation_time"),
            "aqi": station.get("aqi"),
            "aqi_band": station.get("aqi_band"),
            "pollutants": station.get("pollutants", {}),
            "weather_match": {
                "status": status,
                "weather_valid_time": matched_time,
                "time_difference_minutes": difference_minutes,
                "distance_to_weather_grid_km": distance_km,
                "weather_grid_latitude": grid_lat,
                "weather_grid_longitude": grid_lon,
                "values": weather_values,
            },
        })

    return {
        "source": "VAAYU timestamp alignment",
        "station_count": len(aligned),
        "matched_count": len(aligned) - unmatched,
        "unmatched_count": unmatched,
        "max_time_difference_minutes": max_time_difference_minutes,
        "weather_source": weather.get("source"),
        "weather_timezone": weather.get("timezone"),
        "spatial_notice": (
            "All stations are paired with one central-Delhi Open-Meteo model "
            "grid cell. Distance is reported; these weather values are not "
            "station-local measurements. Use per-station or regional grid "
            "sampling before making fine-scale spatial claims."
        ),
        "records": aligned,
    }
