# VAAYU
### Air Pollution–Weather Intelligence for Delhi NCR

VAAYU is an open-source project exploring how atmospheric conditions influence air pollution across Delhi NCR. It is being developed around Smart India Hackathon problem statement **SIH26082 — Air Pollution–Weather Coupled Forecasting System (Delhi NCR Focus)**.

> **Current status:** Early development. The repository currently contains the project foundation and a minimal API health endpoint. Forecasts, live data ingestion, and coupled modelling are not implemented yet.

## The problem

Air quality is shaped by more than emissions alone. Wind, temperature, humidity, atmospheric stability, and planetary boundary layer (PBL) height influence how pollutants accumulate and disperse. Winter inversions can trap pollution near the surface, while regional fire activity can contribute to pollution episodes.

The challenge calls for a 72-hour Delhi NCR outlook that connects meteorology with pollutants such as PM2.5, PM10, ground-level ozone (O3), and NOx.

## What we are building

- A traceable pipeline for air-quality and meteorological observations.
- Exploratory analysis of weather–pollution relationships.
- Atmospheric-risk indicators, including inversion and ventilation conditions, where input data supports them.
- A forecasting workflow with clear baselines and honest evaluation.
- A 72-hour forecast interface for Delhi NCR.
- Documentation that distinguishes observed data, derived indicators, and model predictions.

## Technical direction

| Layer | Initial choice |
|---|---|
| API | Python + FastAPI |
| Data processing | Pandas, NumPy |
| Modelling | scikit-learn; evaluate stronger approaches against baselines |
| Frontend | To be selected after the data/API contract is stable |
| Storage | To be selected based on data volume and deployment needs |

A physics-based coupled model such as WRF-Chem is a substantial scientific-computing effort. We will not claim two-way atmospheric chemistry coupling unless it is genuinely implemented and validated. The first milestone is a reproducible data and modelling pipeline.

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
│   └── architecture.md
├── .gitignore
└── README.md
```

## Run the API locally

Python 3.10+ is recommended.

```bash
cd backend
python -m venv .venv
```

Activate the environment:

- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and start the development server:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/health` to check the API and `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Development roadmap

- [x] Initialize repository and API skeleton
- [ ] Identify reliable historical and near-real-time air-quality data sources
- [ ] Identify matching meteorological data sources
- [ ] Build data cleaning, alignment, and validation pipeline
- [ ] Establish baseline forecasts and evaluation metrics
- [ ] Develop and validate weather-aware forecasting features
- [ ] Investigate inversion and plume-dispersion indicators
- [ ] Build and deploy the 72-hour Delhi NCR dashboard

## Principles

1. Never label sample or synthetic values as live observations.
2. Keep source, timestamp, unit, and station/location metadata with every observation.
3. Compare models against simple baselines before claiming improvement.
4. Report uncertainty and missing data instead of hiding them.
5. Separate measured values, derived indicators, and forecasts in the UI.

## Problem statement

SIH 2026 · **SIH26082** · Ministry of Earth Sciences (MoES) · National Centre for Medium Range Weather Forecasting (NCMRWF).

---

Built incrementally with a focus on reproducibility, scientific honesty, and practical environmental insight.
