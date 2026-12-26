from fastapi import FastAPI

app = FastAPI(
    title="VAAYU API",
    description="Air pollution and weather intelligence for Delhi NCR.",
    version="0.1.0",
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
        "version": "0.1.0",
    }
