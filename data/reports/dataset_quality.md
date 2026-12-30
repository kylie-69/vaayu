# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 2083
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (2083/2083)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 23 | 1.1% |
| aqi_band | 23 | 1.1% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 2060 | 52.0 | 166.332 | 152.0 | 325.0 |
| Pollutant: co | 2013 | 3.0 | 42.992 | 39.0 | 141.0 |
| Pollutant: nh3 | 1732 | 1.0 | 8.958 | 9.0 | 24.0 |
| Pollutant: no2 | 2031 | 3.0 | 36.765 | 35.0 | 106.0 |
| Pollutant: o3 | 2036 | 0.0 | 25.251 | 20.0 | 109.0 |
| Pollutant: pm10 | 2049 | 42.0 | 124.116 | 124.0 | 255.0 |
| Pollutant: pm25 | 1986 | 50.0 | 160.761 | 146.0 | 325.0 |
| Pollutant: so2 | 1763 | 1.0 | 13.428 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 2083 | 210.0 | 360.761 | 305.0 | 650.0 |
| Weather: cloud_cover | 2083 | 0.0 | 19.491 | 0.0 | 99.0 |
| Weather: dew_point_2m | 2083 | 4.3 | 5.676 | 5.2 | 7.9 |
| Weather: precipitation | 2083 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 2083 | 56.0 | 72.877 | 71.0 | 88.0 |
| Weather: shortwave_radiation | 2083 | 0.0 | 102.901 | 0.0 | 576.0 |
| Weather: surface_pressure | 2083 | 994.6 | 997.835 | 998.0 | 1000.2 |
| Weather: temperature_2m | 2083 | 6.2 | 10.487 | 10.0 | 15.8 |
| Weather: wind_direction_10m | 2083 | 283.0 | 302.7 | 300.0 | 328.0 |
| Weather: wind_speed_10m | 2083 | 2.27 | 2.672 | 2.69 | 3.11 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

