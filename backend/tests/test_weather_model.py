from scripts.train_weather_model import chronological_split, prepare_samples, train_and_evaluate


def feature_row(station, time, aqi, lag):
    return {
        "station_id": station,
        "observation_time": time,
        "aqi": str(aqi),
        "latitude": "28.6",
        "longitude": "77.2",
        "feature_aqi_lag_1": str(lag),
        "feature_aqi_rolling_mean_3": str(lag),
        "feature_weather_match": "1",
        "feature_temperature_c": "25",
    }


def test_samples_use_next_observation_as_target_and_current_row_as_input():
    rows = [
        feature_row("s1", "2026-12-28T10:00:00Z", 100, 90),
        feature_row("s1", "2026-12-28T11:00:00Z", 120, 100),
        feature_row("s1", "2026-12-28T12:00:00Z", 130, 120),
    ]
    samples = prepare_samples(rows)
    assert len(samples) == 2
    assert samples[0]["actual_aqi"] == 120
    assert samples[0]["persistence_prediction"] == 100
    assert samples[0]["features"][0] == 100
    assert samples[0]["horizon_minutes"] == 60


def test_chronological_split_never_trains_on_test_timestamps():
    rows = [
        feature_row("s1", f"2026-12-28T{hour:02d}:00:00Z", 100 + hour, 90 + hour)
        for hour in range(10, 16)
    ]
    train, test = chronological_split(prepare_samples(rows))
    assert train and test
    assert max(item["origin_time"] for item in train) < min(item["origin_time"] for item in test)


def test_training_skips_when_history_is_too_small():
    rows = [
        feature_row("s1", "2026-12-28T10:00:00Z", 100, 90),
        feature_row("s1", "2026-12-28T11:00:00Z", 110, 100),
    ]
    report = train_and_evaluate(rows)
    assert report["status"] == "skipped"
    assert report["test_count"] == 0
