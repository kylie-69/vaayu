<h1 align="center">VAAYU</h1>
<h3 align="center">Air Pollution & Weather Intelligence for Delhi NCR</h3>

**VAAYU** is an environmental data and forecasting project focused on understanding how weather conditions influence air pollution across Delhi NCR.

Built around Smart India Hackathon problem statement **SIH26082 — Air Pollution–Weather Coupled Forecasting System (Delhi NCR Focus)**.

<p align="center">
  <strong>Observe the atmosphere. Understand the patterns. Anticipate pollution.</strong>
</p>

---

## About the project

Air pollution is not driven by emissions alone. Wind speed and direction, temperature, humidity, atmospheric stability, and planetary boundary layer (PBL) height all affect how pollutants disperse or accumulate.

VAAYU aims to bring air-quality observations and meteorological context together to support a more informative **72-hour air-quality outlook** for Delhi NCR.

The project is under active development. It includes a keyless public air-quality snapshot integration, Open-Meteo 72-hour weather forecast endpoint, timestamp alignment, append-only observation and forecast-vintage archives, dataset quality analysis, leakage-aware feature engineering, baseline evaluation, and separate fixed-horizon +1h/+3h AQI model experiments. A FastAPI dashboard is available at `/dashboard`, with live station observations, weather context, station plotting, pollutant comparisons, AQI category distribution, station search, and committed model-evaluation/explainability reports when available. The hourly GitHub Actions collection workflow is configured; scheduled data collection and model quality still require ongoing verification.

## What VAAYU is designed to study

- **Pollutant behaviour:** PM2.5, PM10, NOx and ground-level ozone (O3), subject to source availability.
- **Weather interactions:** temperature, humidity, wind, rainfall and atmospheric pressure.
- **Atmospheric conditions:** inversion and ventilation indicators where suitable vertical-profile or PBL data is available.
- **Regional fire activity:** satellite fire detections as potential source indicators, not as direct proof of smoke transport.
- **Forecasting:** a 72-hour outlook with transparent evaluation and uncertainty reporting.

## How the system fits together

```text
Air-quality data       Meteorological data       Fire detections
       \                       |                       /
        \                      |                      /
         └──────────── Data acquisition ─────────────┘
                              |
                    Validation & alignment
                              |
                  Feature engineering / analysis
                              |
                   Baselines & forecast models
                              |
                         FastAPI layer
                              |
                   Forecasts and insights UI
```

This is the intended workflow, not a claim that every component is already implemented.

## Technology

| Area | Technology |
|---|---|
| Backend API | Python, FastAPI |
| Data analysis | Pandas, NumPy |
| Machine learning | scikit-learn (initial evaluation) |
| Data visualisation | Responsive HTML/CSS/JavaScript dashboard |
| Frontend | FastAPI-served dashboard (HTML, CSS, JavaScript) |
| Storage | CSV snapshots initially; database to be selected |

We will compare machine-learning models with simple baselines before selecting a forecasting approach. A full physics-based coupled atmospheric chemistry model such as WRF-Chem is outside the scope of the initial API skeleton; VAAYU will not claim that level of simulation unless it is actually implemented and validated.

## Data sources

Candidate providers and their intended roles are documented in **[Data Sources](docs/data-sources.md)**.

| Source | Intended use |
|---|---|
| OAQ public mirror (CPCB / Airnet / Aurassure) | Primary hourly station snapshot; availability is monitored |
| CPCB station data via India API (data.gov.in) | Fallback station AQI and pollutant sub-index snapshot |
| OpenAQ | Supplementary measurements and cross-checks |
| Open-Meteo | 72-hour hourly weather-model forecast fields |
| Copernicus ERA5 | Historical meteorology and atmospheric context |
| NASA FIRMS | Regional active-fire detections |

Provider coverage, licensing, API limits, units, station metadata and historical availability must be verified before ingestion. Reanalysis, observations, forecasts and derived indicators will remain clearly distinguished.

## Repository structure

```text
vaayu/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── services/
│   │       ├── oaq_client.py
│   │       ├── normalizer.py
│   │       └── weather_client.py
│   ├── scripts/
│   │   └── fetch_air_quality.py
│   ├── tests/
│   │   ├── test_oaq_client.py
│   │   ├── test_normalizer.py
│   │   └── test_weather_client.py
│   └── requirements.txt
├── data/
│   └── README.md
├── docs/
│   ├── architecture.md
│   └── data-sources.md
├── .gitignore
└── README.md
```

