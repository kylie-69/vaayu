# Data

This directory documents the project's data layout. No real-world dataset is bundled yet.

## Planned layout

- `raw/`: immutable source downloads (not committed).
- `processed/`: cleaned and aligned datasets (not committed).
- `samples/`: small, clearly labelled fixtures suitable for tests and examples.

## Data requirements

For each observation, preserve:

- source/provider and retrieval timestamp
- station or grid location
- observation timestamp and timezone
- variable name, value, and unit
- quality flags and missing-value handling

Never mix observed measurements, reanalysis/model outputs, synthetic examples, and VAAYU predictions without explicit labels.
