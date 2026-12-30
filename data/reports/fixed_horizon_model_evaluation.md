# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 2146 (train: 1696, test: 450)

**Deployment recommendation:** `random_forest_candidate`
**Baseline comparison:** MAE improvement = 0.544; RMSE improvement = 0.634.
**Promotion check:** PASS — Promote only when both MAE and RMSE improve on the same chronological test set.

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 450 | 3.916 | 5.12 |
| persistence | 450 | 4.46 | 5.754 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 76.8973 | 1.842 |
| forecast_shortwave_radiation | 0.0349 | 0.0133 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |
| forecast_cloud_cover | -0.0 | 0.0 |
| origin_observation_age_minutes | -0.0006 | 0.0136 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 5 | 5.796 | 6.482 |
| Anand Vihar, Delhi - DPCC | 5 | 1.327 | 1.391 |
| Ashok Vihar, Delhi - DPCC | 5 | 5.019 | 5.575 |
| Aya Nagar, Delhi - IITM | 5 | 6.924 | 7.088 |
| Badarpur, Delhi-DPCC | 5 | 2.058 | 2.372 |
| Bawana, Delhi - DPCC | 5 | 2.226 | 3.255 |
| Burari Crossing, Delhi - IITM | 5 | 3.757 | 4.881 |
| Burari, Delhi-DPCC | 5 | 1.181 | 1.377 |
| CRRI Mathura Road, Delhi - IITM | 5 | 4.022 | 5.102 |
| Cantonment Area, Delhi - DPCC | 5 | 3.119 | 3.233 |
| Chandni Chowk, Delhi - IITM | 5 | 5.652 | 6.643 |
| Chhawla, Delhi-DPCC | 5 | 5.544 | 11.318 |
| Commonwealth Sports Complex, Delhi - DPCC | 5 | 5.194 | 5.506 |
| DTU, Delhi - CPCB | 5 | 2.037 | 2.045 |
| Dasna Dehat, Ghaziabad-UPPCB | 5 | 0.755 | 0.783 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 5 | 6.924 | 7.016 |
| Duhai, Ghaziabad-UPPCB | 5 | 1.949 | 1.992 |
| Dwarka-Sector 8, Delhi - DPCC | 5 | 4.93 | 5.118 |
| Gaur Yamuna City, Greater Noida-UPPCB | 5 | 2.224 | 2.41 |
| Gautam Buddha University, Greater Noida-UPPCB | 5 | 1.07 | 1.252 |
| Ghodi Bachheda, Greater Noida-UPPCB | 5 | 3.948 | 5.807 |
| Ghoga, Delhi-DPCC | 5 | 8.562 | 9.66 |
| Ghummanhera, Delhi-DPCC | 5 | 2.223 | 2.816 |
| Govindpuram, Ghaziabad - UPPCB | 5 | 1.26 | 1.297 |
| IGI Airport (T3), Delhi - IITM | 5 | 0.919 | 1.295 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 5 | 2.59 | 2.803 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 5 | 1.23 | 1.453 |
| IIT Delhi, Delhi - IITM | 5 | 2.302 | 2.433 |
| IMD Lodhi Road, Delhi - IITM | 5 | 3.723 | 3.934 |
| ITO, Delhi - CPCB | 5 | 5.608 | 5.719 |
| Indirapuram, Ghaziabad - UPPCB | 5 | 6.382 | 7.215 |
| JNU, Delhi - DPCC | 5 | 2.658 | 3.091 |
| Jahangirpuri, Delhi - DPCC | 5 | 6.834 | 7.681 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 5 | 6.187 | 6.589 |
| Jharoda Kalan, Delhi-DPCC | 5 | 2.616 | 3.683 |
| Karala, Delhi-DPCC | 5 | 2.076 | 2.11 |
| Knowledge Park - V, Greater Noida - UPPCB | 5 | 3.556 | 3.566 |
| Knowledge Park-III, Greater Noida - UPPCB | 5 | 2.918 | 3.338 |
| Lodhi Road, Delhi - IITM | 5 | 0.772 | 0.876 |
| Loni, Ghaziabad - UPPCB | 5 | 6.94 | 7.408 |
| Maidan Garhi, Delhi-DPCC | 5 | 2.018 | 2.409 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 5 | 2.828 | 4.386 |
| Mandir Marg, Delhi - DPCC | 5 | 5.88 | 6.017 |
| Mundka, Delhi - DPCC | 5 | 5.146 | 5.278 |
| NIH Narela, Delhi - DPCC | 5 | 1.056 | 1.41 |
| NISE Gwal Pahari, Gurugram - IITM | 5 | 8.031 | 8.86 |
| NSIT Dwarka, Delhi - CPCB | 5 | 7.316 | 7.592 |
| NSUT Jaffarpur, Delhi - DPCC | 5 | 2.422 | 2.709 |
| Najafgarh, Delhi - DPCC | 5 | 6.414 | 6.53 |
| Nangloi, Delhi-DPCC | 5 | 0.45 | 0.632 |
| Narela, Delhi - DPCC | 5 | 3.128 | 3.489 |
| Nehru Nagar, Delhi - DPCC | 5 | 6.241 | 6.992 |
| New Industrial Town, Faridabad - HSPCB | 5 | 2.584 | 2.652 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 5 | 3.29 | 3.415 |
| North Campus, DU, Delhi - IITM | 5 | 3.285 | 4.705 |
| Okhla Phase-2, Delhi - DPCC | 5 | 11.273 | 11.407 |
| Patparganj, Delhi - DPCC | 5 | 6.085 | 6.115 |
| Punjabi Bagh, Delhi - DPCC | 5 | 1.488 | 1.983 |
| Pusa, Delhi - DPCC | 5 | 3.645 | 3.957 |
| Pusa, Delhi - IITM | 5 | 6.047 | 7.877 |
| R K Puram, Delhi - DPCC | 5 | 8.2 | 8.327 |
| Rohini, Delhi - DPCC | 5 | 5.265 | 5.903 |
| Sanjay Nagar, Ghaziabad - UPPCB | 5 | 1.39 | 1.531 |
| Sector 11, Faridabad - HSPCB | 5 | 2.29 | 2.381 |
| Sector 30, Faridabad - HSPCB | 5 | 1.466 | 1.705 |
| Sector-1, Noida - UPPCB | 5 | 2.343 | 2.456 |
| Sector-110, Noida-UPPCB | 5 | 0.551 | 0.587 |
| Sector-116, Noida - UPPCB | 5 | 1.143 | 1.286 |
| Sector-125, Noida - UPPCB | 5 | 1.883 | 1.985 |
| Sector-143, Noida-UPPCB | 5 | 5.83 | 6.012 |
| Sector-150, Noida-UPPCB | 5 | 5.32 | 5.362 |
| Sector-39, Noida-UPPCB | 5 | 1.751 | 2.282 |
| Sector-51, Gurugram - HSPCB | 5 | 4.451 | 4.689 |
| Sector-62, Noida - IITM | 5 | 4.616 | 4.682 |
| Shadipur, Delhi - CPCB | 5 | 0.897 | 0.965 |
| Shiv Nadar University, Greater Noida-UPPCB | 5 | 1.076 | 1.513 |
| Sirifort, Delhi - CPCB | 5 | 5.963 | 6.476 |
| Sonia Vihar, Delhi - DPCC | 5 | 7.691 | 8.378 |
| Sri Aurobindo Marg, Delhi - DPCC | 5 | 5.015 | 5.047 |
| Talkatora Garden, Delhi - DPCC | 5 | 2.769 | 3.167 |
| Teri Gram, Gurugram - HSPCB | 5 | 8.821 | 9.843 |
| Tikri Kalan, Delhi-DPCC | 5 | 9.703 | 10.874 |
| Uttam Nagar, Delhi-DPCC | 5 | 1.154 | 1.207 |
| Vasundhara Enclave, Delhi - DPCC | 5 | 2.01 | 2.159 |
| Vasundhara, Ghaziabad - UPPCB | 5 | 2.949 | 3.027 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 5 | 5.15 | 5.484 |
| Vikas Sadan, Gurugram - HSPCB | 5 | 6.087 | 6.45 |
| Vivek Vihar, Delhi - DPCC | 5 | 6.21 | 6.331 |
| Wave City, Ghaziabad - UPPCB | 5 | 4.078 | 5.13 |
| Wazirpur, Delhi - DPCC | 5 | 2.694 | 2.894 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1784 (train: 1244, test: 360)

