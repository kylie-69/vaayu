# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 546
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (546/546)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 12 | 2.2% |
| aqi_band | 12 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 534 | 52.0 | 149.871 | 134.5 | 283.0 |
| Pollutant: co | 528 | 3.0 | 40.155 | 35.0 | 132.0 |
| Pollutant: nh3 | 450 | 1.0 | 9.136 | 9.0 | 19.0 |
| Pollutant: no2 | 528 | 3.0 | 36.044 | 34.0 | 106.0 |
| Pollutant: o3 | 534 | 2.0 | 34.908 | 30.0 | 103.0 |
| Pollutant: pm10 | 528 | 42.0 | 116.752 | 118.0 | 218.0 |
| Pollutant: pm25 | 516 | 50.0 | 142.419 | 121.0 | 283.0 |
| Pollutant: so2 | 456 | 1.0 | 13.285 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 546 | 300.0 | 436.667 | 392.5 | 650.0 |
| Weather: cloud_cover | 546 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 546 | 4.3 | 5.467 | 5.75 | 6.2 |
| Weather: precipitation | 546 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 546 | 60.0 | 67.667 | 69.5 | 71.0 |
| Weather: shortwave_radiation | 546 | 0.0 | 8.833 | 0.0 | 53.0 |
| Weather: surface_pressure | 546 | 998.2 | 999.5 | 999.8 | 1000.2 |
| Weather: temperature_2m | 546 | 9.4 | 11.217 | 11.0 | 13.6 |
| Weather: wind_direction_10m | 546 | 313.0 | 321.5 | 321.5 | 328.0 |
| Weather: wind_speed_10m | 546 | 2.5 | 2.607 | 2.585 | 2.73 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

