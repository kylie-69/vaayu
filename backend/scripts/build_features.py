import argparse
import csv
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from collections import defaultdict


def parse_number(value):
    try:
        number = float(value)
        return number if math.isfinite(number) else None
    except (TypeError, ValueError):
        return None


def parse_time(value):
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            return parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def rolling_mean(values, window):
    selected = [value for value in values[-window:] if value is not None]
    if not selected:
        return None
    return round(sum(selected) / len(selected), 3)


def engineer_rows(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[str(row.get("station_id") or "unknown")].append(dict(row))

    output = []
    for station_id in sorted(groups):
        station_rows = groups[station_id]
        station_rows.sort(key=lambda row: parse_time(row.get("observation_time")) or datetime.min.replace(tzinfo=timezone.utc))
        history = []
        for row in station_rows:
            timestamp = parse_time(row.get("observation_time"))
            aqi = parse_number(row.get("aqi"))
            try:
                pollutants = json.loads(row.get("pollutants") or "{}")
                if not isinstance(pollutants, dict):
                    pollutants = {}
            except (json.JSONDecodeError, TypeError):
                pollutants = {}
            try:
                weather = json.loads(row.get("weather_values") or "{}")
                if not isinstance(weather, dict):
                    weather = {}
            except (json.JSONDecodeError, TypeError):
                weather = {}

            hour = timestamp.hour if timestamp else None
            weekday = timestamp.weekday() if timestamp else None
            wind_speed = parse_number(weather.get("wind_speed_10m"))
            wind_direction = parse_number(weather.get("wind_direction_10m"))
            direction_radians = math.radians(wind_direction) if wind_direction is not None else None

            row["feature_hour_sin"] = round(math.sin(2 * math.pi * hour / 24), 6) if hour is not None else None
            row["feature_hour_cos"] = round(math.cos(2 * math.pi * hour / 24), 6) if hour is not None else None
            row["feature_weekday_sin"] = round(math.sin(2 * math.pi * weekday / 7), 6) if weekday is not None else None
            row["feature_weekday_cos"] = round(math.cos(2 * math.pi * weekday / 7), 6) if weekday is not None else None
            row["feature_aqi_lag_1"] = history[-1]["aqi"] if len(history) >= 1 else None
            row["feature_aqi_lag_3"] = history[-3]["aqi"] if len(history) >= 3 else None
            row["feature_aqi_rolling_mean_3"] = rolling_mean([item["aqi"] for item in history], 3)
            row["feature_aqi_rolling_mean_6"] = rolling_mean([item["aqi"] for item in history], 6)
            row["feature_pm25"] = parse_number(pollutants.get("pm25", pollutants.get("pm2_5")))
            row["feature_pm10"] = parse_number(pollutants.get("pm10"))
            row["feature_temperature_c"] = parse_number(weather.get("temperature_2m"))
            row["feature_relative_humidity_pct"] = parse_number(weather.get("relative_humidity_2m"))
            row["feature_wind_speed_kmh"] = wind_speed
            row["feature_wind_u_kmh"] = round(-wind_speed * math.sin(direction_radians), 3) if wind_speed is not None and direction_radians is not None else None
            row["feature_wind_v_kmh"] = round(-wind_speed * math.cos(direction_radians), 3) if wind_speed is not None and direction_radians is not None else None
            row["feature_precipitation_mm"] = parse_number(weather.get("precipitation"))
            row["feature_boundary_layer_height_m"] = parse_number(weather.get("boundary_layer_height"))
            row["feature_weather_match"] = 1 if row.get("weather_match_status") == "matched" else 0
            history.append({"aqi": aqi})
            output.append(row)
    return output


def write_feature_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    base_fields = list(rows[0]) if rows else []
    with path.open("w", newline="", encoding="utf-8") as file:
        if not base_fields:
            return
        writer = csv.DictWriter(file, fieldnames=base_fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description="Create leakage-aware features from aligned VAAYU history.")
    parser.add_argument("--input", default="../../data/history/pollution_weather_history.csv")
    parser.add_argument("--output", default="../../data/processed/pollution_weather_features.csv")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    input_path = Path(args.input)
    output_path = Path(args.output)
    if not input_path.is_absolute():
        input_path = base / input_path
    if not output_path.is_absolute():
        output_path = base / output_path
    with input_path.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    features = engineer_rows(rows)
    write_feature_csv(output_path, features)
    print(f"Rows processed: {len(features)}")
    print(f"Feature dataset: {output_path}")


if __name__ == "__main__":
    main()
