import argparse
import csv
import json
import math
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean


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


def build_pairs(rows):
    stations = defaultdict(dict)
    for row in rows:
        station = str(row.get("station_id") or "").strip()
        timestamp = parse_time(row.get("observation_time"))
        aqi = parse_number(row.get("aqi"))
        if not station or timestamp is None or aqi is None:
            continue
        stations[station][timestamp] = aqi

    pairs = {}
    for station, observations in stations.items():
        ordered = sorted(observations.items())
        station_pairs = []
        history = []
        for index in range(len(ordered) - 1):
            current_time, current_aqi = ordered[index]
            next_time, next_aqi = ordered[index + 1]
            prior = (history + [current_aqi])[-3:]
            station_pairs.append({
                "station_id": station,
                "observation_time": current_time.isoformat(),
                "target_time": next_time.isoformat(),
                "horizon_minutes": round((next_time - current_time).total_seconds() / 60, 2),
                "actual_aqi": next_aqi,
                "persistence_prediction": current_aqi,
                "rolling_mean_3_prediction": mean(prior),
            })
            history.append(current_aqi)
        pairs[station] = station_pairs
    return pairs


def regression_metrics(actual, predicted):
    if not actual:
        return {"count": 0, "mae": None, "rmse": None}
    errors = [prediction - target for target, prediction in zip(actual, predicted)]
    return {
        "count": len(actual),
        "mae": round(mean(abs(error) for error in errors), 3),
        "rmse": round(math.sqrt(mean(error * error for error in errors)), 3),
    }


def evaluate_pairs(station_pairs, train_fraction=0.8):
    test_pairs = []
    station_reports = {}
    for station, pairs in sorted(station_pairs.items()):
        split = max(1, int(len(pairs) * train_fraction))
        test = pairs[split:]
        if not test:
            continue
        test_pairs.extend(test)
        actual = [item["actual_aqi"] for item in test]
        station_reports[station] = {
            "available_pairs": len(pairs),
            "test_pairs": len(test),
            "persistence": regression_metrics(actual, [item["persistence_prediction"] for item in test]),
            "rolling_mean_3": regression_metrics(actual, [item["rolling_mean_3_prediction"] for item in test]),
        }

    actual = [item["actual_aqi"] for item in test_pairs]
    horizons = [item["horizon_minutes"] for item in test_pairs]
    return {
        "task": "next_available_observation_AQI",
        "split": "chronological per station; final 20% of pairs used for testing",
        "train_fraction": train_fraction,
        "test_pair_count": len(test_pairs),
        "horizon_minutes": {
            "min": round(min(horizons), 2) if horizons else None,
            "median": round(sorted(horizons)[len(horizons) // 2], 2) if horizons else None,
            "max": round(max(horizons), 2) if horizons else None,
        },
        "baselines": {
            "persistence": regression_metrics(actual, [item["persistence_prediction"] for item in test_pairs]),
            "rolling_mean_3": regression_metrics(actual, [item["rolling_mean_3_prediction"] for item in test_pairs]),
        },
        "stations": station_reports,
        "limitations": [
            "This predicts the next available station observation, not a fixed one-hour horizon.",
            "Only past and current AQI values are used; this is a baseline, not a trained weather-aware model.",
            "Stations with too few observations may have no test pairs.",
            "Metrics are descriptive and depend on upstream AQI conventions and observation cadence.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description="Evaluate leakage-safe AQI persistence baselines.")
    parser.add_argument("--input", default="../../data/history/pollution_weather_history.csv")
    parser.add_argument("--json-output", default="../../data/reports/baseline_evaluation.json")
    parser.add_argument("--markdown-output", default="../../data/reports/baseline_evaluation.md")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = base / input_path
    with input_path.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    report = evaluate_pairs(build_pairs(rows))
    outputs = (
        (args.json_output, json.dumps(report, indent=2) + "\n"),
        (args.markdown_output, render_markdown(report, str(input_path)) + "\n"),
    )
    for output_arg, content in outputs:
        output_path = Path(output_arg)
        if not output_path.is_absolute():
            output_path = base / output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(content, encoding="utf-8")
        print(f"Report written: {output_path}")
    print(f"Test pairs: {report['test_pair_count']}")


def render_markdown(report, source):
    lines = [
        "# VAAYU baseline AQI evaluation",
        "",
        f"**Input:** `{source}`",
        f"**Task:** {report['task']}",
        f"**Test pairs:** {report['test_pair_count']}",
        f"**Test horizon (minutes):** {report['horizon_minutes']['min']} / {report['horizon_minutes']['median']} / {report['horizon_minutes']['max']} (min / median / max)",
        "",
        "## Aggregate test metrics",
        "",
        "| Baseline | Samples | MAE | RMSE |",
        "|---|---:|---:|---:|",
    ]
    for name, metrics in report["baselines"].items():
        lines.append(f"| {name} | {metrics['count']} | {metrics['mae']} | {metrics['rmse']} |")
    lines.extend(["", "## Station metrics", "", "| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |", "|---|---:|---:|---:|---:|"])
    for station, item in report["stations"].items():
        lines.append(f"| {station} | {item['available_pairs']} | {item['test_pairs']} | {item['persistence']['mae']} | {item['rolling_mean_3']['mae']} |")
    lines.extend(["", "## Method and limitations", "", "- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.",
                  "- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.",
                  "- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.",
                  "- No weather fields or future observations are used by these baselines.",
                  "- Very small datasets may produce no test pairs; collect more history before interpreting performance.", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    main()
