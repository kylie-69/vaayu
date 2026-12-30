# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1182
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1182/1182)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.86% |
| aqi_band | 22 | 1.86% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1160 | 52.0 | 156.328 | 142.0 | 309.0 |
| Pollutant: co | 1142 | 3.0 | 43.387 | 39.0 | 136.0 |
| Pollutant: nh3 | 975 | 1.0 | 9.066 | 9.0 | 19.0 |
| Pollutant: no2 | 1144 | 3.0 | 36.218 | 34.0 | 106.0 |
| Pollutant: o3 | 1155 | 0.0 | 27.661 | 23.0 | 103.0 |
| Pollutant: pm10 | 1149 | 42.0 | 119.696 | 120.0 | 218.0 |
| Pollutant: pm25 | 1116 | 50.0 | 149.861 | 132.0 | 309.0 |
| Pollutant: so2 | 992 | 1.0 | 13.347 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1182 | 220.0 | 333.173 | 270.0 | 650.0 |
| Weather: cloud_cover | 1182 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 1182 | 4.3 | 5.077 | 4.9 | 6.2 |
| Weather: precipitation | 1182 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1182 | 60.0 | 75.452 | 74.0 | 88.0 |
| Weather: shortwave_radiation | 1182 | 0.0 | 4.08 | 0.0 | 53.0 |
| Weather: surface_pressure | 1182 | 996.9 | 998.786 | 998.9 | 1000.2 |
| Weather: temperature_2m | 1182 | 6.4 | 9.279 | 8.8 | 13.6 |
| Weather: wind_direction_10m | 1182 | 290.0 | 310.864 | 310.0 | 328.0 |
| Weather: wind_speed_10m | 1182 | 2.37 | 2.651 | 2.62 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

