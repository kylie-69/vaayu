# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1092
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1092/1092)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 2.01% |
| aqi_band | 22 | 2.01% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1070 | 52.0 | 155.066 | 140.0 | 305.0 |
| Pollutant: co | 1055 | 3.0 | 43.495 | 39.0 | 136.0 |
| Pollutant: nh3 | 900 | 1.0 | 9.077 | 9.0 | 19.0 |
| Pollutant: no2 | 1056 | 3.0 | 36.187 | 34.0 | 106.0 |
| Pollutant: o3 | 1067 | 1.0 | 28.602 | 24.0 | 103.0 |
| Pollutant: pm10 | 1059 | 42.0 | 119.161 | 120.0 | 218.0 |
| Pollutant: pm25 | 1029 | 50.0 | 148.454 | 129.0 | 305.0 |
| Pollutant: so2 | 915 | 1.0 | 13.341 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1092 | 230.0 | 342.5 | 285.0 | 650.0 |
| Weather: cloud_cover | 1092 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 1092 | 4.3 | 5.125 | 4.9 | 6.2 |
| Weather: precipitation | 1092 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1092 | 60.0 | 74.5 | 72.5 | 88.0 |
| Weather: shortwave_radiation | 1092 | 0.0 | 4.417 | 0.0 | 53.0 |
| Weather: surface_pressure | 1092 | 996.9 | 998.9 | 998.95 | 1000.2 |
| Weather: temperature_2m | 1092 | 6.7 | 9.517 | 9.1 | 13.6 |
| Weather: wind_direction_10m | 1092 | 300.0 | 312.583 | 311.5 | 328.0 |
| Weather: wind_speed_10m | 1092 | 2.37 | 2.638 | 2.605 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

