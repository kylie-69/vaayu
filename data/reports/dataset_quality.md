# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 1902
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (1902/1902)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 22 | 1.16% |
| aqi_band | 22 | 1.16% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 1880 | 52.0 | 164.455 | 150.0 | 320.0 |
| Pollutant: co | 1838 | 3.0 | 42.97 | 39.0 | 141.0 |
| Pollutant: nh3 | 1580 | 1.0 | 8.974 | 9.0 | 24.0 |
| Pollutant: no2 | 1853 | 3.0 | 36.62 | 35.0 | 106.0 |
| Pollutant: o3 | 1859 | 0.0 | 24.373 | 20.0 | 103.0 |
| Pollutant: pm10 | 1869 | 42.0 | 123.372 | 123.0 | 244.0 |
| Pollutant: pm25 | 1812 | 50.0 | 158.738 | 144.0 | 320.0 |
| Pollutant: so2 | 1611 | 1.0 | 13.407 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 1902 | 210.0 | 357.05 | 300.0 | 650.0 |
| Weather: cloud_cover | 1902 | 0.0 | 11.924 | 0.0 | 98.0 |
| Weather: dew_point_2m | 1902 | 4.3 | 5.474 | 5.0 | 7.3 |
| Weather: precipitation | 1902 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 1902 | 56.0 | 73.435 | 73.0 | 88.0 |
| Weather: shortwave_radiation | 1902 | 0.0 | 110.99 | 0.0 | 576.0 |
| Weather: surface_pressure | 1902 | 995.0 | 998.119 | 998.2 | 1000.2 |
| Weather: temperature_2m | 1902 | 6.2 | 10.172 | 9.4 | 15.8 |
| Weather: wind_direction_10m | 1902 | 288.0 | 304.149 | 301.0 | 328.0 |
| Weather: wind_speed_10m | 1902 | 2.37 | 2.693 | 2.72 | 3.11 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

