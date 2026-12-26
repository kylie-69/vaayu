import argparse
import csv
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.cpcb_client import DataSourceError, fetch_air_quality
from app.services.normalizer import normalize_records


def main():
    parser = argparse.ArgumentParser(description="Fetch CPCB air-quality records.")
    parser.add_argument("--city", default="Delhi", help="City filter used by data.gov.in")
    parser.add_argument("--limit", type=int, default=1000, help="Maximum records (1-1000)")
    parser.add_argument("--output", default="../../data/raw/air_quality.csv")
    args = parser.parse_args()

    try:
        records = fetch_air_quality(args.city, args.limit)
    except DataSourceError as exc:
        print(f"Data ingestion failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

    rows = normalize_records(records)
    if not rows:
        print(f"No records returned for city: {args.city}")
        return

    output = Path(args.output)
    if not output.is_absolute():
        output = Path(__file__).resolve().parent / output
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {len(rows)} pollutant records to {output}")
    print(f"Retrieved at {datetime.now(timezone.utc).isoformat()}")


if __name__ == "__main__":
    main()
