from pathlib import Path

from app.main import dashboard, forecast_evaluation


def test_dashboard_route_serves_existing_html():
    response = dashboard()
    assert isinstance(response.path, str)
    assert Path(response.path).is_file()
    assert Path(response.path).name == "dashboard.html"


def test_forecast_evaluation_endpoint_has_safe_unavailable_fallback(monkeypatch):
    import app.main as main

    class MissingPath:
        def __init__(self, *args, **kwargs):
            pass

        def __truediv__(self, other):
            return self

        def exists(self):
            return False

    monkeypatch.setattr(main, "Path", MissingPath)
    result = forecast_evaluation()
    assert result["status"] == "unavailable"
    assert result["horizons"] == {}
