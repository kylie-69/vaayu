# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 182
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (182/182)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 4 | 2.2% |
| aqi_band | 4 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 178 | 52.0 | 148.719 | 134.0 | 282.0 |
| Pollutant: co | 176 | 3.0 | 38.517 | 34.0 | 130.0 |
| Pollutant: nh3 | 150 | 1.0 | 9.173 | 9.0 | 19.0 |
| Pollutant: no2 | 176 | 4.0 | 36.04 | 33.0 | 106.0 |
| Pollutant: o3 | 178 | 2.0 | 35.32 | 30.0 | 103.0 |
| Pollutant: pm10 | 176 | 42.0 | 116.011 | 117.0 | 218.0 |
| Pollutant: pm25 | 172 | 50.0 | 141.041 | 120.5 | 282.0 |
| Pollutant: so2 | 152 | 1.0 | 13.289 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 182 | 550.0 | 600.0 | 600.0 | 650.0 |
| Weather: cloud_cover | 182 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 182 | 6.0 | 6.1 | 6.1 | 6.2 |
| Weather: precipitation | 182 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 182 | 60.0 | 63.0 | 63.0 | 66.0 |
| Weather: shortwave_radiation | 182 | 0.0 | 26.5 | 26.5 | 53.0 |
| Weather: surface_pressure | 182 | 998.2 | 998.55 | 998.55 | 998.9 |
| Weather: temperature_2m | 182 | 12.3 | 12.95 | 12.95 | 13.6 |
| Weather: wind_direction_10m | 182 | 326.0 | 327.0 | 327.0 | 328.0 |
| Weather: wind_speed_10m | 182 | 2.52 | 2.62 | 2.62 | 2.72 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

