from scripts.train_fixed_horizon_models import FEATURES, chronological_split, evaluate, prepare_samples

def row(station, issued, target_time, horizon, origin=100, target=120):
    return {
        "station_id": station,
        "forecast_issued_at_utc": issued,
        "forecast_valid_time_utc": target_time,
        "target_observation_time": target_time,
        "horizon_minutes": str(horizon),
        "origin_aqi": str(origin),
        "target_aqi": str(target),
        "origin_observation_age_minutes": "5",
        "forecast_lead_minutes": str(horizon),
        "forecast_temperature_2m": "25",
    }

def test_prepares_distinct_horizon_samples():
    rows = [
        row("s1", "2026-12-01T10:00:00Z", "2026-12-01T11:00:00Z", 60),
        row("s1", "2026-12-01T10:00:00Z", "2026-12-01T13:00:00Z", 180),
    ]
    grouped = prepare_samples(rows)
    assert len(grouped[60]) == 1
    assert len(grouped[180]) == 1
    assert grouped[60][0]["persistence_prediction"] == 100

def test_chronological_split_excludes_boundary_crossing_targets():
    samples = [
        {"origin_time": __import__("datetime").datetime.fromisoformat(f"2026-12-01T{hour:02d}:00:00+00:00"),
         "target_time": __import__("datetime").datetime.fromisoformat(f"2026-12-01T{hour+1:02d}:00:00+00:00")}
        for hour in range(8, 14)
    ]
    train, test = chronological_split(samples)
    assert train and test
    assert max(item["target_time"] for item in train) < min(item["origin_time"] for item in test)

def test_skips_both_models_when_data_is_insufficient():
    report = evaluate([
        row("s1", "2026-12-01T10:00:00Z", "2026-12-01T11:00:00Z", 60)
    ])
    assert report["status"] == "skipped"
    assert report["horizons"]["60"]["status"] == "skipped"
    assert report["horizons"]["180"]["status"] == "skipped"

def test_rejects_invalid_horizon_and_missing_targets():
    grouped = prepare_samples([
        row("s1", "2026-12-01T10:00:00Z", "2026-12-01T12:00:00Z", 120),
        {**row("s1", "2026-12-01T10:00:00Z", "2026-12-01T11:00:00Z", 60), "target_aqi": ""},
    ])
    assert grouped == {}

def test_model_features_exclude_target_observation_timing():
    assert "target_time_difference_minutes" not in FEATURES
