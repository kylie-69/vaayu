# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 2174
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (2174/2174)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 24 | 1.1% |
| aqi_band | 24 | 1.1% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 2150 | 52.0 | 167.292 | 153.0 | 325.0 |
| Pollutant: co | 2101 | 3.0 | 43.031 | 39.0 | 142.0 |
| Pollutant: nh3 | 1808 | 1.0 | 8.954 | 9.0 | 24.0 |
| Pollutant: no2 | 2120 | 3.0 | 36.831 | 35.0 | 106.0 |
| Pollutant: o3 | 2125 | 0.0 | 25.658 | 21.0 | 109.0 |
| Pollutant: pm10 | 2139 | 42.0 | 124.478 | 124.0 | 258.0 |
| Pollutant: pm25 | 2073 | 50.0 | 161.803 | 147.0 | 325.0 |
| Pollutant: so2 | 1839 | 1.0 | 13.43 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 2174 | 210.0 | 360.52 | 320.0 | 650.0 |
| Weather: cloud_cover | 2174 | 0.0 | 22.861 | 0.0 | 100.0 |
| Weather: dew_point_2m | 2174 | 4.3 | 5.715 | 5.2 | 7.9 |
| Weather: precipitation | 2174 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 2174 | 56.0 | 72.673 | 70.5 | 88.0 |
| Weather: shortwave_radiation | 2174 | 0.0 | 98.594 | 0.0 | 576.0 |
| Weather: surface_pressure | 2174 | 994.6 | 997.75 | 998.0 | 1000.2 |
| Weather: temperature_2m | 2174 | 6.2 | 10.567 | 10.0 | 15.8 |
| Weather: wind_direction_10m | 2174 | 283.0 | 302.461 | 300.0 | 328.0 |
| Weather: wind_speed_10m | 2174 | 2.27 | 2.684 | 2.69 | 3.11 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

