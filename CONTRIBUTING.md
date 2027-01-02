# Contributing to VAAYU

Thanks for helping improve VAAYU. The project studies air-quality observations and meteorological context across Delhi NCR, so changes should be reproducible, traceable and careful about scientific claims.

## Before opening a change

1. Read [the architecture notes](docs/architecture.md) and [data-source notes](docs/data-sources.md).
2. Check open issues and existing work to avoid duplicating effort.
3. Keep changes focused; explain the problem they solve and any assumptions they introduce.

## Local setup

The backend is developed from the `backend/` directory:

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
pip install -r requirements.txt
```

Start the API locally:

```bash
uvicorn app.main:app --reload
```

Run the backend tests:

```bash
pytest -q
```

## Engineering expectations

- Preserve provider names, source timestamps, station identifiers and units whenever available.
- Keep observations, forecasts, reanalysis, AQI values, pollutant concentrations and derived indicators distinct.
- Do not replace missing measurements with zero or silently interpolate long gaps.
- Handle upstream timeouts, malformed responses and unavailable providers explicitly.
- Never commit API keys, tokens, local environment files or private datasets.
- Add or update tests when changing parsing, alignment, validation or API behaviour.
- Avoid describing experimental model outputs as operational forecasts.

## Pull requests

A good pull request includes:

- A concise explanation of the issue and the proposed change.
- The files or API behaviour affected.
- Tests run and their results (or a clear reason tests could not be run).
- Any data limitations, assumptions, provider dependencies or follow-up work.

Small, reviewable changes are easier to verify and safer to merge.
