# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 910
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (910/910)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 20 | 2.2% |
| aqi_band | 20 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 890 | 52.0 | 152.925 | 137.5 | 295.0 |
| Pollutant: co | 880 | 3.0 | 43.0 | 38.0 | 135.0 |
| Pollutant: nh3 | 750 | 1.0 | 9.099 | 9.0 | 19.0 |
| Pollutant: no2 | 880 | 3.0 | 36.135 | 34.0 | 106.0 |
| Pollutant: o3 | 890 | 2.0 | 30.691 | 26.0 | 103.0 |
| Pollutant: pm10 | 880 | 42.0 | 118.251 | 119.0 | 218.0 |
| Pollutant: pm25 | 856 | 50.0 | 146.021 | 124.5 | 295.0 |
| Pollutant: so2 | 761 | 1.0 | 13.332 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 910 | 240.0 | 364.0 | 317.5 | 650.0 |
| Weather: cloud_cover | 910 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 910 | 4.3 | 5.2 | 4.95 | 6.2 |
| Weather: precipitation | 910 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 910 | 60.0 | 72.2 | 70.5 | 83.0 |
| Weather: shortwave_radiation | 910 | 0.0 | 5.3 | 0.0 | 53.0 |
| Weather: surface_pressure | 910 | 997.9 | 999.22 | 999.3 | 1000.2 |
| Weather: temperature_2m | 910 | 7.6 | 10.03 | 9.7 | 13.6 |
| Weather: wind_direction_10m | 910 | 301.0 | 314.6 | 316.0 | 328.0 |
| Weather: wind_speed_10m | 910 | 2.5 | 2.632 | 2.605 | 2.77 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

