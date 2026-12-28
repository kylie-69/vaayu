from scripts.evaluate_baselines import build_pairs, evaluate_pairs


def test_pairs_are_station_specific_and_target_next_observation():
    rows = [
        {"station_id": "a", "observation_time": "2026-12-28T10:00:00+05:30", "aqi": "100"},
        {"station_id": "a", "observation_time": "2026-12-28T11:00:00+05:30", "aqi": "120"},
        {"station_id": "a", "observation_time": "2026-12-28T12:00:00+05:30", "aqi": "150"},
        {"station_id": "b", "observation_time": "2026-12-28T10:00:00+05:30", "aqi": "300"},
        {"station_id": "b", "observation_time": "2026-12-28T12:00:00+05:30", "aqi": "330"},
    ]
    pairs = build_pairs(rows)
    assert pairs["a"][0]["actual_aqi"] == 120
    assert pairs["a"][0]["persistence_prediction"] == 100
    assert pairs["a"][1]["rolling_mean_3_prediction"] == 110
    assert pairs["b"][0]["horizon_minutes"] == 120


def test_duplicate_station_timestamp_is_counted_once():
    rows = [
        {"station_id": "a", "observation_time": "2026-12-28T10:00:00Z", "aqi": "100"},
        {"station_id": "a", "observation_time": "2026-12-28T10:00:00+00:00", "aqi": "101"},
        {"station_id": "a", "observation_time": "2026-12-28T11:00:00Z", "aqi": "120"},
    ]
    pairs = build_pairs(rows)
    assert len(pairs["a"]) == 1


def test_metrics_are_computed_on_chronological_test_tail():
    pairs = {"a": [
        {"actual_aqi": 110, "persistence_prediction": 100, "rolling_mean_3_prediction": 100, "horizon_minutes": 60},
        {"actual_aqi": 130, "persistence_prediction": 110, "rolling_mean_3_prediction": 105, "horizon_minutes": 60},
        {"actual_aqi": 150, "persistence_prediction": 130, "rolling_mean_3_prediction": 120, "horizon_minutes": 60},
        {"actual_aqi": 170, "persistence_prediction": 150, "rolling_mean_3_prediction": 130, "horizon_minutes": 60},
        {"actual_aqi": 190, "persistence_prediction": 170, "rolling_mean_3_prediction": 150, "horizon_minutes": 60},
    ]}
    report = evaluate_pairs(pairs)
    assert report["test_pair_count"] == 1
    assert report["baselines"]["persistence"]["mae"] == 20
