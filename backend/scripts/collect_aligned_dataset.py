import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.alignment import align_station_weather
from app.services.normalizer import normalize_stations
from app.services.oaq_client import DataSourceError as AirQualityDataSourceError
from app.services.oaq_client import fetch_air_quality
from app.services.weather_client import DataSourceError as WeatherDataSourceError
from app.services.weather_client import fetch_weather_forecast

FIELDNAMES = [
    "retrieved_at_utc", "air_quality_source", "weather_source",
    "city_filter", "station_id", "station_name", "city", "latitude",
    "longitude", "observation_time", "aqi", "aqi_band", "pollutants",
    "weather_match_status", "weather_valid_time", "time_difference_minutes",
    "weather_grid_latitude", "weather_grid_longitude",
    "distance_to_weather_grid_km", "weather_values",
]


def build_rows(alignment, retrieved_at, city):
    rows = []
    for record in alignment["records"]:
        match = record["weather_match"]
        rows.append({
            "retrieved_at_utc": retrieved_at,
            "air_quality_source": "OAQ Data Broker mirror (CPCB / Airnet / Aurassure)",
            "weather_source": "Open-Meteo Forecast API",
            "city_filter": city,
            "station_id": record.get("station_id"),
            "station_name": record.get("station_name"),
            "city": record.get("city"),
            "latitude": record.get("latitude"),
            "longitude": record.get("longitude"),
            "observation_time": record.get("observation_time"),
            "aqi": record.get("aqi"),
            "aqi_band": record.get("aqi_band"),
            "pollutants": json.dumps(record.get("pollutants") or {}, ensure_ascii=False, sort_keys=True),
            "weather_match_status": match.get("status"),
            "weather_valid_time": match.get("weather_valid_time"),
            "time_difference_minutes": match.get("time_difference_minutes"),
            "weather_grid_latitude": match.get("weather_grid_latitude"),
            "weather_grid_longitude": match.get("weather_grid_longitude"),
            "distance_to_weather_grid_km": match.get("distance_to_weather_grid_km"),
            "weather_values": json.dumps(match.get("values") or {}, ensure_ascii=False, sort_keys=True),
        })
    return rows


def append_unique_rows(output, rows):
    output.parent.mkdir(parents=True, exist_ok=True)
    existing_keys = set()
    if output.exists() and output.stat().st_size:
        with output.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for old in reader:
                existing_keys.add((
                    old.get("station_id"),
                    old.get("observation_time"),
                    old.get("weather_valid_time"),
                    old.get("weather_match_status"),
                ))

    new_rows = []
    for row in rows:
        key = (
            str(row.get("station_id") or ""),
            str(row.get("observation_time") or ""),
            str(row.get("weather_valid_time") or ""),
            str(row.get("weather_match_status") or ""),
        )
        if key in existing_keys:
            continue
        new_rows.append(row)
        existing_keys.add(key)

    write_header = not output.exists() or output.stat().st_size == 0
    if new_rows:
        with output.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            if write_header:
                writer.writeheader()
            writer.writerows(new_rows)
    return len(new_rows)


def main():
    parser = argparse.ArgumentParser(
        description="Collect a timestamp-aligned pollution-weather snapshot into CSV."
    )
    parser.add_argument("--city", default="Delhi NCR", help="City filter; defaults to Delhi NCR")
    parser.add_argument("--latitude", type=float, default=28.6139)
    parser.add_argument("--longitude", type=float, default=77.2090)
    parser.add_argument("--max-time-difference-minutes", type=int, default=30)
    parser.add_argument("--output", default="../../data/raw/pollution_weather_history.csv")
    args = parser.parse_args()

    try:
        air_payload = fetch_air_quality(args.city)
        weather_payload = fetch_weather_forecast(args.latitude, args.longitude, 72)
    except (AirQualityDataSourceError, WeatherDataSourceError) as exc:
        print(f"Dataset collection failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

    stations = normalize_stations(air_payload["stations"], air_payload.get("generated_at"))
    alignment = align_station_weather(
        stations,
        weather_payload,
        max_time_difference_minutes=args.max_time_difference_minutes,
    )
    retrieved_at = datetime.now(timezone.utc).isoformat()
    rows = build_rows(alignment, retrieved_at, args.city)

    output = Path(args.output)
    if not output.is_absolute():
        output = Path(__file__).resolve().parent / output

    added = append_unique_rows(output, rows)
    print(f"Aligned stations: {alignment['station_count']}")
    print(f"Weather matched: {alignment['matched_count']}")
    print(f"Weather unmatched: {alignment['unmatched_count']}")
    print(f"New rows appended: {added}")
    print(f"Dataset: {output}")


if __name__ == "__main__":
    main()
