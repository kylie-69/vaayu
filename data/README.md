# Data

This directory documents VAAYU's data layout. Live data is collected at runtime; no real-world dataset is bundled in the repository.

## Layout

- `raw/`: append-only provider snapshots (not committed).
- `history/`: scheduled aligned pollution-weather history.
- `processed/`: generated feature dataset for downstream model experiments.
- `reports/`: generated dataset-quality and descriptive EDA reports.
- `samples/`: small, clearly labelled fixtures suitable for tests and examples.

## Collect an aligned snapshot

From the repository root, install backend requirements and run:

```bash
cd backend
python scripts/collect_aligned_dataset.py
```

The collector fetches the current OAQ air-quality snapshot and a 72-hour Open-Meteo forecast, aligns station observations to the nearest weather hour within a 30-minute tolerance, and appends records to `data/raw/pollution_weather_history.csv` by default.

The scheduled GitHub Actions workflow writes its history to `data/history/pollution_weather_history.csv`.

Useful options:

```bash
python scripts/collect_aligned_dataset.py --city "Delhi NCR"
python scripts/collect_aligned_dataset.py --max-time-difference-minutes 60
python scripts/collect_aligned_dataset.py --output ../../data/raw/custom_history.csv
```

The collector reports matched and unmatched stations separately. It does not fill missing weather values or silently accept matches outside the configured time tolerance. Re-running a collection avoids duplicate station/observation/weather-time/status keys.

## Archive forecast vintages for fixed-horizon modelling

Each scheduled collection now also writes `data/history/weather_forecast_history.csv`. For every station snapshot, it stores the AQI available at forecast issuance, the forecast issuance timestamp, each future weather valid time, lead minutes, station/grid coordinates, and the weather-model values issued for that valid time.

Keeping the **forecast issue time** separate from the **weather valid time** is essential: it lets later experiments use only weather forecasts that were available at the prediction origin, rather than accidentally substituting observed or revised weather for the future. The archive is append-only and deduplicates by forecast issue time, station, and valid time.

The archive is the input foundation for fixed-horizon labels. A future AQI observation must be joined to the forecast valid time within an explicit tolerance, and only after that observation becomes available. The current next-observation model is not silently relabelled as a fixed-horizon forecast.

## Run data-quality checks and EDA

From the `backend/` directory:

```bash
python scripts/analyze_dataset.py
```

The analyzer reads `data/history/pollution_weather_history.csv` by default and writes:

- `data/reports/dataset_quality.json`: machine-readable quality metrics and numeric summaries.
- `data/reports/dataset_quality.md`: human-readable quality and EDA report.

Override paths with `--input`, `--json-output`, and `--markdown-output`. The report covers missing values, duplicate observation keys, timestamp validity, station counts, weather-match coverage, and descriptive AQI, pollutant, and weather summaries. It does not impute missing values or infer causal relationships.

## Build model features

Run from `backend/`:

```bash
python scripts/build_features.py
```

The script reads the aligned history and writes `data/processed/pollution_weather_features.csv`. Features include cyclical hour and weekday encodings, station-specific previous-observation AQI lags and rolling means, PM2.5/PM10 values, weather variables, wind-vector components, and a weather-match indicator. Lag and rolling features use only earlier rows within each station, avoiding future-row leakage. The source observation and weather fields are retained for traceability.

## Evaluate baseline AQI forecasts

From the `backend/` directory:

```bash
python scripts/evaluate_baselines.py
```

The evaluator creates `data/reports/baseline_evaluation.json` and `data/reports/baseline_evaluation.md`. It compares persistence (next AQI equals the current AQI) with a rolling mean of up to the latest three AQI observations. The target is the **next available observation per station**, not a guaranteed one-hour forecast. Actual elapsed minutes are reported so irregular observation cadence remains visible.

The final 20% of observation pairs per station is reserved as a chronological test segment. Baselines use only AQI values available at the prediction origin; no future weather values or future AQI values are used as inputs. Treat metrics cautiously until enough real history has accumulated.

