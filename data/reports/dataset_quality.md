# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 455
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (455/455)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 10 | 2.2% |
| aqi_band | 10 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 445 | 52.0 | 149.38 | 134.0 | 282.0 |
| Pollutant: co | 440 | 3.0 | 39.445 | 35.0 | 131.0 |
| Pollutant: nh3 | 375 | 1.0 | 9.144 | 9.0 | 19.0 |
| Pollutant: no2 | 440 | 3.0 | 36.032 | 34.0 | 106.0 |
| Pollutant: o3 | 445 | 2.0 | 35.658 | 30.0 | 103.0 |
| Pollutant: pm10 | 440 | 42.0 | 116.443 | 117.5 | 218.0 |
| Pollutant: pm25 | 430 | 50.0 | 141.844 | 120.0 | 282.0 |
| Pollutant: so2 | 380 | 1.0 | 13.282 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 455 | 335.0 | 464.0 | 430.0 | 650.0 |
| Weather: cloud_cover | 455 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 455 | 4.8 | 5.7 | 6.0 | 6.2 |
| Weather: precipitation | 455 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 455 | 60.0 | 67.2 | 69.0 | 71.0 |
| Weather: shortwave_radiation | 455 | 0.0 | 10.6 | 0.0 | 53.0 |
| Weather: surface_pressure | 455 | 998.2 | 999.38 | 999.7 | 1000.2 |
| Weather: temperature_2m | 455 | 10.0 | 11.58 | 11.4 | 13.6 |
| Weather: wind_direction_10m | 455 | 319.0 | 323.2 | 323.0 | 328.0 |
| Weather: wind_speed_10m | 455 | 2.5 | 2.604 | 2.55 | 2.73 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

