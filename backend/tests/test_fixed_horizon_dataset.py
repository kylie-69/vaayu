import json
from scripts.build_fixed_horizon_dataset import build_fixed_horizon_rows

def forecast(valid="2026-12-28T05:30:00+00:00", issued="2026-12-28T04:30:00+00:00"):
    return {
        "forecast_issued_at_utc": issued,
        "station_id": "s1",
        "station_name": "Station 1",
        "origin_observation_time": "2026-12-28T04:25:00+00:00",
        "origin_aqi": "100",
        "forecast_valid_time": valid,
        "weather_values": json.dumps({"temperature_2m": 22, "wind_speed_10m": 8}),
    }

def observation(time, aqi, station="s1"):
    return {"station_id": station, "observation_time": time, "aqi": str(aqi)}

def test_builds_one_hour_target_from_forecast_vintage():
    rows = build_fixed_horizon_rows(
        [forecast()],
        [observation("2026-12-28T05:40:00+00:00", 130)],
    )
    assert len(rows) == 1
    assert rows[0]["horizon_minutes"] == 60
    assert rows[0]["origin_aqi"] == 100
    assert rows[0]["target_aqi"] == 130
    assert rows[0]["forecast_temperature_2m"] == 22
    assert rows[0]["target_time_difference_minutes"] == 10

def test_excludes_future_target_outside_tolerance():
    rows = build_fixed_horizon_rows(
        [forecast()],
        [observation("2026-12-28T06:10:00+00:00", 130)],
        tolerance_minutes=20,
    )
    assert rows == []

def test_excludes_observations_not_after_forecast_issue_time():
    rows = build_fixed_horizon_rows(
        [forecast()],
        [observation("2026-12-28T04:29:00+00:00", 130)],
    )
    assert rows == []

def test_keeps_station_targets_separate():
    rows = build_fixed_horizon_rows(
        [forecast()],
        [observation("2026-12-28T05:30:00+00:00", 130, "s2")],
    )
    assert rows == []

def test_supports_three_hour_horizon():
    row = forecast(valid="2026-12-28T07:30:00+00:00")
    rows = build_fixed_horizon_rows(
        [row],
        [observation("2026-12-28T07:35:00+00:00", 150)],
    )
    assert len(rows) == 1
    assert rows[0]["horizon_minutes"] == 180
