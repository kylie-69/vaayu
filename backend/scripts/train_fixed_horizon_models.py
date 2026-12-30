import argparse
import csv
import json
import math
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean

FEATURES = [
    "origin_aqi", "origin_observation_age_minutes", "forecast_lead_minutes",
    "weather_grid_latitude", "weather_grid_longitude",
    "forecast_temperature_2m", "forecast_relative_humidity_2m", "forecast_dew_point_2m",
    "forecast_wind_speed_10m", "forecast_wind_direction_10m", "forecast_surface_pressure",
    "forecast_precipitation", "forecast_cloud_cover", "forecast_boundary_layer_height",
    "forecast_shortwave_radiation",
]
HORIZONS = (60, 180)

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
    samples = defaultdict(dict)
    for row in rows:
        horizon = int(number(row.get("horizon_minutes")) or 0)
        station = str(row.get("station_id") or "").strip()
        issued = parse_time(row.get("forecast_issued_at_utc"))
        target_time = parse_time(row.get("target_observation_time"))
        target = number(row.get("target_aqi"))
        origin_aqi = number(row.get("origin_aqi"))
        if horizon not in HORIZONS or not station or issued is None or target_time is None or target is None or origin_aqi is None:
            continue
        key = (issued, station)
        values = [number(row.get(field)) for field in FEATURES]
        samples[horizon][key] = {
            "station_id": station,
            "origin_time": issued,
            "target_time": target_time,
            "actual_aqi": target,
            "persistence_prediction": origin_aqi,
            "features": values,
            "forecast_valid_time": parse_time(row.get("forecast_valid_time_utc")),
        }
    return {
        horizon: sorted(items.values(), key=lambda item: (item["origin_time"], item["station_id"]))
        for horizon, items in samples.items()
    }

def chronological_split(samples, train_fraction=0.8):
    times = sorted({sample["origin_time"] for sample in samples})
    if len(times) < 2:
        return [], []
    split_index = min(max(1, int(len(times) * train_fraction)), len(times) - 1)
    cutoff = times[split_index]
    train = [sample for sample in samples if sample["target_time"] < cutoff]
    test = [sample for sample in samples if sample["origin_time"] >= cutoff]
    return train, test

def metric_values(actual, predicted):
    if not actual:
        return {"count": 0, "mae": None, "rmse": None}
    errors = [prediction - target for target, prediction in zip(actual, predicted)]
    return {
        "count": len(actual),
        "mae": round(mean(abs(error) for error in errors), 3),
        "rmse": round(math.sqrt(mean(error * error for error in errors)), 3),
    }

