import csv
import json
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from app.services.oaq_client import DataSourceError as AirQualityDataSourceError
from app.services.oaq_client import fetch_air_quality
from app.services.normalizer import normalize_stations
from app.services.alignment import align_station_weather
from app.services.weather_client import DataSourceError as WeatherDataSourceError
from app.services.weather_client import fetch_weather_forecast

HISTORY_FILE = Path(__file__).resolve().parents[2] / "data" / "history" / "pollution_weather_history.csv"


def _utc_today():
    return datetime.now(timezone.utc).date()

app = FastAPI(
    title="VAAYU API",
    description="Air pollution and weather intelligence for Delhi NCR.",
    version="0.4.0",
)


@app.get("/", tags=["Root"])
def read_root():
    return {
        "project": "VAAYU",
        "status": "development",
        "message": "Air pollution and weather intelligence for Delhi NCR",
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "ok",
        "service": "vaayu-api",
        "version": "0.4.0",
    }


@app.get("/api/v1/air-quality/live", tags=["Air Quality"])
def live_air_quality(
    city: str = Query(default="Delhi NCR", min_length=2, max_length=80),
):
    try:
        payload = fetch_air_quality(city=city)
    except AirQualityDataSourceError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    records = normalize_stations(payload["stations"], payload.get("generated_at"), payload.get("source", "Unknown air-quality source"))
    return {
        "source": payload["source"],
        "source_url": payload["source_url"],
        "snapshot_time": payload.get("generated_at"),
        "city_filter": city,
        "station_count": len(records),
        "records": records,
        "notice": payload.get("notice") or (
            "Station readings are periodically refreshed upstream, not a continuous sensor stream. "
            "Check each station timestamp and pollutant availability before analysis."
        ),
    }


@app.get("/api/v1/weather/forecast", tags=["Weather"])
def weather_forecast(
    latitude: float = Query(default=28.6139, ge=-90, le=90),
    longitude: float = Query(default=77.2090, ge=-180, le=180),
):
    try:
        return fetch_weather_forecast(
            latitude=latitude,
            longitude=longitude,
            forecast_hours=72,
        )
    except WeatherDataSourceError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc



@app.get("/api/v1/alignment/live", tags=["Data Alignment"])
def live_pollution_weather_alignment(
    city: str = Query(default="Delhi NCR", min_length=2, max_length=80),
    latitude: float = Query(default=28.6139, ge=-90, le=90),
    longitude: float = Query(default=77.2090, ge=-180, le=180),
    max_time_difference_minutes: int = Query(default=30, ge=0, le=180),
):
    try:
        air_payload = fetch_air_quality(city=city)
        weather_payload = fetch_weather_forecast(
            latitude=latitude,
            longitude=longitude,
            forecast_hours=72,
        )
    except (AirQualityDataSourceError, WeatherDataSourceError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    stations = normalize_stations(
        air_payload["stations"],
        air_payload.get("generated_at"),
        air_payload.get("source", "Unknown air-quality source"),
    )
    result = align_station_weather(
        stations,
        weather_payload,
        max_time_difference_minutes=max_time_difference_minutes,
    )
    result["air_quality_source"] = air_payload["source"]
    result["air_quality_source_url"] = air_payload["source_url"]
    result["air_quality_snapshot_time"] = air_payload.get("generated_at")
    result["city_filter"] = city
    return result


@app.get("/dashboard", include_in_schema=False)
def dashboard():
    dashboard_file = Path(__file__).resolve().parent / "dashboard.html"
    return FileResponse(dashboard_file)


@app.get("/api/v1/forecast/evaluation", tags=["Forecasting"])
def forecast_evaluation():
    report_file = Path(__file__).resolve().parents[2] / "data" / "reports" / "fixed_horizon_model_evaluation.json"
    if not report_file.exists():
        return {
            "task": "fixed_horizon_AQI_forecasting",
            "status": "unavailable",
            "horizons": {},
            "notice": "No committed model evaluation report is available in this deployment yet.",
        }
    try:
        with report_file.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=500, detail="Could not read the forecast evaluation report.") from exc


@app.get("/api/v1/history/air-quality", tags=["Historical Analytics"])
def historical_air_quality(
    days: int = Query(default=7, ge=1, le=90),
    station_id: str | None = Query(default=None, min_length=1, max_length=160),
):
    """Return daily descriptive AQI averages from the committed observation archive."""
    if not HISTORY_FILE.exists():
        return {
            "status": "unavailable",
            "days": days,
            "station_id": station_id,
            "stations": [],
            "series": [],
            "record_count": 0,
            "notice": "No collected history is available in this deployment yet. The collector must accumulate real observations first.",
        }
    today = _utc_today()
    cutoff = today - timedelta(days=days - 1)
    rows_seen = invalid_timestamps = out_of_window = missing_station = invalid_aqi = 0
    grouped = defaultdict(list)
    station_names = {}
    record_count = 0
    try:
        with HISTORY_FILE.open("r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                rows_seen += 1
                raw_time = (row.get("observation_time") or "").strip()
                try:
                    observed = datetime.fromisoformat(raw_time.replace("Z", "+00:00"))
                    if observed.tzinfo is None:
                        observed = observed.replace(tzinfo=timezone.utc)
                    observed_day = observed.astimezone(timezone.utc).date()
                except (TypeError, ValueError):
                    invalid_timestamps += 1
                    continue
                if observed_day < cutoff:
                    out_of_window += 1
                    continue
                current_station = (row.get("station_id") or "").strip()
                if not current_station or (station_id and current_station != station_id):
                    missing_station += 1
                    continue
                try:
                    aqi = float(row.get("aqi"))
                except (TypeError, ValueError):
                    invalid_aqi += 1
                    continue
                if not (aqi >= 0 and aqi < float("inf")):
                    invalid_aqi += 1
                    continue
                key = (current_station, observed_day.isoformat())
                grouped[key].append(aqi)
                station_names[current_station] = row.get("station_name") or current_station
                record_count += 1
    except OSError as exc:
        raise HTTPException(status_code=500, detail="Could not read the historical observation archive.") from exc

    series = []
    for (current_station, observed_day), values in sorted(grouped.items(), key=lambda item: (item[0][1], item[0][0])):
        series.append({
            "station_id": current_station,
            "station_name": station_names[current_station],
            "date": observed_day,
            "mean_aqi": round(sum(values) / len(values), 2),
            "min_aqi": round(min(values), 2),
            "max_aqi": round(max(values), 2),
            "observation_count": len(values),
        })
    return {
        "status": "available" if series else "empty",
        "days": days,
        "station_id": station_id,
        "stations": [{"station_id": key, "station_name": value} for key, value in sorted(station_names.items())],
        "series": series,
        "record_count": record_count,
        "diagnostics": {"rows_seen": rows_seen, "invalid_timestamps": invalid_timestamps, "out_of_window": out_of_window, "missing_station": missing_station, "invalid_aqi": invalid_aqi, "utc_today": today.isoformat(), "cutoff_date": cutoff.isoformat()},
        "notice": "Daily arithmetic means are descriptive summaries of archived station observations. Missing days are not interpolated; station feeds and reporting cadence may vary.",
        "source": "Committed VAAYU aligned pollution-weather observation archive",
    }
