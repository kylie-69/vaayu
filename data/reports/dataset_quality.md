# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 728
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (728/728)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 16 | 2.2% |
| aqi_band | 16 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 712 | 52.0 | 151.215 | 135.0 | 287.0 |
| Pollutant: co | 704 | 3.0 | 41.703 | 37.0 | 135.0 |
| Pollutant: nh3 | 600 | 1.0 | 9.12 | 9.0 | 19.0 |
| Pollutant: no2 | 704 | 3.0 | 36.084 | 34.0 | 106.0 |
| Pollutant: o3 | 712 | 2.0 | 32.917 | 28.0 | 103.0 |
| Pollutant: pm10 | 704 | 42.0 | 117.467 | 118.5 | 218.0 |
| Pollutant: pm25 | 686 | 50.0 | 144.039 | 123.0 | 287.0 |
| Pollutant: so2 | 608 | 1.0 | 13.319 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 728 | 260.0 | 393.75 | 345.0 | 650.0 |
| Weather: cloud_cover | 728 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 728 | 4.3 | 5.263 | 5.2 | 6.2 |
| Weather: precipitation | 728 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 728 | 60.0 | 69.75 | 70.0 | 78.0 |
| Weather: shortwave_radiation | 728 | 0.0 | 6.625 | 0.0 | 53.0 |
| Weather: surface_pressure | 728 | 998.2 | 999.45 | 999.65 | 1000.2 |
| Weather: temperature_2m | 728 | 8.6 | 10.588 | 10.3 | 13.6 |
| Weather: wind_direction_10m | 728 | 302.0 | 317.625 | 319.5 | 328.0 |
| Weather: wind_speed_10m | 728 | 2.5 | 2.601 | 2.585 | 2.73 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

