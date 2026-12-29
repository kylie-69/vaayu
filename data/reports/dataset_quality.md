# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 91
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (91/91)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 2 | 2.2% |
| aqi_band | 2 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 89 | 54.0 | 148.82 | 134.0 | 282.0 |
| Pollutant: co | 88 | 3.0 | 38.625 | 34.0 | 129.0 |
| Pollutant: nh3 | 75 | 1.0 | 9.187 | 9.0 | 19.0 |
| Pollutant: no2 | 88 | 4.0 | 36.17 | 33.5 | 106.0 |
| Pollutant: o3 | 89 | 2.0 | 34.258 | 30.0 | 101.0 |
| Pollutant: pm10 | 88 | 42.0 | 116.068 | 117.0 | 218.0 |
| Pollutant: pm25 | 86 | 50.0 | 141.116 | 121.0 | 282.0 |
| Pollutant: so2 | 76 | 1.0 | 13.289 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 91 | 650.0 | 650.0 | 650.0 | 650.0 |
| Weather: cloud_cover | 91 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 91 | 6.0 | 6.0 | 6.0 | 6.0 |
| Weather: precipitation | 91 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 91 | 60.0 | 60.0 | 60.0 | 60.0 |
| Weather: shortwave_radiation | 91 | 53.0 | 53.0 | 53.0 | 53.0 |
| Weather: surface_pressure | 91 | 998.2 | 998.2 | 998.2 | 998.2 |
| Weather: temperature_2m | 91 | 13.6 | 13.6 | 13.6 | 13.6 |
| Weather: wind_direction_10m | 91 | 328.0 | 328.0 | 328.0 | 328.0 |
| Weather: wind_speed_10m | 91 | 2.72 | 2.72 | 2.72 | 2.72 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

