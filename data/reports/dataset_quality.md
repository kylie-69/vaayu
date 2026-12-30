# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1272
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1272/1272)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.73% |
| aqi_band | 22 | 1.73% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1250 | 52.0 | 157.546 | 143.0 | 313.0 |
| Pollutant: co | 1229 | 3.0 | 43.198 | 38.0 | 136.0 |
| Pollutant: nh3 | 1050 | 1.0 | 9.053 | 9.0 | 20.0 |
| Pollutant: no2 | 1232 | 3.0 | 36.252 | 34.0 | 106.0 |
| Pollutant: o3 | 1243 | 0.0 | 26.784 | 22.0 | 103.0 |
| Pollutant: pm10 | 1239 | 42.0 | 120.232 | 120.0 | 218.0 |
| Pollutant: pm25 | 1203 | 50.0 | 151.205 | 134.0 | 313.0 |
| Pollutant: so2 | 1070 | 1.0 | 13.343 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1272 | 210.0 | 324.458 | 270.0 | 650.0 |
| Weather: cloud_cover | 1272 | 0.0 | 0.071 | 0.0 | 1.0 |
| Weather: dew_point_2m | 1272 | 4.3 | 5.022 | 4.9 | 6.2 |
| Weather: precipitation | 1272 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1272 | 60.0 | 76.34 | 74.0 | 88.0 |
| Weather: shortwave_radiation | 1272 | 0.0 | 3.933 | 0.0 | 53.0 |
| Weather: surface_pressure | 1272 | 996.9 | 998.709 | 998.9 | 1000.2 |
| Weather: temperature_2m | 1272 | 6.2 | 9.061 | 8.8 | 13.6 |
| Weather: wind_direction_10m | 1272 | 288.0 | 309.246 | 310.0 | 328.0 |
| Weather: wind_speed_10m | 1272 | 2.37 | 2.66 | 2.62 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

