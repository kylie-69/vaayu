from pathlib import Path

from app.main import dashboard, forecast_evaluation


def test_dashboard_route_serves_existing_html():
    response = dashboard()
    assert isinstance(response.path, str)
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
