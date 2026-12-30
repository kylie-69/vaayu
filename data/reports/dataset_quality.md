# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1632
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1632/1632)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.35% |
| aqi_band | 22 | 1.35% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1610 | 52.0 | 161.662 | 148.0 | 316.0 |
| Pollutant: co | 1577 | 3.0 | 42.774 | 38.0 | 139.0 |
| Pollutant: nh3 | 1352 | 1.0 | 9.004 | 9.0 | 22.0 |
| Pollutant: no2 | 1586 | 3.0 | 36.413 | 35.0 | 106.0 |
| Pollutant: o3 | 1595 | 0.0 | 24.071 | 19.0 | 103.0 |
| Pollutant: pm10 | 1599 | 42.0 | 122.163 | 122.0 | 221.0 |
| Pollutant: pm25 | 1551 | 50.0 | 155.7 | 140.0 | 316.0 |
| Pollutant: so2 | 1382 | 1.0 | 13.351 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1632 | 210.0 | 320.717 | 270.0 | 650.0 |
| Weather: cloud_cover | 1632 | 0.0 | 0.551 | 0.0 | 9.0 |
| Weather: dew_point_2m | 1632 | 4.3 | 5.177 | 4.9 | 7.1 |
| Weather: precipitation | 1632 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1632 | 60.0 | 76.099 | 74.0 | 88.0 |
| Weather: shortwave_radiation | 1632 | 0.0 | 75.143 | 0.0 | 576.0 |
| Weather: surface_pressure | 1632 | 996.9 | 998.591 | 998.7 | 1000.2 |
| Weather: temperature_2m | 1632 | 6.2 | 9.274 | 8.8 | 13.9 |
| Weather: wind_direction_10m | 1632 | 288.0 | 305.166 | 304.0 | 328.0 |
| Weather: wind_speed_10m | 1632 | 2.37 | 2.659 | 2.62 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