**Deployment recommendation:** `random_forest_candidate`
**Baseline comparison:** MAE improvement = 1.093; RMSE improvement = 0.627.
**Promotion check:** PASS — Promote only when both MAE and RMSE improve on the same chronological test set.

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 360 | 6.679 | 9.398 |
| persistence | 360 | 7.772 | 10.025 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 76.3905 | 1.4561 |
| forecast_wind_direction_10m | 0.0372 | 0.0246 |
| forecast_wind_speed_10m | 0.0108 | 0.0169 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | 0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 7.372 | 7.807 |
| Anand Vihar, Delhi - DPCC | 4 | 2.784 | 3.126 |
| Ashok Vihar, Delhi - DPCC | 4 | 3.626 | 4.987 |
| Aya Nagar, Delhi - IITM | 4 | 6.684 | 6.889 |
| Badarpur, Delhi-DPCC | 4 | 2.654 | 3.777 |
| Bawana, Delhi - DPCC | 4 | 2.983 | 3.625 |
| Burari Crossing, Delhi - IITM | 4 | 4.197 | 5.967 |
| Burari, Delhi-DPCC | 4 | 1.327 | 1.402 |
| CRRI Mathura Road, Delhi - IITM | 4 | 4.301 | 4.958 |
| Cantonment Area, Delhi - DPCC | 4 | 4.687 | 6.138 |
| Chandni Chowk, Delhi - IITM | 4 | 3.282 | 4.024 |
| Chhawla, Delhi-DPCC | 4 | 14.407 | 20.366 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 1.855 | 1.965 |
| DTU, Delhi - CPCB | 4 | 4.549 | 4.958 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 2.97 | 3.0 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 4 | 6.201 | 6.508 |
| Duhai, Ghaziabad-UPPCB | 4 | 1.496 | 2.366 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 5.292 | 5.586 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 3.991 | 4.148 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 2.424 | 2.496 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 4.93 | 5.541 |
| Ghoga, Delhi-DPCC | 4 | 13.078 | 14.203 |
| Ghummanhera, Delhi-DPCC | 4 | 6.262 | 9.104 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 2.177 | 2.513 |
| IGI Airport (T3), Delhi - IITM | 4 | 1.992 | 2.246 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 2.184 | 2.731 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 2.378 | 2.741 |
| IIT Delhi, Delhi - IITM | 4 | 5.178 | 5.335 |
| IMD Lodhi Road, Delhi - IITM | 4 | 7.866 | 7.942 |
| ITO, Delhi - CPCB | 4 | 8.356 | 8.466 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 14.912 | 15.353 |
| JNU, Delhi - DPCC | 4 | 3.256 | 4.109 |
| Jahangirpuri, Delhi - DPCC | 4 | 12.654 | 13.103 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 7.433 | 7.505 |
| Jharoda Kalan, Delhi-DPCC | 4 | 5.251 | 7.274 |
| Karala, Delhi-DPCC | 4 | 3.526 | 3.562 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 3.681 | 3.845 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 3.785 | 4.15 |
| Lodhi Road, Delhi - IITM | 4 | 1.532 | 1.639 |
| Loni, Ghaziabad - UPPCB | 4 | 20.724 | 23.903 |
| Maidan Garhi, Delhi-DPCC | 4 | 3.711 | 4.059 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 2.295 | 4.418 |
| Mandir Marg, Delhi - DPCC | 4 | 7.749 | 8.058 |
| Mundka, Delhi - DPCC | 4 | 7.637 | 8.27 |
| NIH Narela, Delhi - DPCC | 4 | 1.87 | 2.607 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 27.407 | 28.595 |
| NSIT Dwarka, Delhi - CPCB | 4 | 31.992 | 35.782 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 5.919 | 7.825 |
| Najafgarh, Delhi - DPCC | 4 | 6.284 | 7.223 |
| Nangloi, Delhi-DPCC | 4 | 3.606 | 3.642 |
| Narela, Delhi - DPCC | 4 | 6.099 | 7.045 |
| Nehru Nagar, Delhi - DPCC | 4 | 6.916 | 7.805 |
| New Industrial Town, Faridabad - HSPCB | 4 | 5.535 | 5.569 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 2.984 | 3.582 |
| North Campus, DU, Delhi - IITM | 4 | 8.912 | 11.254 |
| Okhla Phase-2, Delhi - DPCC | 4 | 14.814 | 16.204 |
| Patparganj, Delhi - DPCC | 4 | 7.242 | 7.471 |
| Punjabi Bagh, Delhi - DPCC | 4 | 6.409 | 6.511 |
| Pusa, Delhi - DPCC | 4 | 5.993 | 6.219 |
| Pusa, Delhi - IITM | 4 | 15.695 | 19.714 |
| R K Puram, Delhi - DPCC | 4 | 11.524 | 12.405 |
| Rohini, Delhi - DPCC | 4 | 8.924 | 10.46 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 1.82 | 1.978 |
| Sector 11, Faridabad - HSPCB | 4 | 6.737 | 6.8 |
| Sector 30, Faridabad - HSPCB | 4 | 4.226 | 4.601 |
| Sector-1, Noida - UPPCB | 4 | 3.081 | 3.42 |
| Sector-110, Noida-UPPCB | 4 | 7.969 | 8.023 |
| Sector-116, Noida - UPPCB | 4 | 2.645 | 2.832 |
| Sector-125, Noida - UPPCB | 4 | 3.575 | 3.632 |
| Sector-143, Noida-UPPCB | 4 | 9.858 | 9.926 |
| Sector-150, Noida-UPPCB | 4 | 11.459 | 11.46 |
| Sector-39, Noida-UPPCB | 4 | 2.896 | 3.252 |
| Sector-51, Gurugram - HSPCB | 4 | 2.664 | 3.353 |
| Sector-62, Noida - IITM | 4 | 3.974 | 4.452 |
| Shadipur, Delhi - CPCB | 4 | 5.911 | 5.955 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 1.79 | 2.037 |
| Sirifort, Delhi - CPCB | 4 | 9.623 | 10.646 |
| Sonia Vihar, Delhi - DPCC | 4 | 10.837 | 11.258 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 5.167 | 6.183 |
| Talkatora Garden, Delhi - DPCC | 4 | 6.858 | 7.025 |
| Teri Gram, Gurugram - HSPCB | 4 | 9.937 | 11.62 |
| Tikri Kalan, Delhi-DPCC | 4 | 5.073 | 5.881 |
| Uttam Nagar, Delhi-DPCC | 4 | 5.346 | 5.603 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 10.219 | 10.747 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 5.763 | 5.833 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 4 | 8.516 | 9.416 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 13.053 | 14.182 |
| Vivek Vihar, Delhi - DPCC | 4 | 8.784 | 9.403 |
| Wave City, Ghaziabad - UPPCB | 4 | 9.599 | 10.893 |
| Wazirpur, Delhi - DPCC | 4 | 5.962 | 7.897 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

