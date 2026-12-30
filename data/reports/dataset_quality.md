# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1992
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1992/1992)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.1% |
| aqi_band | 22 | 1.1% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1970 | 52.0 | 165.393 | 151.0 | 323.0 |
| Pollutant: co | 1925 | 3.0 | 42.992 | 39.0 | 141.0 |
| Pollutant: nh3 | 1656 | 1.0 | 8.966 | 9.0 | 24.0 |
| Pollutant: no2 | 1942 | 3.0 | 36.692 | 35.0 | 106.0 |
| Pollutant: o3 | 1947 | 0.0 | 24.778 | 20.0 | 105.0 |
| Pollutant: pm10 | 1959 | 42.0 | 123.749 | 123.0 | 244.0 |
| Pollutant: pm25 | 1899 | 50.0 | 159.752 | 145.0 | 323.0 |
| Pollutant: so2 | 1687 | 1.0 | 13.421 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1992 | 210.0 | 361.024 | 300.0 | 650.0 |
| Weather: cloud_cover | 1992 | 0.0 | 15.858 | 0.0 | 99.0 |
| Weather: dew_point_2m | 1992 | 4.3 | 5.584 | 5.0 | 7.9 |
| Weather: precipitation | 1992 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1992 | 56.0 | 73.054 | 72.0 | 88.0 |
| Weather: shortwave_radiation | 1992 | 0.0 | 107.602 | 0.0 | 576.0 |
| Weather: surface_pressure | 1992 | 994.6 | 997.96 | 998.2 | 1000.2 |
| Weather: temperature_2m | 1992 | 6.2 | 10.359 | 9.4 | 15.8 |
| Weather: wind_direction_10m | 1992 | 288.0 | 303.6 | 301.0 | 328.0 |
| Weather: wind_speed_10m | 1992 | 2.27 | 2.674 | 2.69 | 3.11 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

