<h1 align="center">VAAYU</h1>
<p align="center"><strong>Air Pollution & Weather Intelligence for Delhi NCR</strong></p>
<p align="center">Observe the atmosphere. Understand the patterns. Anticipate pollution.</p>

<p align="center">
  <a href="https://vaayu-api.onrender.com/dashboard">Live Dashboard</a> ·
  <a href="https://vaayu-api.onrender.com/docs">API Docs</a> ·
  <a href="https://vaayu-api.onrender.com/health">Health Check</a>
</p>

---

**VAAYU** is an environmental data and forecasting project that brings air-quality observations and meteorological context together to study pollution patterns across Delhi NCR.

The project is being developed around Smart India Hackathon problem statement **SIH26082 — Air Pollution–Weather Coupled Forecasting System (Delhi NCR Focus)**.

> **Project status:** Active development. The FastAPI backend and dashboard are deployed. Data-provider availability and forecasting performance are still being evaluated; model experiments are not presented as operational live forecasts.

## Why VAAYU?

Air pollution is influenced by more than emissions. Wind, temperature, humidity, rainfall, atmospheric pressure and boundary-layer conditions affect how pollutants disperse or accumulate.

VAAYU combines available station-level air-quality data with weather information to support:
- Live air-quality snapshots for Delhi NCR.
- Hourly weather context and pollution–weather timestamp alignment.
- Historical station-level AQI summaries.
- Reproducible dataset analysis and fixed-horizon model evaluation.

## Live deployment

| Resource | Link |
|---|---|
| Dashboard | [vaayu-api.onrender.com/dashboard](https://vaayu-api.onrender.com/dashboard) |
| API documentation | [vaayu-api.onrender.com/docs](https://vaayu-api.onrender.com/docs) |
| Health check | [vaayu-api.onrender.com/health](https://vaayu-api.onrender.com/health) |

The dashboard is served by the FastAPI application. The deployment is a development release, so upstream data feeds may occasionally be unavailable or return incomplete station coverage.

## What is implemented

- **Air quality:** public station snapshot integration, normalization and city filtering.
- **Weather:** 72-hour hourly forecast data from Open-Meteo.
- **Data alignment:** timestamp-aware matching between station observations and weather data, with configurable tolerance and unmatched records retained explicitly.
- **Historical analytics:** daily station AQI summaries over selectable 1–90 day windows, including mean, minimum, maximum and observation count.
- **Data pipeline:** CSV-based observation history, feature generation, data-quality reports and scheduled GitHub Actions collection workflow.
- **Model evaluation:** chronological fixed-horizon +1h and +3h AQI experiments, compared against a persistence baseline, with evaluation and feature-importance reports.
- **Dashboard:** station summaries, weather context, station search, pollutant comparisons, AQI category distribution and historical trends when archived observations are available.

Model evaluation results are research outputs, not a guarantee of future performance. The system does not claim to run a fully coupled atmospheric chemistry model such as WRF-Chem.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Project/service information |
| GET | `/health` | Service health |
| GET | `/dashboard` | Web dashboard |
| GET | `/api/v1/air-quality/live` | Live air-quality station snapshot |
| GET | `/api/v1/weather/forecast` | 72-hour weather forecast |
| GET | `/api/v1/alignment/live` | Live pollution–weather alignment |
| GET | `/api/v1/history/air-quality` | Historical daily AQI summaries |
| GET | `/api/v1/forecast/evaluation` | Fixed-horizon model evaluation report |
| GET | `/docs` | Interactive OpenAPI documentation |

Some live endpoints depend on third-party data providers. A provider outage, rate limit or missing station feed can result in a temporary unavailable response; check source timestamps and the API response notice before using readings.

## How the system works

```text
Air-quality observations       Weather forecast data
           \                         /
            \                       /
              Data acquisition
                     |
             Validation & cleaning
                     |
            Timestamp alignment
                     |
          Feature engineering / analysis
                     |
           Baselines & model evaluation
                     |
                 FastAPI
                     |
             Dashboard & API
```

This diagram describes the implemented data workflow at a high level; it does not imply that every proposed research component is complete.

## Technology stack

| Layer | Tools |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Data processing | Pandas, NumPy |
| Machine learning | scikit-learn |
| Frontend | HTML, CSS, JavaScript |
| Data storage | CSV-based datasets and reports |
| Testing | pytest |
| Automation | GitHub Actions |
| Deployment | Render |

## Data sources

The providers and integration notes are documented in **[docs/data-sources.md](docs/data-sources.md)**.

| Source | Role |
|---|---|
| OAQ public mirror | Primary public station snapshot integration |
| CPCB / data.gov.in | Fallback source where available |
| OpenAQ | Supplementary measurements and cross-checks |
| Open-Meteo | Hourly weather forecast fields |
| Copernicus ERA5 | Candidate historical meteorological context |
| NASA FIRMS | Candidate regional active-fire indicators |

Source availability, coverage, licensing, units and timestamps can vary. Observations, forecasts, reanalysis and derived indicators must be interpreted separately. Fire detections are contextual indicators, not proof of smoke transport.

## Repository structure

```text
vaayu/
├── .github/
│   └── workflows/             # Backend tests and scheduled data collection
├── backend/
│   ├── app/
│   │   ├── main.py            # FastAPI routes
│   │   ├── dashboard.html     # Web dashboard
│   │   └── services/          # Air-quality, weather and alignment clients
│   ├── scripts/               # Collection, analysis and model pipelines
│   ├── tests/                 # Backend test suite
│   └── requirements.txt
├── data/
│   ├── history/               # Archived observations and forecast vintages
│   ├── processed/             # Prepared datasets
│   └── reports/               # Data-quality and model-evaluation reports
├── docs/
│   ├── architecture.md
│   └── data-sources.md
└── README.md
```

## Run locally

**Requirements:** Python 3.10+

1. Clone the repository:

   ```bash
   git clone https://github.com/kylie-69/vaayu.git
   cd vaayu/backend
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows (PowerShell):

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

4. Start the API:

   ```bash
   uvicorn app.main:app --reload
   ```

5. Open [http://127.0.0.1:8000/dashboard](http://127.0.0.1:8000/dashboard) or visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the API explorer.

The current public OAQ snapshot integration does not require an API key. Optional providers or future integrations may have separate credentials.

## Data collection and tests

Run the aligned dataset collector from the `backend/` directory:

```bash
python scripts/collect_aligned_dataset.py --city "Delhi NCR" --output ../data/history/pollution_weather_history.csv
```

Run the backend test suite from the same directory:

```bash
pytest -q
```

GitHub Actions contains separate workflows for backend tests and scheduled dataset collection. Collection depends on upstream provider availability and should be monitored for gaps or failed runs.

## Engineering principles

1. **Traceability:** retain source, location, timestamp and unit metadata.
2. **Data quality:** validate records and make missing or suspicious values visible.
3. **Scientific honesty:** never label synthetic or stale values as live observations.
4. **Reproducibility:** keep collection, processing and evaluation repeatable.
5. **Clear uncertainty:** distinguish measurements, forecasts, reanalysis and derived indicators.
6. **Baseline-first evaluation:** compare candidate models with simple baselines before considering promotion.

## Problem statement

**Smart India Hackathon 2026 · SIH26082**  
Air Pollution–Weather Coupled Forecasting System (Delhi NCR Focus)  
Ministry of Earth Sciences (MoES) · National Centre for Medium Range Weather Forecasting (NCMRWF)

---

<p align="center">Built with Python for environmental insight, reproducible data and responsible forecasting.</p>
