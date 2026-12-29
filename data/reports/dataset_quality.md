# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 364
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (364/364)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 8 | 2.2% |
| aqi_band | 8 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 356 | 52.0 | 149.0 | 134.0 | 282.0 |
| Pollutant: co | 352 | 3.0 | 38.884 | 35.0 | 130.0 |
| Pollutant: nh3 | 300 | 1.0 | 9.153 | 9.0 | 19.0 |
| Pollutant: no2 | 352 | 3.0 | 36.011 | 34.0 | 106.0 |
| Pollutant: o3 | 356 | 2.0 | 36.051 | 30.0 | 103.0 |
| Pollutant: pm10 | 352 | 42.0 | 116.19 | 117.0 | 218.0 |
| Pollutant: pm25 | 344 | 50.0 | 141.395 | 120.0 | 282.0 |
| Pollutant: so2 | 304 | 1.0 | 13.286 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 364 | 355.0 | 496.25 | 490.0 | 650.0 |
| Weather: cloud_cover | 364 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 364 | 5.5 | 5.925 | 6.0 | 6.2 |
| Weather: precipitation | 364 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 364 | 60.0 | 66.5 | 67.5 | 71.0 |
| Weather: shortwave_radiation | 364 | 0.0 | 13.25 | 0.0 | 53.0 |
| Weather: surface_pressure | 364 | 998.2 | 999.25 | 999.3 | 1000.2 |
| Weather: temperature_2m | 364 | 10.6 | 11.975 | 11.85 | 13.6 |
| Weather: wind_direction_10m | 364 | 320.0 | 324.25 | 324.5 | 328.0 |
| Weather: wind_speed_10m | 364 | 2.5 | 2.572 | 2.535 | 2.72 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