def train_horizon(samples, horizon, minimum_training_samples=20):
    train, test = chronological_split(samples)
    report = {
        "horizon_minutes": horizon,
        "model": "RandomForestRegressor",
        "feature_names": FEATURES,
        "sample_count": len(samples),
        "train_count": len(train),
        "test_count": len(test),
        "status": "skipped",
        "reason": None,
    }
    if len(train) < minimum_training_samples or not test:
        report["reason"] = f"Need at least {minimum_training_samples} training samples and one test sample; got {len(train)} train and {len(test)} test."
        return report
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.impute import SimpleImputer
    from sklearn.pipeline import make_pipeline
    model = make_pipeline(
        SimpleImputer(strategy="median"),
        RandomForestRegressor(n_estimators=200, min_samples_leaf=2, random_state=42, n_jobs=-1),
    )
    model.fit(
        [sample["features"] for sample in train],
        [sample["actual_aqi"] for sample in train],
    )
    actual = [sample["actual_aqi"] for sample in test]
    predictions = model.predict([sample["features"] for sample in test]).tolist()
    from sklearn.inspection import permutation_importance
    importance = permutation_importance(
        model,
        [sample["features"] for sample in test],
        [sample["actual_aqi"] for sample in test],
        scoring="neg_mean_absolute_error",
        n_repeats=5,
        random_state=42,
        n_jobs=-1,
    )
    feature_importance = sorted(
        [
            {
                "feature": name,
                "mae_increase": round(float(value), 4),
                "std": round(float(deviation), 4),
            }
            for name, value, deviation in zip(FEATURES, importance.importances_mean, importance.importances_std)
        ],
        key=lambda item: item["mae_increase"],
        reverse=True,
    )
    station_errors = defaultdict(list)
    for sample, prediction in zip(test, predictions):
        station_errors[sample["station_id"]].append((sample["actual_aqi"], prediction))
    station_metrics = {
        station: metric_values(
            [pair[0] for pair in pairs],
            [pair[1] for pair in pairs],
        )
        for station, pairs in sorted(station_errors.items())
    }
    report.update({
        "status": "evaluated",
        "reason": None,
        "split": "global chronological; training target timestamps strictly precede the test-origin cutoff",
        "test_target_horizon_minutes": {
            "min": round(min((sample["target_time"] - sample["origin_time"]).total_seconds() / 60 for sample in test), 2),
            "median": round(sorted((sample["target_time"] - sample["origin_time"]).total_seconds() / 60 for sample in test)[len(test) // 2], 2),
            "max": round(max((sample["target_time"] - sample["origin_time"]).total_seconds() / 60 for sample in test), 2),
        },
        "metrics": {
            "random_forest": metric_values(actual, predictions),
            "persistence": metric_values(actual, [sample["persistence_prediction"] for sample in test]),
        },
        "permutation_feature_importance": feature_importance,
        "station_test_metrics": station_metrics,
        "explainability_note": "Permutation importance measures how much test MAE worsens when one feature is shuffled. It is predictive association, not causation; correlated features can share or mask importance.",
        "limitations": [
            "Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.",
            "Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.",
            "The forecast archive currently uses a shared central-Delhi weather grid for all stations.",
            "Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.",
        ],
    })
    rf_metrics = report["metrics"]["random_forest"]
    persistence_metrics = report["metrics"]["persistence"]
    beats_baseline = (
        rf_metrics["mae"] < persistence_metrics["mae"]
        and rf_metrics["rmse"] < persistence_metrics["rmse"]
    )
    report["deployment_recommendation"] = (
        "random_forest_candidate" if beats_baseline else "retain_persistence_baseline"
    )
    report["baseline_comparison"] = {
        "mae_improvement": round(persistence_metrics["mae"] - rf_metrics["mae"], 3),
        "rmse_improvement": round(persistence_metrics["rmse"] - rf_metrics["rmse"], 3),
        "beats_baseline_on_both_metrics": beats_baseline,
        "note": "Promote only when both MAE and RMSE improve on the same chronological test set."
    }
    return report

def evaluate(rows, minimum_training_samples=20):
    grouped = prepare_samples(rows)
    reports = {
        str(horizon): train_horizon(grouped.get(horizon, []), horizon, minimum_training_samples)
        for horizon in HORIZONS
    }
    return {
        "task": "fixed_horizon_AQI_forecasting",
        "status": "evaluated" if any(item["status"] == "evaluated" for item in reports.values()) else "skipped",
        "horizons": reports,
    }

def render_markdown(report, source):
    lines = [
        "# VAAYU fixed-horizon AQI forecast evaluation",
        "",
        f"**Input:** `{source}`",
        f"**Overall status:** {report['status']}",
        "",
    ]
    for key, horizon_report in report["horizons"].items():
        lines.extend([
            f"## +{int(key) // 60} hour",
            "",
            f"**Status:** {horizon_report['status']} | **Samples:** {horizon_report['sample_count']} (train: {horizon_report['train_count']}, test: {horizon_report['test_count']})",
            "",
        ])
        if horizon_report["status"] == "evaluated":
            comparison = horizon_report["baseline_comparison"]
            lines.extend([
                f"**Deployment recommendation:** `{horizon_report['deployment_recommendation']}`",
                f"**Baseline comparison:** MAE improvement = {comparison['mae_improvement']}; RMSE improvement = {comparison['rmse_improvement']}.",
                f"**Promotion check:** {'PASS' if comparison['beats_baseline_on_both_metrics'] else 'NOT MET'} — {comparison['note']}",
                "",
            ])
        if horizon_report["status"] != "evaluated":
            lines.extend([f"Training skipped: {horizon_report['reason']}", ""])
            continue
        lines.extend([
            "| Model | Samples | MAE | RMSE |",
            "|---|---:|---:|---:|",
        ])
        for name, values in horizon_report["metrics"].items():
            lines.append(f"| {name} | {values['count']} | {values['mae']} | {values['rmse']} |")
        lines.extend([
            "",
            "### Permutation feature importance",
            "",
            "Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.",
            "",
            "| Feature | MAE increase | Variation |",
            "|---|---:|---:|",
        ])
        for feature in horizon_report["permutation_feature_importance"][:10]:
            lines.append(f"| {feature['feature']} | {feature['mae_increase']} | {feature['std']} |")
        lines.extend(["", "### Test error by station", "", "| Station ID | Samples | MAE | RMSE |", "|---|---:|---:|---:|"])
        for station, values in horizon_report["station_test_metrics"].items():
            lines.append(f"| {station} | {values['count']} | {values['mae']} | {values['rmse']} |")
        lines.extend(["", "### Limitations", ""])
        lines.extend(f"- {value}" for value in horizon_report["limitations"])
        lines.append("")
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="Train separate +1h and +3h AQI forecast models.")
    parser.add_argument("--input", default="../../data/processed/fixed_horizon_aqi_dataset.csv")
    parser.add_argument("--json-output", default="../../data/reports/fixed_horizon_model_evaluation.json")
    parser.add_argument("--markdown-output", default="../../data/reports/fixed_horizon_model_evaluation.md")
    parser.add_argument("--minimum-training-samples", type=int, default=20)
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = base / input_path
    with input_path.open("r", newline="", encoding="utf-8") as file:
        report = evaluate(list(csv.DictReader(file)), args.minimum_training_samples)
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
    for horizon, result in report["horizons"].items():
        print(f"+{int(horizon) // 60}h status: {result['status']}; train={result['train_count']}; test={result['test_count']}")

if __name__ == "__main__":
    main()
