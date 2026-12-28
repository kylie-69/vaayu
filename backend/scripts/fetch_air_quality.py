import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.oaq_client import DataSourceError, fetch_air_quality
from app.services.normalizer import normalize_stations

FIELDNAMES = [
    "source", "retrieved_at_utc", "source_snapshot_time", "station_id",
    "provider", "station_name", "city", "state", "latitude", "longitude",
    "aqi", "aqi_band", "observation_time", "pollutants",
]


def main():
    parser = argparse.ArgumentParser(description="Collect an air-quality snapshot into a local history file.")
    parser.add_argument("--city", default="Delhi NCR", help="Delhi NCR or a city name")
    parser.add_argument("--output", default="../../data/raw/air_quality_history.csv")
    parser.add_argument("--overwrite", action="store_true", help="Replace the output file instead of appending")
    args = parser.parse_args()

    try:
        payload = fetch_air_quality(args.city)
    except DataSourceError as exc:
        print(f"Data ingestion failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

    rows = normalize_stations(payload["stations"], payload.get("generated_at"))
    if not rows:
        print(f"No stations returned for: {args.city}")
        return

    output = Path(args.output)
    if not output.is_absolute():
        output = Path(__file__).resolve().parent / output
    output.parent.mkdir(parents=True, exist_ok=True)

    existing_keys = set()
    write_header = args.overwrite or not output.exists()
    if output.exists() and not args.overwrite:
        with output.open("r", newline="", encoding="utf-8") as file:
            for old in csv.DictReader(file):
                existing_keys.add((old.get("station_id"), old.get("source_snapshot_time"), old.get("observation_time")))

    new_rows = []
    for row in rows:
        key = (row.get("station_id"), row.get("source_snapshot_time"), row.get("observation_time"))
        if key in existing_keys:
            continue
        row = row.copy()
        row["pollutants"] = json.dumps(row["pollutants"], ensure_ascii=False)
        new_rows.append(row)
        existing_keys.add(key)

    if not new_rows:
        print("No new station observations. Existing history is unchanged.")
        return

    mode = "w" if args.overwrite else "a"
    with output.open(mode, newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        if write_header:
            writer.writeheader()
        writer.writerows(new_rows)

    print(f"Added {len(new_rows)} station records to {output}")
    print(f"Source snapshot: {payload.get('generated_at')}")


if __name__ == "__main__":
    main()
