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



def test_fetch_weather_forecast_can_include_recent_hours(monkeypatch):
    from app.services.weather_client import fetch_weather_forecast

    captured = {}

    class FakeResponse:
        def raise_for_status(self):
            return None

        def json(self):
            return {"hourly": {"time": []}, "latitude": 28.6, "longitude": 77.2}

    class FakeClient:
        def __init__(self, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, traceback):
            return False

        def get(self, url, params):
            captured["url"] = url
            captured["params"] = params
            return FakeResponse()

    monkeypatch.setattr("app.services.weather_client.httpx.Client", FakeClient)

    result = fetch_weather_forecast(forecast_hours=72, past_hours=2)

    assert captured["params"]["past_hours"] == 2
    assert captured["params"]["forecast_hours"] == 72
    assert result["past_hours"] == 2