## Run locally

**Requirements:** Python 3.10+

1. Clone the repository and enter the backend directory:

   ```bash
   git clone https://github.com/kylie-69/vaayu.git
   cd vaayu/backend
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   The current OAQ public snapshot integration does not require an API key.

4. Start the API:

   ```bash
   uvicorn app.main:app --reload
   ```

5. Open the local endpoints:

   - Dashboard: http://127.0.0.1:8000/dashboard
   - Health check: http://127.0.0.1:8000/health
   - 72-hour weather forecast: http://127.0.0.1:8000/api/v1/weather/forecast
   - Live pollution-weather alignment: http://127.0.0.1:8000/api/v1/alignment/live
   - Delhi NCR air-quality snapshot: http://127.0.0.1:8000/api/v1/air-quality/live
   - API documentation: http://127.0.0.1:8000/docs

### Collect aligned pollution-weather history

From the `backend/` directory:

```bash
python scripts/collect_aligned_dataset.py --city "Delhi NCR" --output ../../data/history/pollution_weather_history.csv
```

The collector retrieves a station snapshot, fetches recent and forecast weather, aligns records by timestamp, and stores provider and retrieval metadata. Existing station-observation/weather keys are refreshed when their payload changes; new keys are appended. The scheduled GitHub Actions workflow runs hourly and persists the history, feature tables, and quality/model reports. The primary OAQ mirror may be unavailable; the CPCB fallback is retried for transient HTTP 429, 5xx, and transport failures.

### Run backend tests

From the `backend/` directory:

```bash
pytest -q
```

A separate GitHub Actions workflow runs the backend test suite on backend code changes and pull requests, without triggering a live dataset collection.

### Run tests

From the `backend/` directory:

```bash
pytest -q
```

## Current implementation

- FastAPI application with root, health-check, live air-quality, 72-hour weather forecast, and live pollution-weather alignment endpoints.
- Keyless OAQ public snapshot client with a retried CPCB/data.gov.in fallback for station-level readings.
- Delhi NCR / city filtering with isolated unit tests.
- Station and pollutant snapshot normalization with unit tests.
- Open-Meteo hourly weather ingestion for temperature, humidity, dew point, wind, pressure, precipitation, cloud cover, boundary-layer height, and solar radiation.
- Timestamp-aware station/weather alignment with a configurable matching tolerance, explicit unmatched records, and station-to-weather-grid distance metadata.
- Provider timezone-aware timestamp parsing; weather model grid values are clearly distinguished from station-local measurements.
- Timestamp-aligned hourly weather records with source units and requested/grid coordinates preserved.
- Append-only CSV history collector with duplicate-record protection.
- Documented system architecture, data-handling conventions, and candidate providers.
- Responsive environmental dashboard served at `/dashboard`, with live AQI station summaries, hourly weather context, schematic station plotting, pollutant-wise station comparisons, AQI category distribution, station search, historical daily AQI trends (when archived data is available), and optional fixed-horizon evaluation/explainability panels.
- Fixed-horizon +1h and +3h Random Forest evaluation pipeline with chronological test splits, persistence comparison, permutation importance, and station-level error summaries. Model reports are displayed only when a committed evaluation report exists; scores are not presented as live forecasts. The OAQ mirror is unofficial and refreshed hourly; verify source timestamps and cross-check important analysis against original providers.

## Engineering principles

1. **Traceability:** preserve provider, location, timestamp, unit and retrieval metadata.
2. **Data quality:** validate observations and expose missing or suspicious values.
3. **Scientific honesty:** never present synthetic or sample values as live measurements.
4. **Reproducibility:** keep processing steps and model evaluation repeatable.
5. **Clear uncertainty:** communicate forecast limitations and confidence appropriately.
6. **Separation of concerns:** distinguish observed measurements, reanalysis, forecasts and derived indicators.

## Problem statement

**SIH 2026 · SIH26082**  
Air Pollution–Weather Coupled Forecasting System (Delhi NCR Focus)  
Ministry of Earth Sciences (MoES) · National Centre for Medium Range Weather Forecasting (NCMRWF)

---

<p align="center">
  Built with Python and a focus on environmental insight, reproducible data, and responsible forecasting.
</p>
