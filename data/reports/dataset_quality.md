# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 273
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (273/273)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 6 | 2.2% |
| aqi_band | 6 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 267 | 52.0 | 148.76 | 134.0 | 282.0 |
| Pollutant: co | 264 | 3.0 | 38.553 | 34.0 | 130.0 |
| Pollutant: nh3 | 225 | 1.0 | 9.164 | 9.0 | 19.0 |
| Pollutant: no2 | 264 | 3.0 | 36.004 | 33.0 | 106.0 |
| Pollutant: o3 | 267 | 2.0 | 35.925 | 30.0 | 103.0 |
| Pollutant: pm10 | 264 | 42.0 | 116.038 | 117.0 | 218.0 |
| Pollutant: pm25 | 258 | 50.0 | 141.097 | 120.0 | 282.0 |
| Pollutant: so2 | 228 | 1.0 | 13.289 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 273 | 430.0 | 543.333 | 550.0 | 650.0 |
| Weather: cloud_cover | 273 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 273 | 6.0 | 6.067 | 6.0 | 6.2 |
| Weather: precipitation | 273 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 273 | 60.0 | 65.0 | 66.0 | 69.0 |
| Weather: shortwave_radiation | 273 | 0.0 | 17.667 | 0.0 | 53.0 |
| Weather: surface_pressure | 273 | 998.2 | 998.933 | 998.9 | 999.7 |
| Weather: temperature_2m | 273 | 11.4 | 12.433 | 12.3 | 13.6 |
| Weather: wind_direction_10m | 273 | 323.0 | 325.667 | 326.0 | 328.0 |
| Weather: wind_speed_10m | 273 | 2.5 | 2.58 | 2.52 | 2.72 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

