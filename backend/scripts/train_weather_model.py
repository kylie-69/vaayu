import argparse
import csv
import json
import math
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean

FEATURES = [
    "aqi", "latitude", "longitude",
    "feature_hour_sin", "feature_hour_cos", "feature_weekday_sin", "feature_weekday_cos",
    "feature_aqi_lag_1", "feature_aqi_lag_3", "feature_aqi_rolling_mean_3", "feature_aqi_rolling_mean_6",
    "feature_pm25", "feature_pm10", "feature_temperature_c", "feature_relative_humidity_pct",
    "feature_wind_speed_kmh", "feature_wind_u_kmh", "feature_wind_v_kmh",
    "feature_precipitation_mm", "feature_boundary_layer_height_m", "feature_weather_match",
]


def parse_time(value):
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            return parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def number(value):
    try:
        result = float(value)
        return result if math.isfinite(result) else None
    except (TypeError, ValueError):
        return None


def prepare_samples(rows):
    stations = defaultdict(dict)
    for row in rows:
        station = str(row.get("station_id") or "").strip()
        timestamp = parse_time(row.get("observation_time"))
        target_value = number(row.get("aqi"))
        if not station or timestamp is None or target_value is None:
            continue
        stations[station][timestamp] = row

    samples = []
    for station, observations in stations.items():
        ordered = sorted(observations.items())
        for index in range(len(ordered) - 1):
            origin_time, origin = ordered[index]
            target_time, target = ordered[index + 1]
            values = [number(origin.get(field)) for field in FEATURES]
            if all(value is None for value in values):
                continue
            samples.append({
                "station_id": station,
                "origin_time": origin_time,
                "target_time": target_time,
                "horizon_minutes": (target_time - origin_time).total_seconds() / 60,
                "actual_aqi": number(target.get("aqi")),
                "persistence_prediction": number(origin.get("aqi")),
                "rolling_mean_prediction": number(origin.get("feature_aqi_rolling_mean_3")) if number(origin.get("feature_aqi_rolling_mean_3")) is not None else number(origin.get("aqi")),
                "features": values,
            })
    return sorted(samples, key=lambda item: (item["origin_time"], item["station_id"]))


def chronological_split(samples, train_fraction=0.8):
    times = sorted({sample["origin_time"] for sample in samples})
    if len(times) < 2:
        return [], []
    split_index = min(max(1, int(len(times) * train_fraction)), len(times) - 1)
    cutoff = times[split_index]
    train = [sample for sample in samples if sample["target_time"] < cutoff]
    test = [sample for sample in samples if sample["origin_time"] >= cutoff]
    return train, test


def metrics(actual, predicted):
    if not actual:
        return {"count": 0, "mae": None, "rmse": None}
    errors = [prediction - target for target, prediction in zip(actual, predicted)]
    return {
        "count": len(actual),
        "mae": round(mean(abs(error) for error in errors), 3),
        "rmse": round(math.sqrt(mean(error * error for error in errors)), 3),
    }


def train_and_evaluate(rows, minimum_training_samples=20):
    samples = prepare_samples(rows)
    train, test = chronological_split(samples)
    result = {
        "task": "next_available_observation_AQI",
        "model": "RandomForestRegressor",
        "feature_count": len(FEATURES),
        "feature_names": FEATURES,
        "sample_count": len(samples),
        "train_count": len(train),
        "test_count": len(test),
        "status": "skipped",
        "reason": None,
    }
    if len(train) < minimum_training_samples or not test:
        result["reason"] = f"Need at least {minimum_training_samples} training samples and one test sample; got {len(train)} train and {len(test)} test."
        return result

    from sklearn.ensemble import RandomForestRegressor
    from sklearn.impute import SimpleImputer
    from sklearn.pipeline import make_pipeline

    x_train = [sample["features"] for sample in train]
    y_train = [sample["actual_aqi"] for sample in train]
    x_test = [sample["features"] for sample in test]
    y_test = [sample["actual_aqi"] for sample in test]

    model = make_pipeline(
        SimpleImputer(strategy="median"),
        RandomForestRegressor(n_estimators=200, min_samples_leaf=2, random_state=42, n_jobs=-1),
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test).tolist()
    result.update({
        "status": "evaluated",
        "reason": None,
        "split": "global chronological split; training targets end before the test-origin cutoff, and boundary-crossing pairs are excluded",
        "horizon_minutes": {
            "min": round(min(sample["horizon_minutes"] for sample in test), 2),
            "median": round(sorted(sample["horizon_minutes"] for sample in test)[len(test) // 2], 2),
            "max": round(max(sample["horizon_minutes"] for sample in test), 2),
        },
        "metrics": {
            "random_forest": metrics(y_test, predictions),
            "persistence": metrics(y_test, [sample["persistence_prediction"] for sample in test]),
            "rolling_mean_3": metrics(y_test, [sample["rolling_mean_prediction"] for sample in test]),
        },
        "limitations": [
            "Target is the next available station observation, not a fixed one-hour forecast.",
            "Weather features are matched to the prediction-origin observation; future weather forecasts are not yet used.",
            "A global chronological split prevents training on later timestamps than the test period.",
            "Metrics are not reliable until the history contains sufficient representative observations across stations and conditions.",
        ],
    })
    return result


def render_markdown(report, source):
    lines = [
        "# VAAYU weather-aware AQI model evaluation",
        "",
        f"**Input:** `{source}`",
        f"**Status:** {report['status']}",
        f"**Samples:** {report['sample_count']} (train: {report['train_count']}, test: {report['test_count']})",
        "",
    ]
    if report["status"] != "evaluated":
        lines.extend([f"**Training skipped:** {report['reason']}", "", "Collect more real observations before interpreting model performance.", ""])
        return "\n".join(lines)
    lines.extend([
        f"**Test horizon minutes (min / median / max):** {report['horizon_minutes']['min']} / {report['horizon_minutes']['median']} / {report['horizon_minutes']['max']}",
        "",
        "## Test metrics",
        "",
        "| Model | Samples | MAE | RMSE |",
        "|---|---:|---:|---:|",
    ])
    for name, values in report["metrics"].items():
        lines.append(f"| {name} | {values['count']} | {values['mae']} | {values['rmse']} |")
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in report["limitations"])
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Train and evaluate a chronological weather-aware AQI baseline model.")
    parser.add_argument("--input", default="../../data/processed/pollution_weather_features.csv")
    parser.add_argument("--json-output", default="../../data/reports/weather_model_evaluation.json")
    parser.add_argument("--markdown-output", default="../../data/reports/weather_model_evaluation.md")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = base / input_path
    with input_path.open("r", newline="", encoding="utf-8") as file:
        report = train_and_evaluate(list(csv.DictReader(file)))
    for output_arg, content in (
        (args.json_output, json.dumps(report, indent=2) + "\n"),
        (args.markdown_output, render_markdown(report, str(input_path)) + "\n"),
    ):
        output_path = Path(output_arg)
        if not output_path.is_absolute():
            output_path = base / output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(content, encoding="utf-8")
        print(f"Report written: {output_path}")
    print(f"Model status: {report['status']}; train={report['train_count']}; test={report['test_count']}")


if __name__ == "__main__":
    main()
