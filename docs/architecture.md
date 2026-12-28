# VAAYU — Initial Architecture

## Goal

Build a reproducible workflow for studying and forecasting air quality across Delhi NCR, with meteorology treated as a first-class input.

## First-pass workflow

1. **Acquire:** collect air-quality observations and meteorological forecasts from documented providers. The prototype now reads station snapshots from the OAQ mirror and hourly weather forecasts from Open-Meteo.
2. **Validate:** check timestamps, units, station metadata, missing values, and quality flags.
3. **Align:** match pollutant and weather observations by time and location without silently filling gaps.
4. **Explore:** quantify relationships between pollutants and variables such as wind, temperature, humidity, rainfall, and PBL height when available.
5. **Baseline:** build persistence and other simple baselines before testing machine-learning models.
6. **Evaluate:** use chronological validation and report metrics by forecast horizon and location.
7. **Serve:** expose versioned API endpoints for observations and forecast products.
8. **Visualize:** present observations, derived atmospheric indicators, and forecasts as separate data layers.

## Scientific scope

The SIH challenge describes two-way weather–chemistry feedback and asks for a 72-hour outlook, inversion-strength tracking, and stubble-burning plume dispersion analysis.

The initial prototype will not claim to reproduce WRF-Chem or a full coupled atmospheric model. Any proxy indicator must be named, documented, and validated against suitable reference data. A future WRF-Chem integration would require appropriate meteorological inputs, emissions, chemistry configuration, compute resources, and domain expertise.

## Current API

- `GET /`: service identity
- `GET /health`: process health
- `GET /api/v1/air-quality/live`: station-level pollutant and AQI snapshot from the OAQ public mirror
- `GET /api/v1/weather/forecast`: 72 hourly weather-model forecast records for a requested coordinate (Delhi NCR center by default)

The weather endpoint preserves provider units, timezone, requested coordinates, and returned grid-cell coordinates. Boundary-layer height is exposed as a model field; it is not labelled as inversion strength. The next pipeline step is timestamp/location-aware pollutant-weather alignment, followed by baseline forecast evaluation.
