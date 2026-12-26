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

The project is currently in its foundation stage. The repository contains an initial API skeleton and documented candidate data sources; **live ingestion, trained forecasting models, and a production dashboard are not implemented yet.**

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
| Data visualisation | To be selected |
| Frontend | To be selected after API and data contracts are defined |
| Storage | To be selected based on source volume and retention needs |

We will compare machine-learning models with simple baselines before selecting a forecasting approach. A full physics-based coupled atmospheric chemistry model such as WRF-Chem is outside the scope of the initial API skeleton; VAAYU will not claim that level of simulation unless it is actually implemented and validated.

## Data sources

Candidate providers and their intended roles are documented in **[Data Sources](docs/data-sources.md)**.

| Source | Intended use |
|---|---|
| OAQ public mirror (CPCB / Airnet / Aurassure) | Hourly station snapshots |
| OpenAQ | Supplementary measurements and cross-checks |
| Copernicus ERA5 | Historical meteorology and atmospheric context |
| NASA FIRMS | Regional active-fire detections |

Provider coverage, licensing, API limits, units, station metadata and historical availability must be verified before ingestion. Reanalysis, observations, forecasts and derived indicators will remain clearly distinguished.

## Repository structure

```text
vaayu/
├── backend/
│   ├── app/
│   │   └── main.py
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

3. Install dependencies and start the API:

   ```bash
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

4. Open the local endpoints:

   - Health check: http://127.0.0.1:8000/health
   - API documentation: http://127.0.0.1:8000/docs

## Current implementation

- FastAPI application with root and health-check endpoints.
- Initial Python dependency setup.
- Documented system architecture and data-handling conventions.
- Candidate air-quality, meteorological and fire-data providers documented.

Forecast endpoints, automated data ingestion, trained models and the frontend are not available yet.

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
