from fastapi import FastAPI, HTTPException, Query

from app.services.cpcb_client import DataSourceError, fetch_air_quality
from app.services.normalizer import normalize_records

app = FastAPI(
    title="VAAYU API",
    description="Air pollution and weather intelligence for Delhi NCR.",
    version="0.2.0",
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
        "version": "0.2.0",
    }


@app.get("/api/v1/air-quality/live", tags=["Air Quality"])
def live_air_quality(
    city: str = Query(default="Delhi", min_length=2, max_length=80),
    limit: int = Query(default=1000, ge=1, le=1000),
):
    try:
        records = fetch_air_quality(city=city, limit=limit)
    except DataSourceError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    normalized = normalize_records(records)
    return {
        "source": "CPCB via data.gov.in",
        "city_filter": city,
        "record_count": len(normalized),
        "records": normalized,
        "notice": (
            "Upstream readings are field-instrument observations and may contain "
            "abnormal values. Review quality and timestamps before analysis."
        ),
    }
