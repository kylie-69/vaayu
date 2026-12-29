import csv
import json

from scripts.collect_aligned_dataset import append_unique_rows, build_rows


def sample_alignment():
    return {
        "station_count": 1,
        "matched_count": 1,
        "unmatched_count": 0,
        "records": [{
            "station_id": "station-1",
            "station_name": "Test Station",
            "city": "Delhi",
            "latitude": 28.6,
            "longitude": 77.2,
            "observation_time": "2026-12-28T10:00:00+05:30",
            "aqi": 120,
            "aqi_band": "Poor",
            "pollutants": {"pm25": 75},
            "weather_match": {
                "status": "matched",
                "weather_valid_time": "2026-12-28T10:00",
                "time_difference_minutes": 0,
                "weather_grid_latitude": 28.6,
                "weather_grid_longitude": 77.2,
                "distance_to_weather_grid_km": 0,
                "values": {"temperature_2m": 22},
            },
        }],
    }


def test_build_rows_preserves_sources_and_nested_payloads():
    rows = build_rows(sample_alignment(), "2026-12-28T04:30:00+00:00", "Delhi NCR")

    assert len(rows) == 1
    assert rows[0]["weather_match_status"] == "matched"
    assert rows[0]["station_id"] == "station-1"
    assert '"pm25": 75' in rows[0]["pollutants"]
    assert '"temperature_2m": 22' in rows[0]["weather_values"]


def test_append_unique_rows_deduplicates_existing_observations(tmp_path):
    output = tmp_path / "history.csv"
    rows = build_rows(sample_alignment(), "2026-12-28T04:30:00+00:00", "Delhi NCR")

    assert append_unique_rows(output, rows) == 1
    assert append_unique_rows(output, rows) == 0
    content = output.read_text(encoding="utf-8")
    assert content.count("station-1") == 1


def test_append_unique_rows_keeps_distinct_observation_times(tmp_path):
    output = tmp_path / "history.csv"
    first = build_rows(sample_alignment(), "2026-12-28T04:30:00+00:00", "Delhi NCR")
    second_alignment = sample_alignment()
    second_alignment["records"][0]["observation_time"] = "2026-12-28T11:00:00+05:30"
    second = build_rows(second_alignment, "2026-12-28T05:30:00+00:00", "Delhi NCR")

    assert append_unique_rows(output, first) == 1
    assert append_unique_rows(output, second) == 1


def test_build_forecast_rows_keeps_future_weather_vintages():
    from scripts.collect_aligned_dataset import build_forecast_rows

    stations = [{
        "station_id": "station-1",
        "station_name": "Test Station",
        "latitude": 28.6,
        "longitude": 77.2,
        "observation_time": "2026-12-28T10:00:00+05:30",
        "aqi": 120,
    }]
    weather = {
        "source": "Open-Meteo Forecast API",
        "timezone": "Asia/Kolkata",
        "location": {"grid_latitude": 28.6, "grid_longitude": 77.2},
        "records": [
            {"time": "2026-12-28T10:00", "temperature_2m": 22},
            {"time": "2026-12-28T11:00", "temperature_2m": 23},
            {"time": "2026-12-28T12:00", "temperature_2m": 24},
        ],
    }
    rows = build_forecast_rows(stations, weather, "2026-12-28T04:30:00Z", "Delhi NCR")
    assert len(rows) == 2
    assert rows[0]["forecast_lead_minutes"] == 60
    assert rows[0]["origin_aqi"] == 120
    assert '"temperature_2m": 23' in rows[0]["weather_values"]


def test_forecast_archive_deduplicates_same_issue_station_and_valid_time(tmp_path):
    from scripts.collect_aligned_dataset import append_unique_forecast_rows

    row = {
        "forecast_issued_at_utc": "2026-12-28T04:30:00Z",
        "station_id": "station-1",
        "forecast_valid_time": "2026-12-28T11:00",
    }
    output = tmp_path / "forecast.csv"
    assert append_unique_forecast_rows(output, [row]) == 1
    assert append_unique_forecast_rows(output, [row]) == 0



def test_build_rows_records_selected_air_quality_source():
    rows = build_rows(
        sample_alignment(),
        "2026-12-29T12:30:00Z",
        "Delhi NCR",
        "CPCB monitoring stations via India API (data.gov.in)",
    )

    assert rows[0]["air_quality_source"] == "CPCB monitoring stations via India API (data.gov.in)"



def test_append_unique_rows_refreshes_existing_observation_payload(tmp_path):
    output = tmp_path / "history.csv"
    first = build_rows(sample_alignment(), "2026-12-28T04:30:00+00:00", "Delhi NCR")
    changed_alignment = sample_alignment()
    changed_alignment["records"][0]["pollutants"] = {"pm25": 91}
    changed = build_rows(changed_alignment, "2026-12-28T05:30:00+00:00", "Delhi NCR")

    assert append_unique_rows(output, first) == 1
    assert append_unique_rows(output, changed) == 0

    with output.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 1
    assert json.loads(rows[0]["pollutants"])["pm25"] == 91
