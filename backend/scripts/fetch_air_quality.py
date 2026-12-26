import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.oaq_client import DataSourceError, fetch_air_quality
from app.services.normalizer import normalize_stations


def main():
    parser = argparse.ArgumentParser(description="Fetch a public air-quality snapshot.")
    parser.add_argument("--city", default="Delhi NCR", help="Delhi NCR or a city name")
    parser.add_argument("--output", default="../../data/raw/air_quality.csv")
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

    csv_rows = []
    for row in rows:
        row = row.copy()
        row["pollutants"] = json.dumps(row["pollutants"], ensure_ascii=False)
        csv_rows.append(row)

    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(csv_rows[0].keys()))
        writer.writeheader()
        writer.writerows(csv_rows)

    print(f"Saved {len(csv_rows)} station records to {output}")
    print(f"Source snapshot: {payload.get('generated_at')}")


if __name__ == "__main__":
    main()
