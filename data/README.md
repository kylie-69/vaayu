<div align="center">

# 🌬️ VAAYU · DATA

### Data collection, quality, feature engineering & model evaluation

*Reliable environmental insights begin with traceable data.*

[**← Project Overview**](../README.md) · [**Architecture**](../docs/architecture.md) · [**Data Sources**](../docs/data-sources.md) · [**Live Dashboard**](https://vaayu-api.onrender.com/dashboard)

</div>

---

## Overview

This directory documents how VAAYU stores, validates and prepares air-quality and weather data for analysis.

The pipeline combines public station-level air-quality snapshots with hourly meteorological forecast fields. It preserves timestamps, source information and match quality so that measurements, forecasts and derived features remain distinguishable.

> [!IMPORTANT]
> Data availability and station coverage depend on upstream providers. A collected snapshot is not a continuous sensor stream, and model evaluation results must not be interpreted as operational forecast guarantees.

## Contents

- [Directory Layout](#directory-layout)
- [Collect Aligned Observations](#collect-aligned-observations)
- [Archive Weather Forecast Vintages](#archive-weather-forecast-vintages)
- [Run Data Quality Checks](#run-data-quality-checks)
- [Build Model Features](#build-model-features)
- [Evaluate Baseline Models](#evaluate-baseline-models)
- [Run Weather-Aware Experiments](#run-weather-aware-experiments)
- [Train Fixed-Horizon Models](#train-fixed-horizon-models)
- [Historical AQI Dashboard API](#historical-aqi-dashboard-api)
- [Data Interpretation & Limitations](#data-interpretation--limitations)
- [Data Quality Principles](#data-quality-principles)

## Directory Layout

| Directory | Purpose |
|:--|:--|
| `raw/` | Append-only provider snapshots; generated locally and not committed. |
| `history/` | Scheduled aligned pollution–weather observations and forecast-vintage archives. |
| `processed/` | Generated feature and fixed-horizon datasets for model experiments. |
| `reports/` | Machine-readable and human-readable quality, analysis and evaluation reports. |
| `samples/` | Small, clearly labelled fixtures for tests and examples. |

## Collect Aligned Observations

Run commands from the `backend/` directory. Install dependencies first:

```bash
pip install -r requirements.txt
```

Collect a snapshot:

```bash
python scripts/collect_aligned_dataset.py
```

The collector retrieves the current OAQ air-quality snapshot and a 72-hour Open-Meteo forecast. It aligns each station observation to the nearest weather hour within a configurable time tolerance.

**Default output:** `data/raw/pollution_weather_history.csv`

The scheduled GitHub Actions workflow writes its archive to:

`data/history/pollution_weather_history.csv`

### Useful options

```bash
python scripts/collect_aligned_dataset.py --city "Delhi NCR"
python scripts/collect_aligned_dataset.py --max-time-difference-minutes 60
python scripts/collect_aligned_dataset.py --output ../../data/raw/custom_history.csv
```

### Collection behaviour

- Matched and unmatched stations are reported separately.
- Missing weather values are not silently filled.
- Matches outside the configured time tolerance are rejected.
- Repeated collection avoids duplicate station/observation/weather-time/status keys.

## Archive Weather Forecast Vintages

Scheduled collection also writes `data/history/weather_forecast_history.csv`.

For each station snapshot, the archive stores:

- AQI available at forecast issuance.
- Forecast issuance timestamp.
- Future weather valid time and lead time in minutes.
- Station and weather-grid coordinates.
- Weather-model values issued for that valid time.

**Why keep issue time and valid time separate?**

The forecast issue time identifies when a weather forecast was available. The valid time identifies when that forecast applies. Preserving both prevents experiments from accidentally using observed or revised weather that was unavailable at the prediction origin.

The archive is append-only and deduplicates by forecast issue time, station and valid time.

A future AQI observation must be joined to the relevant forecast valid time using an explicit tolerance, and only after that observation becomes available. The next-observation experiment must not be relabelled as a fixed-horizon forecast.

## Run Data Quality Checks

From `backend/`, run:

```bash
python scripts/analyze_dataset.py
```

The analyzer reads `data/history/pollution_weather_history.csv` by default and generates:

| Output | Description |
|:--|:--|
| `data/reports/dataset_quality.json` | Machine-readable quality metrics and numeric summaries. |
| `data/reports/dataset_quality.md` | Human-readable data-quality and exploratory analysis report. |

Override the input and output paths with `--input`, `--json-output` and `--markdown-output`.

The report covers missing values, duplicate observation keys, timestamp validity, station counts, weather-match coverage, and descriptive AQI, pollutant and weather summaries. It does not impute missing values or infer causal relationships.

## Build Model Features

From `backend/`, run:

```bash
python scripts/build_features.py
```

**Output:** `data/processed/pollution_weather_features.csv`

The feature pipeline includes:

- Cyclical hour and weekday encodings.
- Station-specific previous-observation AQI lags and rolling means.
- PM2.5 and PM10 measurements.
- Weather variables and wind-vector components.
- A weather-match indicator.

Lag and rolling features use only earlier rows within each station to avoid future-row leakage. Source observation and weather fields are retained for traceability.

## Evaluate Baseline Models

From `backend/`, run:

```bash
python scripts/evaluate_baselines.py
```

**Outputs:**
- `data/reports/baseline_evaluation.json`
- `data/reports/baseline_evaluation.md`

The evaluator compares:

1. **Persistence:** predict the next AQI as the current AQI.
2. **Rolling mean:** use the mean of up to the latest three AQI observations.

The target is the **next available observation per station**, not a guaranteed one-hour forecast. Actual elapsed minutes are reported so irregular observation cadence remains visible.

The final 20% of observation pairs per station is reserved as a chronological test segment. Inputs use only AQI values available at prediction time; future AQI and future weather values are not used. Interpret metrics cautiously until enough real history has accumulated.

## Run Weather-Aware Experiments

Build features and train the weather-aware model:

```bash
python scripts/build_features.py
python scripts/train_weather_model.py
```

The experiment fits a Random Forest regressor to predict the next available AQI observation for each station. Inputs include current AQI, past-only AQI features, station coordinates, time encodings, pollutant values and weather fields matched to the prediction-origin observation.

Missing numeric features are median-imputed inside a scikit-learn pipeline fitted on training data only.

A global chronological split reserves the latest 20% of prediction-origin timestamps for testing. The report compares the Random Forest with persistence and rolling-mean baselines.

Training is skipped when fewer than 20 training samples or no test samples are available. This experiment is **not** presented as a fixed one-hour forecast: actual target horizons are reported, and future weather forecasts are not yet model inputs.

**Outputs:**
- `data/reports/weather_model_evaluation.json`
- `data/reports/weather_model_evaluation.md`

## Train Fixed-Horizon Models

After building the fixed-horizon dataset, run:

```bash
python scripts/train_fixed_horizon_models.py
```

The pipeline trains separate Random Forest regressors for **+1-hour** and **+3-hour** AQI. Each horizon is evaluated independently against a persistence baseline, which predicts future AQI using the AQI at the prediction origin.

Evaluation safeguards:

- Median imputation is fitted on the training split only.
- Data is split chronologically.
- Training pairs whose target timestamps cross into the test period are excluded.
- Each horizon is skipped independently until it has at least 20 training samples and a non-empty test set.

**Outputs:**
- `data/reports/fixed_horizon_model_evaluation.json`
- `data/reports/fixed_horizon_model_evaluation.md`

The report includes permutation feature importance on the held-out test set and MAE/RMSE by station. Permutation importance measures the increase in test MAE when a feature is shuffled; it indicates predictive reliance, not causation. Correlated weather variables can share importance, and station-level metrics require caution when sample counts are small.

The scheduled collection workflow rebuilds the labelled dataset, runs both horizon experiments and commits reports. A model being skipped is an expected safe outcome when the archive lacks enough matched future observations. Skipped or tiny-sample results are not evidence of forecast performance.

## Historical AQI Dashboard API

The dashboard's historical trend panel reads the committed `data/history/pollution_weather_history.csv` archive through the API:

```http
GET /api/v1/history/air-quality?days=7
GET /api/v1/history/air-quality?days=30&station_id=STATION_ID
```

The endpoint groups valid station AQI observations by UTC calendar day and returns:

- Daily mean AQI.
- Daily minimum and maximum AQI.
- Observation count.

The dashboard supports 7-, 30- and 90-day windows and a station selector. Missing dates remain missing; there is no interpolation or synthetic backfill. If the archive is absent or contains no matching observations, the API returns an explicit unavailable or empty status.

These are descriptive daily summaries, **not official regulatory daily AQI calculations**.

## Data Interpretation & Limitations

Each aligned row preserves retrieval time, source labels, station coordinates, air-quality observation time, AQI and pollutant payload, weather match status, matched weather time, time difference, weather-grid coordinates, distance to the grid and weather-variable payload.

Keep these distinctions clear:

| Data type | Interpretation |
|:--|:--|
| Air-quality snapshot | Public station data retrieved from an upstream mirror; not a continuous sensor stream. |
| Open-Meteo fields | Numerical weather-model forecast values, not station-local weather observations. |
| Historical archive | A time series built through repeated scheduled collection, not a historical backfill service. |
| Processed features | Derived inputs for analysis and experiments; retain source traceability. |
| Model predictions | Experimental outputs; not official AQI readings or guaranteed forecasts. |

Additional limitations:

- The collector currently requests one central-Delhi weather grid for all stations. Grid distance is recorded so spatial limitations remain visible.
- Repeated scheduled runs are required to build a time series.
- Provider coverage, timestamps and availability may vary.
- Filtering and imputation must be documented rather than hidden.

## Data Quality Principles

For every observation, preserve:

1. **Source** — provider and retrieval timestamp.
2. **Location** — station or weather-grid coordinates.
3. **Time** — observation timestamp and timezone.
4. **Measurement** — variable name, value and unit.
5. **Alignment** — match status, time difference and missing-value handling.

Never mix observed measurements, reanalysis/model outputs, synthetic examples and VAAYU predictions without explicit labels.

---

<div align="center">

[**VAAYU Repository**](../README.md) · [**Architecture**](../docs/architecture.md) · [**Data Sources**](../docs/data-sources.md)

*Traceable data. Reproducible experiments. Responsible forecasting.*

</div>
