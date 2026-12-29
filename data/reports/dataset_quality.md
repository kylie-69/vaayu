# VAAYU dataset quality and EDA report

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Rows:** 819
**Unique stations:** 91

## Data quality
- Duplicate observation keys: 0
- Invalid observation timestamps: 0
- Invalid weather timestamps: 0
- Weather match coverage: 100.0% (819/819)

### Missing values
| Field | Missing | Percentage |
|---|---:|---:|
| aqi | 18 | 2.2% |
| aqi_band | 18 | 2.2% |

## Numeric summaries

| Variable | Count | Min | Mean | Median | Max |
|---|---:|---:|---:|---:|---:|
| AQI | 801 | 52.0 | 152.04 | 137.0 | 291.0 |
| Pollutant: co | 792 | 3.0 | 42.413 | 37.0 | 135.0 |
| Pollutant: nh3 | 675 | 1.0 | 9.108 | 9.0 | 19.0 |
| Pollutant: no2 | 792 | 3.0 | 36.111 | 34.0 | 106.0 |
| Pollutant: o3 | 801 | 2.0 | 31.798 | 27.0 | 103.0 |
| Pollutant: pm10 | 792 | 42.0 | 117.856 | 119.0 | 218.0 |
| Pollutant: pm25 | 771 | 50.0 | 144.997 | 123.0 | 291.0 |
| Pollutant: so2 | 684 | 1.0 | 13.326 | 9.0 | 74.0 |
| Weather: boundary_layer_height | 819 | 250.0 | 377.778 | 335.0 | 650.0 |
| Weather: cloud_cover | 819 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: dew_point_2m | 819 | 4.3 | 5.233 | 5.0 | 6.2 |
| Weather: precipitation | 819 | 0.0 | 0.0 | 0.0 | 0.0 |
| Weather: relative_humidity_2m | 819 | 60.0 | 71.0 | 70.0 | 81.0 |
| Weather: shortwave_radiation | 819 | 0.0 | 5.889 | 0.0 | 53.0 |
| Weather: surface_pressure | 819 | 998.2 | 999.367 | 999.6 | 1000.2 |
| Weather: temperature_2m | 819 | 8.0 | 10.3 | 10.0 | 13.6 |
| Weather: wind_direction_10m | 819 | 301.0 | 315.778 | 319.0 | 328.0 |
| Weather: wind_speed_10m | 819 | 2.5 | 2.617 | 2.59 | 2.74 |

## Interpretation notes
- Descriptive summaries are not causal evidence or a trained forecast.
- Weather fields are model-grid values, not station-local weather observations.
- Pollutant units and AQI conventions depend on the upstream provider; verify metadata before comparing sources.
- Missing fields are reported, not imputed.

