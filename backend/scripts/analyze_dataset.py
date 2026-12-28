import argparse
import csv
import json
import math
from collections import Counter
from datetime import datetime
from pathlib import Path
from statistics import mean, median

KEY_FIELDS = ("station_id", "observation_time", "weather_valid_time", "weather_match_status")


def parse_timestamp(value):
    if not value:
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except (TypeError, ValueError):
        return False


def numeric_summary(values):
    clean = []
    for value in values:
        try:
            number = float(value)
            if math.isfinite(number):
                clean.append(number)
        except (TypeError, ValueError):
            pass
    if not clean:
        return {"count": 0, "min": None, "max": None, "mean": None, "median": None}
    return {
        "count": len(clean),
        "min": round(min(clean), 3),
        "max": round(max(clean), 3),
        "mean": round(mean(clean), 3),
        "median": round(median(clean), 3),
    }


def analyze_rows(rows):
    total = len(rows)
    missing = Counter()
    duplicate_keys = set()
    seen = set()
    invalid_observation_times = 0
    invalid_weather_times = 0
    matched = 0
    station_counts = Counter()
    aqi_values = []
    pollutant_values = {}
    weather_values = {}

    for row in rows:
        for field, value in row.items():
            if value is None or str(value).strip() == "":
                missing[field] += 1

        key = tuple(str(row.get(field) or "") for field in KEY_FIELDS)
        if key in seen:
            duplicate_keys.add(key)
        seen.add(key)

        if not parse_timestamp(row.get("observation_time")):
            invalid_observation_times += 1
        if row.get("weather_valid_time") and not parse_timestamp(row.get("weather_valid_time")):
            invalid_weather_times += 1
        if row.get("weather_match_status") == "matched":
            matched += 1
        if row.get("station_id"):
            station_counts[row["station_id"]] += 1

        aqi_values.append(row.get("aqi"))
        try:
            pollutants = json.loads(row.get("pollutants") or "{}")
            if isinstance(pollutants, dict):
                for name, value in pollutants.items():
                    pollutant_values.setdefault(name, []).append(value)
        except (json.JSONDecodeError, TypeError):
            pass
        try:
            weather = json.loads(row.get("weather_values") or "{}")
            if isinstance(weather, dict):
                for name, value in weather.items():
                    weather_values.setdefault(name, []).append(value)
        except (json.JSONDecodeError, TypeError):
            pass

    return {
        "row_count": total,
        "unique_station_count": len(station_counts),
        "rows_per_station": dict(sorted(station_counts.items())),
        "missing_values": {
            field: {"count": count, "percentage": round(count * 100 / total, 2) if total else 0}
            for field, count in sorted(missing.items())
        },
        "duplicate_key_count": len(duplicate_keys),
        "invalid_observation_timestamp_count": invalid_observation_times,
        "invalid_weather_timestamp_count": invalid_weather_times,
        "weather_match": {
            "matched_rows": matched,
            "unmatched_rows": total - matched,
            "coverage_percentage": round(matched * 100 / total, 2) if total else 0,
        },
        "numeric_summary": {
            "aqi": numeric_summary(aqi_values),
            "pollutants": {name: numeric_summary(values) for name, values in sorted(pollutant_values.items())},
            "weather": {name: numeric_summary(values) for name, values in sorted(weather_values.items())},
        },
    }


def load_csv(path):
    with path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def render_markdown(report, source):
    lines = [
        "# VAAYU dataset quality and EDA report",
        "",
        f"**Input:** `{source}`",
        f"**Rows:** {report['row_count']}",
        f"**Unique stations:** {report['unique_station_count']}",
        "",
        "## Data quality",
        f"- Duplicate observation keys: {report['duplicate_key_count']}",
        f"- Invalid observation timestamps: {report['invalid_observation_timestamp_count']}",
        f"- Invalid weather timestamps: {report['invalid_weather_timestamp_count']}",
        f"- Weather match coverage: {report['weather_match']['coverage_percentage']}% "
        f"({report['weather_match']['matched_rows']}/{report['row_count']})",
        "",
        "### Missing values",
        "| Field | Missing | Percentage |",
        "|---|---:|---:|",
    ]
    if report["missing_values"]:
        for field, item in report["missing_values"].items():
            lines.append(f"| {field} | {item['count']} | {item['percentage']}% |")
    else:
        lines.append("| — | 0 | 0% |")
    lines.extend(["", "## Numeric summaries", ""])
    summaries = [("AQI", report["numeric_summary"]["aqi"])]
    summaries += [(f"Pollutant: {k}", v) for k, v in report["numeric_summary"]["pollutants"].items()]
    summaries += [(f"Weather: {k}", v) for k, v in report["numeric_summary"]["weather"].items()]
    lines.extend(["| Variable | Count | Min | Mean | Median | Max |", "|---|---:|---:|---:|---:|---:|"])
    for name, stats in summaries:
        lines.append(f"| {name} | {stats['count']} | {stats['min']} | {stats['mean']} | {stats['median']} | {stats['max']} |")
    lines.extend([
        "",
        "## Interpretation notes",
        "- Descriptive summaries are not causal evidence or a trained forecast.",
        "- Weather fields are model-grid values, not station-local weather observations.",
        "- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.",
        "- Missing fields are reported, not imputed.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Audit and summarize VAAYU's aligned CSV dataset.")
    parser.add_argument("--input", default="../../data/history/pollution_weather_history.csv")
    parser.add_argument("--json-output", default="../../data/reports/dataset_quality.json")
    parser.add_argument("--markdown-output", default="../../data/reports/dataset_quality.md")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = base / input_path
    rows = load_csv(input_path)
    report = analyze_rows(rows)
    for output_arg, content in (
        (args.json_output, json.dumps(report, indent=2, ensure_ascii=False) + "\n"),
        (args.markdown_output, render_markdown(report, str(input_path)) + "\n"),
    ):
        output_path = Path(output_arg)
        if not output_path.is_absolute():
            output_path = base / output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(content, encoding="utf-8")
        print(f"Report written: {output_path}")
    print(f"Rows analyzed: {report['row_count']}")
    print(f"Weather match coverage: {report['weather_match']['coverage_percentage']}%")


if __name__ == "__main__":
    main()
