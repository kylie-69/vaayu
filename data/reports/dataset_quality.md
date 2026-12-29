# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 91
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (91/91)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 2 | 2.2% |
| aqi_band | 2 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 89 | 54.0 | 148.82 | 134.0 | 282.0 |
| Pollutant: co | 0 | None | None | None | None |
| Pollutant: nh3 | 0 | None | None | None | None |
| Pollutant: no2 | 0 | None | None | None | None |
| Pollutant: o3 | 0 | None | None | None | None |
| Pollutant: pm10 | 0 | None | None | None | None |
| Pollutant: pm25 | 0 | None | None | None | None |
| Pollutant: so2 | 0 | None | None | None | None |
| Weather: boundary_layer_height | 91 | 505.0 | 505.0 | 505.0 | 505.0 |
| Weather: cloud_cover | 91 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 91 | 6.0 | 6.0 | 6.0 | 6.0 |
| Weather: precipitation | 91 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 91 | 60.0 | 60.0 | 60.0 | 60.0 |
| Weather: shortwave_radiation | 91 | 53.0 | 53.0 | 53.0 | 53.0 |
| Weather: surface_pressure | 91 | 997.7 | 997.7 | 997.7 | 997.7 |
| Weather: temperature_2m | 91 | 13.6 | 13.6 | 13.6 | 13.6 |
| Weather: wind_direction_10m | 91 | 319.0 | 319.0 | 319.0 | 319.0 |
| Weather: wind_speed_10m | 91 | 2.3 | 2.3 | 2.3 | 2.3 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

