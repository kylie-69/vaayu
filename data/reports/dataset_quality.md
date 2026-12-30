# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1452
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1452/1452)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.52% |
| aqi_band | 22 | 1.52% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1430 | 52.0 | 159.731 | 146.0 | 316.0 |
| Pollutant: co | 1403 | 3.0 | 42.844 | 38.0 | 137.0 |
| Pollutant: nh3 | 1200 | 1.0 | 9.031 | 9.0 | 21.0 |
| Pollutant: no2 | 1408 | 3.0 | 36.327 | 34.0 | 106.0 |
| Pollutant: o3 | 1419 | 0.0 | 25.203 | 20.0 | 103.0 |
| Pollutant: pm10 | 1419 | 42.0 | 121.237 | 121.0 | 218.0 |
| Pollutant: pm25 | 1377 | 50.0 | 153.605 | 137.0 | 316.0 |
| Pollutant: so2 | 1226 | 1.0 | 13.338 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1452 | 210.0 | 314.917 | 265.0 | 650.0 |
| Weather: cloud_cover | 1452 | 0.0 | 0.062 | 0.0 | 1.0 |
| Weather: dew_point_2m | 1452 | 4.3 | 5.013 | 4.9 | 6.2 |
| Weather: precipitation | 1452 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1452 | 60.0 | 77.041 | 78.0 | 88.0 |
| Weather: shortwave_radiation | 1452 | 0.0 | 23.776 | 0.0 | 245.0 |
| Weather: surface_pressure | 1452 | 996.9 | 998.658 | 998.7 | 1000.2 |
| Weather: temperature_2m | 1452 | 6.2 | 8.911 | 8.6 | 13.6 |
| Weather: wind_direction_10m | 1452 | 288.0 | 306.612 | 305.0 | 328.0 |
| Weather: wind_speed_10m | 1452 | 2.37 | 2.654 | 2.62 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

