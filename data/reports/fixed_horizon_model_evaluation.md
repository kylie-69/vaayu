# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1068 (train: 801, test: 267)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 267 | 4.228 | 8.321 |
| persistence | 267 | 5.757 | 9.52 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 71.437 | 2.2994 |
| forecast_wind_speed_10m | 0.0148 | 0.0058 |
| forecast_dew_point_2m | 0.0051 | 0.012 |
| origin_observation_age_minutes | 0.0031 | 0.0266 |
| forecast_lead_minutes | 0.0025 | 0.0067 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_surface_pressure | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 5.982 | 7.623 |
| Anand Vihar, Delhi - DPCC | 3 | 2.922 | 3.71 |
| Ashok Vihar, Delhi - DPCC | 3 | 6.354 | 7.188 |
| Aya Nagar, Delhi - IITM | 3 | 2.213 | 2.701 |
| Badarpur, Delhi-DPCC | 3 | 3.307 | 3.313 |
| Bawana, Delhi - DPCC | 3 | 4.236 | 4.42 |
| Burari Crossing, Delhi - IITM | 3 | 6.588 | 6.595 |
| Burari, Delhi-DPCC | 3 | 1.352 | 1.578 |
| CRRI Mathura Road, Delhi - IITM | 3 | 3.904 | 5.299 |
| Cantonment Area, Delhi - DPCC | 3 | 6.262 | 6.819 |
| Chandni Chowk, Delhi - IITM | 3 | 1.386 | 1.631 |
| Chhawla, Delhi-DPCC | 3 | 3.641 | 3.969 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 6.307 | 6.309 |
| DTU, Delhi - CPCB | 3 | 2.765 | 3.538 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 1.357 | 1.864 |
| Duhai, Ghaziabad-UPPCB | 3 | 0.286 | 0.329 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 3.931 | 4.267 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 0.845 | 1.139 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 0.66 | 0.747 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 0.514 | 0.613 |
| Ghoga, Delhi-DPCC | 3 | 4.603 | 6.762 |
| Ghummanhera, Delhi-DPCC | 3 | 2.554 | 2.909 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 3.015 | 3.226 |
| IGI Airport (T3), Delhi - IITM | 3 | 2.035 | 2.267 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 2.758 | 3.003 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1.315 | 1.487 |
| IIT Delhi, Delhi - IITM | 3 | 5.127 | 5.343 |
| IMD Lodhi Road, Delhi - IITM | 3 | 0.916 | 0.925 |
| ITO, Delhi - CPCB | 3 | 36.32 | 62.753 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 2.613 | 2.775 |
| JNU, Delhi - DPCC | 3 | 9.395 | 9.465 |
| Jahangirpuri, Delhi - DPCC | 3 | 10.818 | 11.605 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 3.239 | 3.258 |
| Jharoda Kalan, Delhi-DPCC | 3 | 4.703 | 5.093 |
| Karala, Delhi-DPCC | 3 | 2.379 | 2.393 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 6.963 | 8.572 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 1.824 | 1.876 |
| Lodhi Road, Delhi - IITM | 3 | 1.755 | 1.903 |
| Loni, Ghaziabad - UPPCB | 3 | 2.494 | 2.525 |
| Maidan Garhi, Delhi-DPCC | 3 | 1.301 | 1.838 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 8.616 | 8.952 |
| Mandir Marg, Delhi - DPCC | 3 | 3.928 | 4.233 |
| Mundka, Delhi - DPCC | 3 | 5.478 | 6.755 |
| NIH Narela, Delhi - DPCC | 3 | 4.735 | 5.481 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 2.211 | 2.266 |
| NSIT Dwarka, Delhi - CPCB | 3 | 3.756 | 4.158 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 2.639 | 3.016 |
| Najafgarh, Delhi - DPCC | 3 | 3.036 | 3.653 |
| Nangloi, Delhi-DPCC | 3 | 1.046 | 1.232 |
| Narela, Delhi - DPCC | 3 | 3.329 | 3.385 |
| Nehru Nagar, Delhi - DPCC | 3 | 4.474 | 5.201 |
| New Industrial Town, Faridabad - HSPCB | 3 | 2.063 | 2.237 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 10.151 | 11.262 |
| North Campus, DU, Delhi - IITM | 3 | 6.1 | 8.159 |
| Okhla Phase-2, Delhi - DPCC | 3 | 6.367 | 6.609 |
| Patparganj, Delhi - DPCC | 3 | 4.694 | 5.3 |
| Punjabi Bagh, Delhi - DPCC | 3 | 8.01 | 8.133 |
| Pusa, Delhi - DPCC | 3 | 4.099 | 4.572 |
| Pusa, Delhi - IITM | 3 | 3.624 | 3.96 |
| R K Puram, Delhi - DPCC | 3 | 4.858 | 5.575 |
| Rauni, Greater Noida-UPPCB | 3 | 1.005 | 1.086 |
| Rohini, Delhi - DPCC | 3 | 5.148 | 5.864 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 2.398 | 2.617 |
| Sector 11, Faridabad - HSPCB | 3 | 3.175 | 3.479 |
| Sector 30, Faridabad - HSPCB | 3 | 1.109 | 1.331 |
| Sector-1, Noida - UPPCB | 3 | 2.974 | 3.017 |
| Sector-110, Noida-UPPCB | 3 | 0.345 | 0.411 |
| Sector-116, Noida - UPPCB | 3 | 2.625 | 2.849 |
| Sector-125, Noida - UPPCB | 3 | 2.025 | 2.072 |
| Sector-143, Noida-UPPCB | 3 | 5.409 | 5.413 |
| Sector-150, Noida-UPPCB | 3 | 6.176 | 6.233 |
| Sector-39, Noida-UPPCB | 3 | 2.095 | 2.115 |
| Sector-51, Gurugram - HSPCB | 3 | 8.687 | 8.909 |
| Sector-62, Noida - IITM | 3 | 8.26 | 9.308 |
| Shadipur, Delhi - CPCB | 3 | 0.99 | 1.016 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 2.676 | 3.04 |
| Sirifort, Delhi - CPCB | 3 | 3.293 | 4.274 |
| Sonia Vihar, Delhi - DPCC | 3 | 2.655 | 2.764 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 4.779 | 5.427 |
| Talkatora Garden, Delhi - DPCC | 3 | 5.827 | 6.319 |
| Teri Gram, Gurugram - HSPCB | 3 | 1.859 | 2.079 |
| Tikri Kalan, Delhi-DPCC | 3 | 5.179 | 5.449 |
| Uttam Nagar, Delhi-DPCC | 3 | 0.725 | 0.875 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 9.501 | 9.782 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 2.277 | 3.193 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 7.605 | 7.746 |
| Vivek Vihar, Delhi - DPCC | 3 | 2.913 | 3.528 |
| Wave City, Ghaziabad - UPPCB | 3 | 2.972 | 3.205 |
| Wazirpur, Delhi - DPCC | 3 | 7.446 | 8.0 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 890 (train: 534, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 7.871 | 12.277 |
| persistence | 178 | 9.669 | 13.824 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 68.0824 | 1.9327 |
| forecast_lead_minutes | 0.0211 | 0.0077 |
| forecast_wind_speed_10m | 0.0151 | 0.005 |
| origin_observation_age_minutes | 0.0071 | 0.0052 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | 0.0 | 0.0 |
| forecast_wind_direction_10m | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 12.372 | 15.193 |
| Anand Vihar, Delhi - DPCC | 2 | 7.204 | 7.408 |
| Ashok Vihar, Delhi - DPCC | 2 | 17.103 | 17.206 |
| Aya Nagar, Delhi - IITM | 2 | 3.333 | 4.278 |
| Badarpur, Delhi-DPCC | 2 | 7.384 | 7.384 |
| Bawana, Delhi - DPCC | 2 | 8.028 | 9.458 |
| Burari Crossing, Delhi - IITM | 2 | 12.011 | 13.043 |
| Burari, Delhi-DPCC | 2 | 1.007 | 1.184 |
| CRRI Mathura Road, Delhi - IITM | 2 | 3.254 | 4.592 |
| Cantonment Area, Delhi - DPCC | 2 | 10.936 | 10.962 |
| Chandni Chowk, Delhi - IITM | 2 | 8.073 | 8.131 |
| Chhawla, Delhi-DPCC | 2 | 5.738 | 5.79 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 14.078 | 14.35 |
| DTU, Delhi - CPCB | 2 | 8.553 | 9.875 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 4.292 | 4.477 |
| Duhai, Ghaziabad-UPPCB | 2 | 5.705 | 5.85 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 9.859 | 10.015 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 0.439 | 0.458 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 1.72 | 1.743 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 6.705 | 6.712 |
| Ghoga, Delhi-DPCC | 2 | 4.173 | 5.672 |
| Ghummanhera, Delhi-DPCC | 2 | 4.005 | 4.362 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 3.782 | 3.865 |
| IGI Airport (T3), Delhi - IITM | 2 | 0.058 | 0.076 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 4.924 | 4.944 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 2.029 | 2.136 |
| IIT Delhi, Delhi - IITM | 2 | 6.741 | 7.715 |
| IMD Lodhi Road, Delhi - IITM | 2 | 1.331 | 1.351 |
| ITO, Delhi - CPCB | 2 | 54.994 | 76.647 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 9.169 | 9.174 |
| JNU, Delhi - DPCC | 2 | 18.987 | 19.342 |
| Jahangirpuri, Delhi - DPCC | 2 | 15.422 | 15.876 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 2.251 | 2.507 |
| Jharoda Kalan, Delhi-DPCC | 2 | 14.532 | 14.71 |
| Karala, Delhi-DPCC | 2 | 3.088 | 3.099 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 12.121 | 12.957 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 5.853 | 5.909 |
| Lodhi Road, Delhi - IITM | 2 | 5.873 | 5.938 |
| Loni, Ghaziabad - UPPCB | 2 | 3.011 | 3.029 |
| Maidan Garhi, Delhi-DPCC | 2 | 4.991 | 5.088 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 17.292 | 17.533 |
| Mandir Marg, Delhi - DPCC | 2 | 7.355 | 7.464 |
| Mundka, Delhi - DPCC | 2 | 18.897 | 19.056 |
| NIH Narela, Delhi - DPCC | 2 | 4.767 | 5.566 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 4.435 | 5.385 |
| NSIT Dwarka, Delhi - CPCB | 2 | 13.648 | 13.729 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 3.159 | 4.468 |
| Najafgarh, Delhi - DPCC | 2 | 8.611 | 11.872 |
| Nangloi, Delhi-DPCC | 2 | 2.598 | 2.749 |
| Narela, Delhi - DPCC | 2 | 3.407 | 3.982 |
| Nehru Nagar, Delhi - DPCC | 2 | 10.81 | 13.041 |
| New Industrial Town, Faridabad - HSPCB | 2 | 2.925 | 3.092 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 15.422 | 15.876 |
| North Campus, DU, Delhi - IITM | 2 | 12.645 | 14.758 |
| Okhla Phase-2, Delhi - DPCC | 2 | 12.979 | 12.982 |
| Patparganj, Delhi - DPCC | 2 | 8.157 | 8.587 |
| Punjabi Bagh, Delhi - DPCC | 2 | 10.074 | 10.44 |
| Pusa, Delhi - DPCC | 2 | 6.229 | 6.753 |
| Pusa, Delhi - IITM | 2 | 4.763 | 4.774 |
| R K Puram, Delhi - DPCC | 2 | 8.217 | 8.266 |
| Rauni, Greater Noida-UPPCB | 2 | 3.344 | 4.233 |
| Rohini, Delhi - DPCC | 2 | 15.15 | 15.412 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 5.385 | 5.46 |
| Sector 11, Faridabad - HSPCB | 2 | 3.928 | 4.368 |
| Sector 30, Faridabad - HSPCB | 2 | 6.338 | 7.921 |
| Sector-1, Noida - UPPCB | 2 | 4.866 | 4.954 |
| Sector-110, Noida-UPPCB | 2 | 1.293 | 1.812 |
| Sector-116, Noida - UPPCB | 2 | 2.251 | 2.564 |
| Sector-125, Noida - UPPCB | 2 | 3.605 | 3.618 |
| Sector-143, Noida-UPPCB | 2 | 10.248 | 10.751 |
| Sector-150, Noida-UPPCB | 2 | 5.195 | 5.523 |
| Sector-39, Noida-UPPCB | 2 | 2.766 | 2.771 |
| Sector-51, Gurugram - HSPCB | 2 | 11.294 | 11.634 |
| Sector-62, Noida - IITM | 2 | 14.625 | 15.716 |
| Shadipur, Delhi - CPCB | 2 | 3.087 | 3.74 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 6.167 | 7.851 |
| Sirifort, Delhi - CPCB | 2 | 3.982 | 4.63 |
| Sonia Vihar, Delhi - DPCC | 2 | 3.919 | 3.925 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 6.289 | 6.375 |
| Talkatora Garden, Delhi - DPCC | 2 | 10.838 | 10.993 |
| Teri Gram, Gurugram - HSPCB | 2 | 5.362 | 5.432 |
| Tikri Kalan, Delhi-DPCC | 2 | 12.468 | 13.835 |
| Uttam Nagar, Delhi-DPCC | 2 | 5.295 | 6.583 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 5.541 | 5.597 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 2.331 | 2.377 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 16.56 | 17.336 |
| Vivek Vihar, Delhi - DPCC | 2 | 3.871 | 4.6 |
| Wave City, Ghaziabad - UPPCB | 2 | 4.897 | 5.273 |
| Wazirpur, Delhi - DPCC | 2 | 18.15 | 18.242 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

