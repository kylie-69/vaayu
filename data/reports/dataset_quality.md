# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1812
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1812/1812)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.21% |
| aqi_band | 22 | 1.21% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1790 | 52.0 | 163.515 | 150.0 | 317.0 |
| Pollutant: co | 1751 | 3.0 | 42.92 | 38.0 | 141.0 |
| Pollutant: nh3 | 1504 | 1.0 | 8.984 | 9.0 | 24.0 |
| Pollutant: no2 | 1764 | 3.0 | 36.549 | 35.0 | 106.0 |
| Pollutant: o3 | 1771 | 0.0 | 24.089 | 19.0 | 103.0 |
| Pollutant: pm10 | 1779 | 42.0 | 122.982 | 123.0 | 238.0 |
| Pollutant: pm25 | 1725 | 50.0 | 157.719 | 143.0 | 317.0 |
| Pollutant: so2 | 1535 | 1.0 | 13.39 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1812 | 210.0 | 346.225 | 285.0 | 650.0 |
| Weather: cloud_cover | 1812 | 0.0 | 7.649 | 0.0 | 95.0 |
| Weather: dew_point_2m | 1812 | 4.3 | 5.383 | 4.9 | 7.3 |
| Weather: precipitation | 1812 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1812 | 56.0 | 74.152 | 73.5 | 88.0 |
| Weather: shortwave_radiation | 1812 | 0.0 | 109.549 | 0.0 | 576.0 |
| Weather: surface_pressure | 1812 | 995.2 | 998.274 | 998.6 | 1000.2 |
| Weather: temperature_2m | 1812 | 6.2 | 9.922 | 9.1 | 15.8 |
| Weather: wind_direction_10m | 1812 | 288.0 | 304.653 | 302.0 | 328.0 |
| Weather: wind_speed_10m | 1812 | 2.37 | 2.693 | 2.72 | 3.11 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

