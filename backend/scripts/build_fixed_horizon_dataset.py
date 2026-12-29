import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.alignment import parse_timestamp

HORIZONS = (60, 180)
DEFAULT_TOLERANCE_MINUTES = 30
OUTPUT_FIELDS = [
    "station_id", "station_name", "forecast_issued_at_utc",
    "origin_observation_time", "origin_aqi", "origin_observation_age_minutes",
    "horizon_minutes", "forecast_valid_time_utc", "forecast_lead_minutes",
    "target_observation_time", "target_aqi", "target_time_difference_minutes",
    "weather_grid_latitude", "weather_grid_longitude",
    "forecast_temperature_2m", "forecast_relative_humidity_2m",
    "forecast_dew_point_2m", "forecast_wind_speed_10m",
    "forecast_wind_direction_10m", "forecast_surface_pressure",
    "forecast_precipitation", "forecast_cloud_cover",
    "forecast_boundary_layer_height", "forecast_shortwave_radiation",
]

def number(value):
    try:
        return float(value) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None

def load_csv(path):
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def build_fixed_horizon_rows(forecasts, observations, tolerance_minutes=DEFAULT_TOLERANCE_MINUTES):
    by_station = {}
    for row in observations:
        timestamp = parse_timestamp(row.get("observation_time"))
        aqi = number(row.get("aqi"))
        if timestamp is not None and aqi is not None and row.get("station_id"):
            by_station.setdefault(str(row["station_id"]), []).append((timestamp, row, aqi))
    for values in by_station.values():
        values.sort(key=lambda item: item[0])

    output = []
    for forecast in forecasts:
        station_id = str(forecast.get("station_id") or "")
        issued = parse_timestamp(forecast.get("forecast_issued_at_utc"))
        origin = parse_timestamp(forecast.get("origin_observation_time"))
        valid = parse_timestamp(forecast.get("forecast_valid_time"), timezone.utc)
        origin_aqi = number(forecast.get("origin_aqi"))
        if not station_id or issued is None or origin is None or valid is None or origin_aqi is None:
            continue
        # Forecast timestamps from newer archives are UTC. Legacy naive Delhi
        # timestamps are interpreted as Asia/Kolkata for backward compatibility.
        if not forecast.get("forecast_timezone") and forecast.get("forecast_valid_time") and "+" not in forecast["forecast_valid_time"] and "Z" not in forecast["forecast_valid_time"]:
            from zoneinfo import ZoneInfo
            valid = parse_timestamp(forecast["forecast_valid_time"], ZoneInfo("Asia/Kolkata"))
        lead = (valid - issued).total_seconds() / 60
        if lead <= 0:
            continue
        age = (issued - origin).total_seconds() / 60
        weather = {}
        try:
            weather = json.loads(forecast.get("weather_values") or "{}")
            if not isinstance(weather, dict):
                weather = {}
        except (json.JSONDecodeError, TypeError):
            pass
        station_observations = by_station.get(station_id, [])
        for horizon in HORIZONS:
            if abs(lead - horizon) > tolerance_minutes:
                continue
            candidates = [
                item for item in station_observations
                if item[0] > issued and item[0] > origin
                and abs((item[0] - valid).total_seconds()) / 60 <= tolerance_minutes
            ]
            if not candidates:
                continue
            target_time, target_row, target_aqi = min(
                candidates, key=lambda item: abs((item[0] - valid).total_seconds())
            )
            row = {
                "station_id": station_id,
                "station_name": forecast.get("station_name"),
                "forecast_issued_at_utc": issued.isoformat(),
                "origin_observation_time": origin.isoformat(),
                "origin_aqi": origin_aqi,
                "origin_observation_age_minutes": round(age, 2),
                "horizon_minutes": horizon,
                "forecast_valid_time_utc": valid.isoformat(),
                "forecast_lead_minutes": round(lead, 2),
                "target_observation_time": target_time.isoformat(),
                "target_aqi": target_aqi,
                "target_time_difference_minutes": round((target_time - valid).total_seconds() / 60, 2),
                "weather_grid_latitude": forecast.get("weather_grid_latitude"),
                "weather_grid_longitude": forecast.get("weather_grid_longitude"),
            }
            for field in (
                "temperature_2m", "relative_humidity_2m", "dew_point_2m",
                "wind_speed_10m", "wind_direction_10m", "surface_pressure",
                "precipitation", "cloud_cover", "boundary_layer_height",
                "shortwave_radiation",
            ):
                row[f"forecast_{field}"] = number(weather.get(field))
            output.append(row)
    output.sort(key=lambda row: (row["forecast_issued_at_utc"], row["station_id"], row["horizon_minutes"]))
    return output

def write_dataset(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def main():
    parser = argparse.ArgumentParser(description="Build fixed +1h/+3h AQI forecast training rows.")
    parser.add_argument("--forecast-input", default="../../data/history/weather_forecast_history.csv")
    parser.add_argument("--observation-input", default="../../data/history/pollution_weather_history.csv")
    parser.add_argument("--output", default="../../data/processed/fixed_horizon_aqi_dataset.csv")
    parser.add_argument("--tolerance-minutes", type=int, default=DEFAULT_TOLERANCE_MINUTES)
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    paths = [Path(value) for value in (args.forecast_input, args.observation_input, args.output)]
    paths = [path if path.is_absolute() else base / path for path in paths]
    forecasts, observations = load_csv(paths[0]), load_csv(paths[1])
    rows = build_fixed_horizon_rows(forecasts, observations, args.tolerance_minutes)
    write_dataset(paths[2], rows)
    print(f"Forecast vintages read: {len(forecasts)}")
    print(f"AQI observations read: {len(observations)}")
    print(f"Fixed-horizon training rows: {len(rows)}")
    print(f"Output: {paths[2]}")

if __name__ == "__main__":
    main()
