from app.services.weather_client import normalize_hourly


def test_normalize_hourly_aligns_weather_variables_by_timestamp():
    hourly = {
        "time": ["2026-12-28T09:00", "2026-12-28T10:00"],
        "temperature_2m": [18.2, 19.1],
        "wind_speed_10m": [1.4, 1.8],
    }

    result = normalize_hourly(hourly)

    assert len(result) == 2
    assert result[0]["time"] == "2026-12-28T09:00"
    assert result[0]["temperature_2m"] == 18.2
    assert result[1]["wind_speed_10m"] == 1.8
    assert result[0]["relative_humidity_2m"] is None


def test_normalize_hourly_handles_short_variable_arrays():
    result = normalize_hourly({
        "time": ["2026-12-28T09:00", "2026-12-28T10:00"],
        "temperature_2m": [18.2],
    })

    assert result[0]["temperature_2m"] == 18.2
    assert result[1]["temperature_2m"] is None