## Train and evaluate a weather-aware AQI model

The model experiment uses the engineered feature CSV:

```bash
cd backend
python scripts/build_features.py
python scripts/train_weather_model.py
```

The training script fits a Random Forest regressor to predict the next available AQI observation for each station. It uses current AQI, past-only AQI features, station coordinates, time encodings, pollutant values, and weather fields matched to the prediction-origin observation. Missing numeric features are median-imputed inside a scikit-learn pipeline fitted on training data only.

A global chronological split reserves the latest 20% of prediction-origin timestamps for testing. The report compares Random Forest with persistence and rolling-mean baselines. Training is skipped when fewer than 20 training samples or no test samples are available. This is deliberately not presented as a fixed one-hour forecast: actual target horizons are reported, and future weather forecasts are not yet included as model inputs.

Outputs:

- `data/reports/weather_model_evaluation.json`
- `data/reports/weather_model_evaluation.md`

## Train fixed-horizon AQI models

After building the fixed-horizon dataset, run:

```bash
python scripts/train_fixed_horizon_models.py
```

This trains independent Random Forest regressors for +1h and +3h AQI. Each horizon is evaluated separately against a persistence baseline (future AQI predicted as the origin AQI). Numeric missing values are imputed using a median imputer fitted only on the training split. The split is chronological, and training pairs whose target timestamps cross into the test period are excluded. Each horizon is skipped independently until it has at least 20 training samples and a non-empty test set.

Outputs:

- `data/reports/fixed_horizon_model_evaluation.json`
- `data/reports/fixed_horizon_model_evaluation.md`

The evaluation report also includes **permutation feature importance** on the held-out test set and MAE/RMSE broken down by station. Permutation importance measures the increase in test MAE when a feature is shuffled; it describes predictive reliance, not causation. Correlated weather variables can share importance, and station-level metrics should be interpreted cautiously when a station has few test samples.

The scheduled collection workflow rebuilds the labelled dataset, runs both horizon experiments, and commits the reports. A skipped model is an expected safe outcome when the archive does not yet contain enough matched future observations; do not interpret skipped or tiny-sample metrics as forecast performance.

## Dataset interpretation

Each row preserves retrieval time, source labels, station coordinates, the air-quality observation time, AQI and pollutant payload, weather match status, matched weather time, time difference, weather-grid coordinates, distance to the grid, and the weather-variable payload.

**Important limitations:**

- OAQ is a public mirror of upstream station data; its snapshot is not a continuous sensor stream.
- Open-Meteo values are numerical weather-model fields, not station-local observations.
- The current collector uses one requested central-Delhi weather grid for all stations. The distance is recorded so spatial limitations remain visible.
- This collector captures the current station snapshot paired against forecast hours. It is not a historical backfill service; repeated scheduled runs are needed to build a time series.
- Keep raw snapshots separate from processed/model-ready data and document any later filtering or imputation.

## Data quality requirements

For each observation, preserve:

- source/provider and retrieval timestamp
- station or grid location
- observation timestamp and timezone
- variable name, value, and unit
- match status, time difference, and missing-value handling

Never mix observed measurements, reanalysis/model outputs, synthetic examples, and VAAYU predictions without explicit labels.


## Historical AQI dashboard API

The dashboard historical trend panel reads the committed `data/history/pollution_weather_history.csv` archive through:

```
GET /api/v1/history/air-quality?days=7
GET /api/v1/history/air-quality?days=30&station_id=STATION_ID
```

The endpoint groups valid station AQI observations by UTC calendar day and returns daily mean, minimum, maximum, and observation count. The dashboard supports 7-, 30-, and 90-day windows and a station selector. Missing dates are left missing; there is no interpolation or synthetic backfill. If the archive is absent or has no matching observations, the API returns an explicit unavailable/empty status. These are descriptive daily summaries, not official regulatory daily AQI calculations.
