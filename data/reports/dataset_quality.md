# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1362
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1362/1362)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.62% |
| aqi_band | 22 | 1.62% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1340 | 52.0 | 158.687 | 145.0 | 315.0 |
| Pollutant: co | 1316 | 3.0 | 42.994 | 38.0 | 136.0 |
| Pollutant: nh3 | 1125 | 1.0 | 9.042 | 9.0 | 20.0 |
| Pollutant: no2 | 1320 | 3.0 | 36.288 | 34.0 | 106.0 |
| Pollutant: o3 | 1331 | 0.0 | 25.962 | 21.0 | 103.0 |
| Pollutant: pm10 | 1329 | 42.0 | 120.749 | 121.0 | 218.0 |
| Pollutant: pm25 | 1290 | 50.0 | 152.457 | 136.0 | 315.0 |
| Pollutant: so2 | 1148 | 1.0 | 13.34 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1362 | 210.0 | 318.216 | 260.0 | 650.0 |
| Weather: cloud_cover | 1362 | 0.0 | 0.066 | 0.0 | 1.0 |
| Weather: dew_point_2m | 1362 | 4.3 | 5.001 | 4.8 | 6.2 |
| Weather: precipitation | 1362 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1362 | 60.0 | 76.912 | 78.0 | 88.0 |
| Weather: shortwave_radiation | 1362 | 0.0 | 9.158 | 0.0 | 83.0 |
| Weather: surface_pressure | 1362 | 996.9 | 998.662 | 998.7 | 1000.2 |
| Weather: temperature_2m | 1362 | 6.2 | 8.932 | 8.6 | 13.6 |
| Weather: wind_direction_10m | 1362 | 288.0 | 307.842 | 305.0 | 328.0 |
| Weather: wind_speed_10m | 1362 | 2.37 | 2.648 | 2.62 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

