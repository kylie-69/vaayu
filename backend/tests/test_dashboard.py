from pathlib import Path

import csv
from datetime import datetime, timezone

import app.main as main
from app.main import dashboard, forecast_evaluation


def test_dashboard_route_serves_existing_html():
    response = dashboard()
    assert Path(response.path).is_file()
    assert Path(response.path).name == "dashboard.html"


def test_forecast_evaluation_endpoint_returns_documented_shape():
    result = forecast_evaluation()
    assert result["task"] == "fixed_horizon_AQI_forecasting"
    assert result["status"] in {"unavailable", "evaluated", "skipped"}
    assert isinstance(result["horizons"], dict)


def test_dashboard_contains_pollutant_comparison_and_station_search():
    dashboard_file = Path(__file__).resolve().parents[1] / "app" / "dashboard.html"
    content = dashboard_file.read_text(encoding="utf-8")
    assert 'id="pollutantSelect"' in content
    assert 'id="stationSearch"' in content
    assert "renderPollutantAnalysis" in content
    assert "categoryBreakdown" in content


def test_historical_aqi_endpoint_aggregates_daily_station_values(tmp_path, monkeypatch):
    class FixedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            value = cls(2026, 12, 28, 12, 0, tzinfo=timezone.utc)
            if tz is None:
                return value.replace(tzinfo=None)
            return value.astimezone(tz)

    monkeypatch.setattr(main, "datetime", FixedDateTime)
    archive = tmp_path / "history.csv"
    today = "2026-12-28"
    with archive.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["station_id", "station_name", "observation_time", "aqi"])
        writer.writeheader()
        writer.writerows([
            {"station_id": "s1", "station_name": "Station One", "observation_time": today + "T01:00:00Z", "aqi": "100"},
            {"station_id": "s1", "station_name": "Station One", "observation_time": today + "T02:00:00Z", "aqi": "200"},
            {"station_id": "s2", "station_name": "Station Two", "observation_time": today + "T03:00:00Z", "aqi": "300"},
        ])
    monkeypatch.setattr(main, "HISTORY_FILE", archive)
    result = main.historical_air_quality(days=7)
    assert result["status"] == "available"
    assert result["record_count"] == 3
    assert len(result["series"]) == 2
    assert result["series"][0]["mean_aqi"] == 150
    assert result["series"][0]["observation_count"] == 2


def test_historical_aqi_endpoint_filters_station_and_handles_missing_archive(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "HISTORY_FILE", tmp_path / "missing.csv")
    result = main.historical_air_quality(days=30, station_id="station-x")
    assert result["status"] == "unavailable"
    assert result["record_count"] == 0
    assert result["series"] == []


def test_dashboard_contains_historical_aqi_controls():
    dashboard_file = Path(__file__).resolve().parents[1] / "app" / "dashboard.html"
    content = dashboard_file.read_text(encoding="utf-8")
    assert 'id="historyDays"' in content
    assert 'id="historyStation"' in content
    assert 'id="historyChart"' in content
    assert "loadHistory" in content
