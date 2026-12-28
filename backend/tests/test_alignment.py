from app.services.alignment import align_station_weather, haversine_km, parse_timestamp


def test_parse_timestamp_normalizes_utc_and_local_offset():
    assert parse_timestamp("2026-12-28T10:00:00+05:30").isoformat() == "2026-12-28T04:30:00+00:00"
    assert parse_timestamp("not-a-time") is None


def test_haversine_distance_is_zero_for_same_point():
    assert haversine_km(28.6, 77.2, 28.6, 77.2) == 0


def test_alignment_matches_nearest_weather_within_tolerance():
    stations = [{
        "station_id": "station-1",
        "station_name": "Anand Vihar",
        "city": "Delhi",
        "latitude": 28.65,
        "longitude": 77.30,
        "observation_time": "2026-12-28T10:10:00+05:30",
        "aqi": 210,
        "aqi_band": "poor",
        "pollutants": {"pm25": 80},
    }]
    weather = {
        "source": "Open-Meteo Forecast API",
        "timezone": "Asia/Kolkata",
        "location": {"grid_latitude": 28.6, "grid_longitude": 77.2},
        "records": [
            {"time": "2026-12-28T10:00", "temperature_2m": 19.0, "wind_speed_10m": 1.5},
            {"time": "2026-12-28T11:00", "temperature_2m": 20.0, "wind_speed_10m": 2.0},
        ],
    }

    result = align_station_weather(stations, weather)

    assert result["matched_count"] == 1
    record = result["records"][0]
    assert record["weather_match"]["status"] == "matched"
    assert record["weather_match"]["time_difference_minutes"] == 10
    assert record["weather_match"]["values"]["temperature_2m"] == 19.0
    assert record["pollutants"]["pm25"] == 80
    assert record["weather_match"]["distance_to_weather_grid_km"] > 0


def test_alignment_interprets_weather_timestamps_in_provider_timezone():
    station = {
        "station_id": "station-local",
        "observation_time": "2026-12-28T10:10:00+05:30",
    }
    weather = {
        "timezone": "Asia/Kolkata",
        "location": {"grid_latitude": 28.6, "grid_longitude": 77.2},
        "records": [{"time": "2026-12-28T10:00", "temperature_2m": 19}],
    }

    result = align_station_weather([station], weather)

    assert result["matched_count"] == 1
    assert result["records"][0]["weather_match"]["time_difference_minutes"] == 10


def test_alignment_leaves_missing_or_distant_times_unmatched():
    station = {
        "station_id": "station-2",
        "observation_time": "2026-12-28T15:00:00+05:30",
    }
    weather = {
        "timezone": "Asia/Kolkata",
        "location": {"grid_latitude": 28.6, "grid_longitude": 77.2},
        "records": [{"time": "2026-12-28T10:00", "temperature_2m": 18}],
    }

    result = align_station_weather([station], weather)

    assert result["unmatched_count"] == 1
    assert result["records"][0]["weather_match"]["status"] == "unmatched"
    assert result["records"][0]["weather_match"]["values"]["temperature_2m"] is None
