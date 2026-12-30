# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1542
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1542/1542)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.43% |
| aqi_band | 22 | 1.43% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1520 | 52.0 | 160.715 | 147.0 | 316.0 |
| Pollutant: co | 1490 | 3.0 | 42.759 | 38.0 | 138.0 |
| Pollutant: nh3 | 1276 | 1.0 | 9.014 | 9.0 | 21.0 |
| Pollutant: no2 | 1497 | 3.0 | 36.36 | 35.0 | 106.0 |
| Pollutant: o3 | 1507 | 0.0 | 24.527 | 19.0 | 103.0 |
| Pollutant: pm10 | 1509 | 42.0 | 121.708 | 122.0 | 218.0 |
| Pollutant: pm25 | 1464 | 50.0 | 154.68 | 139.0 | 316.0 |
| Pollutant: so2 | 1304 | 1.0 | 13.337 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1542 | 210.0 | 314.339 | 265.0 | 650.0 |
| Weather: cloud_cover | 1542 | 0.0 | 0.058 | 0.0 | 1.0 |
| Weather: dew_point_2m | 1542 | 4.3 | 5.065 | 4.9 | 6.2 |
| Weather: precipitation | 1542 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1542 | 60.0 | 76.805 | 78.0 | 88.0 |
| Weather: shortwave_radiation | 1542 | 0.0 | 45.91 | 0.0 | 403.0 |
| Weather: surface_pressure | 1542 | 996.9 | 998.667 | 998.7 | 1000.2 |
| Weather: temperature_2m | 1542 | 6.2 | 9.004 | 8.6 | 13.6 |
| Weather: wind_direction_10m | 1542 | 288.0 | 305.643 | 304.0 | 328.0 |
| Weather: wind_speed_10m | 1542 | 2.37 | 2.651 | 2.62 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

