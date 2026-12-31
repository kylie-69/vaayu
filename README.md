<div align="center">

# 🌬️ VAAYU

### Air Pollution & Weather Intelligence for Delhi NCR

*Observe the atmosphere. Understand the patterns. Anticipate pollution.*

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Status](https://img.shields.io/badge/Status-Active%20Development-orange)](#project-status)
[![Deployment](https://img.shields.io/badge/Deployment-Render-46E3B7?logo=render&logoColor=black)](https://render.com/)

[**🚀 Live Dashboard**](https://vaayu-api.onrender.com/dashboard) · [**API Documentation**](https://vaayu-api.onrender.com/docs) · [**Health Check**](https://vaayu-api.onrender.com/health)

</div>

---

## Overview

**VAAYU** is an environmental data and forecasting project that brings air-quality observations and meteorological context together to study pollution patterns across **Delhi NCR**.

The project is being developed around Smart India Hackathon problem statement **SIH26082 — Air Pollution–Weather Coupled Forecasting System (Delhi NCR Focus)**.

> [!IMPORTANT]
> **Project status: Active development.** The FastAPI backend and dashboard are deployed. Data-provider availability and forecasting performance are still being evaluated. Model experiments are research outputs, not operational live forecasts.

## Contents

- [Why VAAYU?](#why-vaayu)
- [Live Deployment](#live-deployment)
- [Implemented Features](#implemented-features)
- [System Workflow](#system-workflow)
- [API Reference](#api-reference)
- [Technology Stack](#technology-stack)
- [Data Sources](#data-sources)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Data Collection & Tests](#data-collection--tests)
- [Engineering Principles](#engineering-principles)
- [Problem Statement](#problem-statement)

---

## Why VAAYU?

Air pollution is influenced by more than emissions. Wind, temperature, humidity, rainfall, atmospheric pressure and boundary-layer conditions affect how pollutants disperse or accumulate.

VAAYU combines available station-level air-quality data with weather information to support:

- Live air-quality snapshots for Delhi NCR.
- Hourly weather context and pollution–weather timestamp alignment.
- Historical station-level AQI summaries.
- Reproducible dataset analysis and fixed-horizon model evaluation.

## Live Deployment

| Service | Availability |
|:--|:--|
| **Web Dashboard** | [Open Dashboard](https://vaayu-api.onrender.com/dashboard) |
| **API Explorer** | [Open API Docs](https://vaayu-api.onrender.com/docs) |
| **Health Endpoint** | [Check Service](https://vaayu-api.onrender.com/health) |

The dashboard is served by the FastAPI application. This is a development release: upstream data feeds may occasionally be unavailable or return incomplete station coverage.

## Implemented Features

| Component | What it does |
|:--|:--|
| **Air Quality** | Integrates public station snapshots, normalizes readings and supports city filtering. |
| **Weather** | Retrieves 72-hour hourly forecast data from Open-Meteo. |
| **Data Alignment** | Matches station observations with weather data using timestamps and configurable tolerance; unmatched records remain explicit. |
| **Historical Analytics** | Produces daily station AQI summaries over selectable 1–90 day windows, including mean, minimum, maximum and observation count. |
| **Data Pipeline** | Maintains CSV-based observation history, feature generation and data-quality reports, with scheduled GitHub Actions collection. |
| **Model Evaluation** | Runs chronological +1h and +3h AQI experiments against a persistence baseline, with evaluation and feature-importance reports. |
| **Dashboard** | Presents station summaries, weather context, station search, pollutant comparisons, AQI category distribution and historical trends when archived observations are available. |

Model evaluation results are research outputs, not a guarantee of future performance. VAAYU does **not** claim to run a fully coupled atmospheric chemistry model such as WRF-Chem.

## System Workflow

```text
  Air-quality observations       Weather forecast data
              \                    /
               \                  /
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

*This illustrates the implemented data workflow at a high level. It does not imply that every proposed research component is complete.*

## API Reference

| Method | Endpoint | Description |
|:--:|:--|:--|
| `GET` | `/` | Project and service information |
| `GET` | `/health` | Service health |
| `GET` | `/dashboard` | Web dashboard |
| `GET` | `/api/v1/air-quality/live` | Live air-quality station snapshot |
| `GET` | `/api/v1/weather/forecast` | 72-hour weather forecast |
| `GET` | `/api/v1/alignment/live` | Live pollution–weather alignment |
| `GET` | `/api/v1/history/air-quality` | Historical daily AQI summaries |
| `GET` | `/api/v1/forecast/evaluation` | Fixed-horizon model evaluation report |
| `GET` | `/docs` | Interactive OpenAPI documentation |

Some live endpoints depend on third-party data providers. Provider outages, rate limits or missing station feeds can cause temporary unavailable responses. Check source timestamps and API notices before using readings.

## Technology Stack

| Layer | Technologies |
|:--|:--|
| **Backend** | Python · FastAPI · Uvicorn |
| **Data Processing** | Pandas · NumPy |
| **Machine Learning** | scikit-learn |
| **Frontend** | HTML · CSS · JavaScript |
| **Data Storage** | CSV datasets and reports |
| **Testing** | pytest |
| **Automation** | GitHub Actions |
| **Deployment** | Render |

## Data Sources

Provider details and integration notes are maintained in **[docs/data-sources.md](docs/data-sources.md)**.

| Source | Intended Role |
|:--|:--|
| OAQ public mirror | Primary public station snapshot integration |
| CPCB / data.gov.in | Fallback source where available |
| OpenAQ | Supplementary measurements and cross-checks |
| Open-Meteo | Hourly weather forecast fields |
| Copernicus ERA5 | Candidate historical meteorological context |
| NASA FIRMS | Candidate regional active-fire indicators |

> Source availability, coverage, licensing, units and timestamps can vary. Observations, forecasts, reanalysis and derived indicators must be interpreted separately. Fire detections are contextual indicators, not proof of smoke transport.

## Repository Structure

```text
vaayu/
├── .github/
│   └── workflows/             # Tests and scheduled data collection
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
│   └── reports/               # Data-quality and model reports
├── docs/
│   ├── architecture.md
│   └── data-sources.md
└── README.md
```

## Getting Started

### Prerequisites

- Python **3.10 or newer**
- Git

### 1. Clone the repository

```bash
git clone https://github.com/kylie-69/vaayu.git
cd vaayu/backend
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

<details>
<summary><strong>Windows (PowerShell)</strong></summary>

```powershell
.venv\Scripts\Activate.ps1
```

</details>

<details>
<summary><strong>macOS / Linux</strong></summary>

```bash
source .venv/bin/activate
```

</details>

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the development server

```bash
uvicorn app.main:app --reload
```

### 5. Open VAAYU locally

- Dashboard: [http://127.0.0.1:8000/dashboard](http://127.0.0.1:8000/dashboard)
- API Explorer: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

The current public OAQ snapshot integration does not require an API key. Optional providers or future integrations may have separate credentials.

## Data Collection & Tests

Run the aligned dataset collector from the `backend/` directory:

```bash
python scripts/collect_aligned_dataset.py --city "Delhi NCR" --output ../data/history/pollution_weather_history.csv
```

Run the backend test suite:

```bash
pytest -q
```

GitHub Actions contains separate workflows for backend tests and scheduled dataset collection. Collection depends on upstream provider availability and should be monitored for gaps or failed runs.

## Engineering Principles

1. **Traceability** — retain source, location, timestamp and unit metadata.
2. **Data quality** — validate records and make missing or suspicious values visible.
3. **Scientific honesty** — never label synthetic or stale values as live observations.
4. **Reproducibility** — keep collection, processing and evaluation repeatable.
5. **Clear uncertainty** — distinguish measurements, forecasts, reanalysis and derived indicators.
6. **Baseline-first evaluation** — compare candidate models with simple baselines before considering promotion.

## Problem Statement

**Smart India Hackathon 2026 · SIH26082**

**Air Pollution–Weather Coupled Forecasting System (Delhi NCR Focus)**

Ministry of Earth Sciences (MoES) · National Centre for Medium Range Weather Forecasting (NCMRWF)

---

<div align="center">

*Built with Python for environmental insight, reproducible data and responsible forecasting.*

**VAAYU** · Delhi NCR

</div>
