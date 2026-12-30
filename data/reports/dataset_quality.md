# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1722
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1722/1722)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.28% |
| aqi_band | 22 | 1.28% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1700 | 52.0 | 162.589 | 149.0 | 316.0 |
| Pollutant: co | 1664 | 3.0 | 42.847 | 38.0 | 140.0 |
| Pollutant: nh3 | 1428 | 1.0 | 8.994 | 9.0 | 23.0 |
| Pollutant: no2 | 1675 | 3.0 | 36.479 | 35.0 | 106.0 |
| Pollutant: o3 | 1683 | 0.0 | 23.979 | 19.0 | 103.0 |
| Pollutant: pm10 | 1689 | 42.0 | 122.581 | 122.0 | 232.0 |
| Pollutant: pm25 | 1638 | 50.0 | 156.712 | 142.0 | 316.0 |
| Pollutant: so2 | 1459 | 1.0 | 13.369 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1722 | 210.0 | 334.268 | 270.0 | 650.0 |
| Weather: cloud_cover | 1722 | 0.0 | 3.084 | 0.0 | 49.0 |
| Weather: dew_point_2m | 1722 | 4.3 | 5.288 | 4.9 | 7.3 |
| Weather: precipitation | 1722 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1722 | 57.0 | 75.101 | 74.0 | 88.0 |
| Weather: shortwave_radiation | 1722 | 0.0 | 96.407 | 0.0 | 576.0 |
| Weather: surface_pressure | 1722 | 995.6 | 998.435 | 998.6 | 1000.2 |
| Weather: temperature_2m | 1722 | 6.2 | 9.615 | 8.8 | 15.8 |
| Weather: wind_direction_10m | 1722 | 288.0 | 304.896 | 302.0 | 328.0 |
| Weather: wind_speed_10m | 1722 | 2.37 | 2.683 | 2.72 | 3.11 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

