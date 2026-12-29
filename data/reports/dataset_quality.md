# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 637
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (637/637)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 14 | 2.2% |
| aqi_band | 14 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 623 | 52.0 | 150.502 | 135.0 | 284.0 |
| Pollutant: co | 616 | 3.0 | 40.911 | 36.0 | 134.0 |
| Pollutant: nh3 | 525 | 1.0 | 9.128 | 9.0 | 19.0 |
| Pollutant: no2 | 616 | 3.0 | 36.062 | 34.0 | 106.0 |
| Pollutant: o3 | 623 | 2.0 | 33.971 | 29.0 | 103.0 |
| Pollutant: pm10 | 616 | 42.0 | 117.109 | 118.0 | 218.0 |
| Pollutant: pm25 | 601 | 50.0 | 143.185 | 122.0 | 284.0 |
| Pollutant: so2 | 532 | 1.0 | 13.303 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 637 | 270.0 | 412.857 | 355.0 | 650.0 |
| Weather: cloud_cover | 637 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 637 | 4.3 | 5.314 | 5.5 | 6.2 |
| Weather: precipitation | 637 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 637 | 60.0 | 68.571 | 70.0 | 74.0 |
| Weather: shortwave_radiation | 637 | 0.0 | 7.571 | 0.0 | 53.0 |
| Weather: surface_pressure | 637 | 998.2 | 999.514 | 999.7 | 1000.2 |
| Weather: temperature_2m | 637 | 8.8 | 10.871 | 10.6 | 13.6 |
| Weather: wind_direction_10m | 637 | 310.0 | 319.857 | 320.0 | 328.0 |
| Weather: wind_speed_10m | 637 | 2.5 | 2.604 | 2.59 | 2.73 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

