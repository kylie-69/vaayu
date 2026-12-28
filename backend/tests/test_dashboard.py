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
