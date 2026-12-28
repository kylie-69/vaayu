import csv

from scripts.analyze_dataset import analyze_rows, load_csv, render_markdown


def sample_rows():
    return [
        {
            "station_id": "s1",
            "observation_time": "2026-12-28T10:00:00+05:30",
            "weather_valid_time": "2026-12-28T10:00:00+05:30",
            "weather_match_status": "matched",
            "aqi": "120",
            "pollutants": '{"pm25": 75, "pm10": 110}',
            "weather_values": '{"temperature_2m": 22, "wind_speed_10m": 4}',
        },
        {
            "station_id": "s2",
            "observation_time": "not-a-time",
            "weather_valid_time": "",
            "weather_match_status": "unmatched",
            "aqi": "180",
            "pollutants": '{"pm25": 95}',
            "weather_values": "{}",
        },
    ]


def test_analyze_rows_reports_quality_and_numeric_summaries():
    report = analyze_rows(sample_rows())

    assert report["row_count"] == 2
    assert report["unique_station_count"] == 2
    assert report["weather_match"]["matched_rows"] == 1
    assert report["weather_match"]["coverage_percentage"] == 50
    assert report["invalid_observation_timestamp_count"] == 1
    assert report["numeric_summary"]["aqi"]["mean"] == 150
    assert report["numeric_summary"]["pollutants"]["pm25"]["median"] == 85


def test_analyze_rows_detects_duplicate_keys():
    rows = sample_rows()
    rows.append(dict(rows[0]))
    report = analyze_rows(rows)
    assert report["duplicate_key_count"] == 1


def test_load_csv_and_markdown_report(tmp_path):
    path = tmp_path / "history.csv"
    fields = list(sample_rows()[0])
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(sample_rows())

    report = analyze_rows(load_csv(path))
    markdown = render_markdown(report, str(path))
    assert "VAAYU dataset quality" in markdown
    assert "Weather match coverage: 50.0%" in markdown
