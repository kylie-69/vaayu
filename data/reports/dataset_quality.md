# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1001
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1001/1001)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 2.2% |
| aqi_band | 22 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 979 | 52.0 | 153.821 | 139.0 | 297.0 |
| Pollutant: co | 968 | 3.0 | 43.439 | 39.0 | 136.0 |
| Pollutant: nh3 | 825 | 1.0 | 9.088 | 9.0 | 19.0 |
| Pollutant: no2 | 968 | 3.0 | 36.157 | 34.0 | 106.0 |
| Pollutant: o3 | 979 | 2.0 | 29.637 | 25.0 | 103.0 |
| Pollutant: pm10 | 968 | 42.0 | 118.649 | 119.0 | 218.0 |
| Pollutant: pm25 | 941 | 50.0 | 147.057 | 127.0 | 297.0 |
| Pollutant: so2 | 838 | 1.0 | 13.339 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1001 | 240.0 | 352.727 | 300.0 | 650.0 |
| Weather: cloud_cover | 1001 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 1001 | 4.3 | 5.155 | 4.9 | 6.2 |
| Weather: precipitation | 1001 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1001 | 60.0 | 73.273 | 71.0 | 84.0 |
| Weather: shortwave_radiation | 1001 | 0.0 | 4.818 | 0.0 | 53.0 |
| Weather: surface_pressure | 1001 | 997.7 | 999.082 | 999.0 | 1000.2 |
| Weather: temperature_2m | 1001 | 7.2 | 9.773 | 9.4 | 13.6 |
| Weather: wind_direction_10m | 1001 | 300.0 | 313.273 | 313.0 | 328.0 |
| Weather: wind_speed_10m | 1001 | 2.5 | 2.662 | 2.62 | 2.96 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

