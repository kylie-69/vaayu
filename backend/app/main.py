from fastapi import FastAPI, HTTPException, Query

from app.services.oaq_client import DataSourceError as AirQualityDataSourceError
from app.services.oaq_client import fetch_air_quality
from app.services.normalizer import normalize_stations
from app.services.alignment import align_station_weather
from app.services.weather_client import DataSourceError as WeatherDataSourceError
from app.services.weather_client import fetch_weather_forecast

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

    records = normalize_stations(payload["stations"], payload.get("generated_at"))
    return {
        "source": payload["source"],
        "source_url": payload["source_url"],
        "snapshot_time": payload.get("generated_at"),
        "city_filter": city,
        "station_count": len(records),
        "records": records,
        "notice": (
            "This is an hourly mirrored snapshot of upstream station readings, "
            "not a continuous sensor stream. Check each station timestamp and "
            "pollutant availability before analysis."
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
        air_payload["stations"], air_payload.get("generated_at")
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
