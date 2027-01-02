# VAAYU Model Evaluation Protocol

This document describes the minimum reporting standard for fixed-horizon AQI experiments. It is a protocol, not a claim that a model has passed evaluation.

## 1. Define the prediction task

For every experiment, record:

- Target: station-level AQI, with the source and AQI definition stated.
- Forecast horizons: report each horizon separately (the current experiment tracks +1 hour and +3 hours).
- Issue time and target/valid time, stored in an unambiguous timezone.
- Station inclusion rules and the number of usable samples per station and horizon.
- Feature availability at prediction time.

Do not mix pollutant concentrations, CPCB sub-indices and AQI as if they were interchangeable targets.

## 2. Build the evaluation dataset

1. Preserve the original observation timestamp, retrieval timestamp, station ID, source and units.
2. Sort records chronologically before constructing features or labels.
3. Join weather context using documented timestamp and location tolerances.
4. Keep unmatched or invalid records visible in data-quality diagnostics.
5. Exclude features that would not have been available at the forecast issue time.
6. Record the dataset date range, source coverage, filtering rules and final sample count.

Never use future observations to fill predictor values for an earlier forecast issue time.

## 3. Use chronological validation

Use time-ordered train, validation and test periods. Do not randomly shuffle time-series rows.

- Fit preprocessing and model parameters on training data only.
- Use validation data for model selection and tuning.
- Keep the final test period untouched until the experiment is fixed.
- Where feasible, use a later winter or held-out time block to test temporal robustness.
- Document gaps, station changes and periods with unusual provider coverage.

## 4. Compare against simple baselines

At minimum, compare each candidate model with a persistence baseline: the most recent eligible AQI value carried forward to the target horizon.

Report candidate and baseline results on the same timestamps and stations. A model should not be described as an improvement unless the comparison uses identical evaluation samples.

## 5. Report metrics transparently

For each horizon, report:

- Number of evaluated samples and stations.
- MAE and RMSE, with units and target definition.
- Baseline metrics and the candidate-minus-baseline difference.
- Results by station where sample size permits.
- Missing-data coverage and any excluded periods.

Do not present a single aggregate score without its evaluation window, sample count and baseline context.

## 6. Reproducibility record

Each evaluation report should identify:

- Dataset path or version and date range.
- Feature list and target construction.
- Train/validation/test date boundaries.
- Model class, important parameters and random seed where applicable.
- Software/runtime versions when they affect reproducibility.
- Exact command used to run the experiment.

## 7. Interpretation boundaries

Historical reanalysis and archived observations are not equivalent to operational forecast inputs. Clearly label hindcast experiments and disclose when historical weather fields come from reanalysis rather than archived forecast cycles.

Model performance can vary by station, season, horizon and data-provider coverage. Evaluation results are research evidence, not a guarantee of future performance or a substitute for official public-health guidance.
