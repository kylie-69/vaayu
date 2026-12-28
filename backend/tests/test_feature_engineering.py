from scripts.build_features import engineer_rows


def row(station, time, aqi, weather=None, pollutants=None):
    import json
    return {
        "station_id": station,
        "observation_time": time,
        "aqi": str(aqi),
        "aqi_band": "test",
        "weather_match_status": "matched" if weather else "unmatched",
        "weather_values": json.dumps(weather or {}),
        "pollutants": json.dumps(pollutants or {}),
    }


def test_features_are_station_specific_and_lags_use_past_rows_only():
    rows = [
        row("s1", "2026-12-28T10:00:00+05:30", 100),
        row("s1", "2026-12-28T11:00:00+05:30", 120),
        row("s1", "2026-12-28T12:00:00+05:30", 140),
        row("s2", "2026-12-28T11:00:00+05:30", 300),
    ]
    result = engineer_rows(rows)
    s1 = [item for item in result if item["station_id"] == "s1"]

    assert s1[0]["feature_aqi_lag_1"] is None
    assert s1[1]["feature_aqi_lag_1"] == 100
    assert s1[2]["feature_aqi_lag_1"] == 120
    assert s1[2]["feature_aqi_lag_3"] is None
    assert s1[2]["feature_aqi_rolling_mean_3"] == 110
    s2 = [item for item in result if item["station_id"] == "s2"][0]
    assert s2["feature_aqi_lag_1"] is None


def test_weather_and_pollutant_features_are_parsed():
    result = engineer_rows([
        row(
            "s1",
            "2026-12-28T06:00:00+05:30",
            90,
            {"temperature_2m": 20, "relative_humidity_2m": 60, "wind_speed_10m": 10,
             "wind_direction_10m": 90, "precipitation": 0.2, "boundary_layer_height": 500},
            {"pm25": 45, "pm10": 80},
        )
    ])[0]

    assert result["feature_pm25"] == 45
    assert result["feature_pm10"] == 80
    assert result["feature_temperature_c"] == 20
    assert result["feature_relative_humidity_pct"] == 60
    assert result["feature_wind_u_kmh"] == -10
    assert result["feature_precipitation_mm"] == 0.2
    assert result["feature_weather_match"] == 1


def test_rows_are_sorted_by_timestamp_before_lag_features():
    result = engineer_rows([
        row("s1", "2026-12-28T12:00:00+05:30", 140),
        row("s1", "2026-12-28T10:00:00+05:30", 100),
        row("s1", "2026-12-28T11:00:00+05:30", 120),
    ])
    assert [item["aqi"] for item in result] == ["100", "120", "140"]
    assert result[2]["feature_aqi_lag_1"] == 120
