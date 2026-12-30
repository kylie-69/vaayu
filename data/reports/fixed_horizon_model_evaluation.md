# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1786 (train: 1426, test: 360)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 360 | 4.039 | 5.891 |
| persistence | 360 | 3.611 | 5.129 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 76.776 | 1.4724 |
| forecast_wind_direction_10m | 0.0208 | 0.0165 |
| forecast_lead_minutes | 0.0167 | 0.0062 |
| forecast_wind_speed_10m | 0.0029 | 0.0104 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_dew_point_2m | 0.0 | 0.0 |
| forecast_precipitation | 0.0 | 0.0 |
| forecast_shortwave_radiation | 0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0024 | 0.0075 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 3.872 | 4.166 |
| Anand Vihar, Delhi - DPCC | 4 | 2.472 | 3.084 |
| Ashok Vihar, Delhi - DPCC | 4 | 3.928 | 4.241 |
| Aya Nagar, Delhi - IITM | 4 | 5.712 | 5.866 |
| Badarpur, Delhi-DPCC | 4 | 4.307 | 4.767 |
| Bawana, Delhi - DPCC | 4 | 1.482 | 1.836 |
| Burari Crossing, Delhi - IITM | 4 | 4.588 | 5.23 |
| Burari, Delhi-DPCC | 4 | 0.654 | 0.687 |
| CRRI Mathura Road, Delhi - IITM | 4 | 6.463 | 7.373 |
| Cantonment Area, Delhi - DPCC | 4 | 2.818 | 3.658 |
| Chandni Chowk, Delhi - IITM | 4 | 5.044 | 5.799 |
| Chhawla, Delhi-DPCC | 4 | 8.203 | 12.524 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 4.105 | 4.539 |
| DTU, Delhi - CPCB | 4 | 3.648 | 3.863 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 2.185 | 2.618 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 4 | 2.388 | 3.51 |
| Duhai, Ghaziabad-UPPCB | 4 | 1.046 | 1.267 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 4.958 | 6.352 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 3.341 | 4.174 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 0.786 | 0.864 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 1.108 | 1.14 |
| Ghoga, Delhi-DPCC | 4 | 17.363 | 21.053 |
| Ghummanhera, Delhi-DPCC | 4 | 7.02 | 7.502 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 1.178 | 1.327 |
| IGI Airport (T3), Delhi - IITM | 4 | 3.055 | 3.234 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 3.411 | 3.445 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 1.636 | 1.677 |
| IIT Delhi, Delhi - IITM | 4 | 2.817 | 2.858 |
| IMD Lodhi Road, Delhi - IITM | 4 | 4.254 | 4.5 |
| ITO, Delhi - CPCB | 4 | 9.425 | 10.115 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 9.612 | 10.03 |
| JNU, Delhi - DPCC | 4 | 3.702 | 4.606 |
| Jahangirpuri, Delhi - DPCC | 4 | 6.491 | 7.034 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 3.45 | 3.594 |
| Jharoda Kalan, Delhi-DPCC | 4 | 4.705 | 5.014 |
| Karala, Delhi-DPCC | 4 | 1.159 | 1.232 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 2.814 | 2.973 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 1.205 | 1.552 |
| Lodhi Road, Delhi - IITM | 4 | 1.607 | 1.699 |
| Loni, Ghaziabad - UPPCB | 4 | 9.947 | 13.375 |
| Maidan Garhi, Delhi-DPCC | 4 | 0.938 | 1.107 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 3.049 | 4.127 |
| Mandir Marg, Delhi - DPCC | 4 | 3.213 | 3.258 |
| Mundka, Delhi - DPCC | 4 | 1.687 | 2.283 |
| NIH Narela, Delhi - DPCC | 4 | 5.357 | 6.945 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 10.644 | 13.263 |
| NSIT Dwarka, Delhi - CPCB | 4 | 13.49 | 15.459 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 11.1 | 12.502 |
| Najafgarh, Delhi - DPCC | 4 | 6.67 | 7.724 |
| Nangloi, Delhi-DPCC | 4 | 1.446 | 1.482 |
| Narela, Delhi - DPCC | 4 | 4.087 | 4.122 |
| Nehru Nagar, Delhi - DPCC | 4 | 2.347 | 2.674 |
| New Industrial Town, Faridabad - HSPCB | 4 | 1.997 | 2.197 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 4.991 | 5.31 |
| North Campus, DU, Delhi - IITM | 4 | 5.479 | 6.152 |
| Okhla Phase-2, Delhi - DPCC | 4 | 5.322 | 7.27 |
| Patparganj, Delhi - DPCC | 4 | 4.53 | 5.791 |
| Punjabi Bagh, Delhi - DPCC | 4 | 4.764 | 5.429 |
| Pusa, Delhi - DPCC | 4 | 2.042 | 2.368 |
| Pusa, Delhi - IITM | 4 | 2.909 | 4.379 |
| R K Puram, Delhi - DPCC | 4 | 4.105 | 4.144 |
| Rohini, Delhi - DPCC | 4 | 5.713 | 5.958 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 1.171 | 1.273 |
| Sector 11, Faridabad - HSPCB | 4 | 1.773 | 2.079 |
| Sector 30, Faridabad - HSPCB | 4 | 3.288 | 3.392 |
| Sector-1, Noida - UPPCB | 4 | 1.274 | 1.616 |
| Sector-110, Noida-UPPCB | 4 | 0.263 | 0.312 |
| Sector-116, Noida - UPPCB | 4 | 1.728 | 2.173 |
| Sector-125, Noida - UPPCB | 4 | 0.869 | 0.934 |
| Sector-143, Noida-UPPCB | 4 | 4.6 | 4.862 |
| Sector-150, Noida-UPPCB | 4 | 2.652 | 3.05 |
| Sector-39, Noida-UPPCB | 4 | 1.351 | 1.376 |
| Sector-51, Gurugram - HSPCB | 4 | 3.386 | 3.597 |
| Sector-62, Noida - IITM | 4 | 2.953 | 3.395 |
| Shadipur, Delhi - CPCB | 4 | 0.761 | 0.894 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 1.695 | 1.77 |
| Sirifort, Delhi - CPCB | 4 | 1.468 | 2.666 |
| Sonia Vihar, Delhi - DPCC | 4 | 2.449 | 2.573 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 5.069 | 5.215 |
| Talkatora Garden, Delhi - DPCC | 4 | 1.953 | 2.526 |
| Teri Gram, Gurugram - HSPCB | 4 | 4.098 | 7.587 |
| Tikri Kalan, Delhi-DPCC | 4 | 9.707 | 10.279 |
| Uttam Nagar, Delhi-DPCC | 4 | 3.788 | 3.9 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 7.299 | 7.762 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 2.868 | 3.423 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 4 | 3.378 | 4.813 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 2.49 | 3.165 |
| Vivek Vihar, Delhi - DPCC | 4 | 2.691 | 2.739 |
| Wave City, Ghaziabad - UPPCB | 4 | 9.061 | 9.504 |
| Wazirpur, Delhi - DPCC | 4 | 5.603 | 5.743 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1514 (train: 978, test: 360)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 360 | 7.084 | 9.819 |
| persistence | 360 | 6.292 | 8.305 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 73.8309 | 1.6099 |
| forecast_wind_direction_10m | 0.0511 | 0.0296 |
| forecast_relative_humidity_2m | 0.0076 | 0.0021 |
| forecast_wind_speed_10m | 0.0034 | 0.0041 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | 0.0 | 0.0 |
| forecast_precipitation | 0.0 | 0.0 |
| forecast_shortwave_radiation | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 15.295 | 19.296 |
| Anand Vihar, Delhi - DPCC | 4 | 5.363 | 6.08 |
| Ashok Vihar, Delhi - DPCC | 4 | 8.65 | 9.039 |
| Aya Nagar, Delhi - IITM | 4 | 13.487 | 14.087 |
| Badarpur, Delhi-DPCC | 4 | 6.69 | 6.696 |
| Bawana, Delhi - DPCC | 4 | 5.08 | 5.74 |
| Burari Crossing, Delhi - IITM | 4 | 5.066 | 5.971 |
| Burari, Delhi-DPCC | 4 | 2.429 | 2.563 |
| CRRI Mathura Road, Delhi - IITM | 4 | 10.592 | 12.622 |
| Cantonment Area, Delhi - DPCC | 4 | 8.463 | 9.336 |
| Chandni Chowk, Delhi - IITM | 4 | 3.66 | 4.101 |
| Chhawla, Delhi-DPCC | 4 | 15.992 | 20.716 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 2.232 | 2.784 |
| DTU, Delhi - CPCB | 4 | 4.495 | 5.569 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 2.407 | 2.534 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 4 | 2.251 | 3.523 |
| Duhai, Ghaziabad-UPPCB | 4 | 2.279 | 2.867 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 1.359 | 1.43 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 3.854 | 4.413 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 1.834 | 1.937 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 1.656 | 1.809 |
| Ghoga, Delhi-DPCC | 4 | 25.315 | 27.458 |
| Ghummanhera, Delhi-DPCC | 4 | 18.313 | 18.337 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 1.555 | 1.797 |
| IGI Airport (T3), Delhi - IITM | 4 | 3.771 | 3.966 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 5.256 | 5.507 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 2.896 | 3.214 |
| IIT Delhi, Delhi - IITM | 4 | 5.823 | 6.782 |
| IMD Lodhi Road, Delhi - IITM | 4 | 5.717 | 6.399 |
| ITO, Delhi - CPCB | 4 | 8.188 | 9.565 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 15.042 | 15.666 |
| JNU, Delhi - DPCC | 4 | 10.071 | 10.305 |
| Jahangirpuri, Delhi - DPCC | 4 | 15.633 | 15.645 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 6.803 | 7.232 |
| Jharoda Kalan, Delhi-DPCC | 4 | 12.37 | 12.413 |
| Karala, Delhi-DPCC | 4 | 3.647 | 3.714 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 4.599 | 5.593 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 1.15 | 1.177 |
| Lodhi Road, Delhi - IITM | 4 | 0.566 | 0.614 |
| Loni, Ghaziabad - UPPCB | 4 | 7.825 | 9.713 |
| Maidan Garhi, Delhi-DPCC | 4 | 1.525 | 1.637 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 12.208 | 21.358 |
| Mandir Marg, Delhi - DPCC | 4 | 5.177 | 6.229 |
| Mundka, Delhi - DPCC | 4 | 3.591 | 3.727 |
| NIH Narela, Delhi - DPCC | 4 | 6.417 | 8.124 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 9.437 | 10.612 |
| NSIT Dwarka, Delhi - CPCB | 4 | 15.792 | 16.297 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 18.521 | 19.205 |
| Najafgarh, Delhi - DPCC | 4 | 15.286 | 15.606 |
| Nangloi, Delhi-DPCC | 4 | 1.988 | 2.337 |
| Narela, Delhi - DPCC | 4 | 10.256 | 10.523 |
| Nehru Nagar, Delhi - DPCC | 4 | 5.656 | 7.733 |
| New Industrial Town, Faridabad - HSPCB | 4 | 2.67 | 3.172 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 14.633 | 14.742 |
| North Campus, DU, Delhi - IITM | 4 | 18.663 | 23.803 |
| Okhla Phase-2, Delhi - DPCC | 4 | 3.941 | 4.797 |
| Patparganj, Delhi - DPCC | 4 | 3.07 | 4.368 |
| Punjabi Bagh, Delhi - DPCC | 4 | 6.772 | 6.989 |
| Pusa, Delhi - DPCC | 4 | 5.535 | 6.473 |
| Pusa, Delhi - IITM | 4 | 4.323 | 5.149 |
| R K Puram, Delhi - DPCC | 4 | 5.74 | 6.999 |
| Rohini, Delhi - DPCC | 4 | 9.936 | 10.29 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 3.575 | 3.583 |
| Sector 11, Faridabad - HSPCB | 4 | 4.739 | 5.242 |
| Sector 30, Faridabad - HSPCB | 4 | 1.53 | 2.115 |
| Sector-1, Noida - UPPCB | 4 | 1.188 | 2.065 |
| Sector-110, Noida-UPPCB | 4 | 5.278 | 5.687 |
| Sector-116, Noida - UPPCB | 4 | 6.479 | 6.6 |
| Sector-125, Noida - UPPCB | 4 | 1.282 | 1.372 |
| Sector-143, Noida-UPPCB | 4 | 10.233 | 10.864 |
| Sector-150, Noida-UPPCB | 4 | 8.314 | 8.335 |
| Sector-39, Noida-UPPCB | 4 | 2.906 | 3.248 |
| Sector-51, Gurugram - HSPCB | 4 | 6.422 | 8.465 |
| Sector-62, Noida - IITM | 4 | 7.79 | 8.12 |
| Shadipur, Delhi - CPCB | 4 | 3.938 | 4.137 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 1.747 | 2.078 |
| Sirifort, Delhi - CPCB | 4 | 1.911 | 2.139 |
| Sonia Vihar, Delhi - DPCC | 4 | 4.978 | 5.104 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 8.803 | 8.986 |
| Talkatora Garden, Delhi - DPCC | 4 | 9.98 | 10.071 |
| Teri Gram, Gurugram - HSPCB | 4 | 8.103 | 8.713 |
| Tikri Kalan, Delhi-DPCC | 4 | 12.742 | 17.31 |
| Uttam Nagar, Delhi-DPCC | 4 | 4.754 | 6.112 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 18.991 | 19.218 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 2.334 | 2.438 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 4 | 3.186 | 3.43 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 7.336 | 7.593 |
| Vivek Vihar, Delhi - DPCC | 4 | 6.403 | 8.187 |
| Wave City, Ghaziabad - UPPCB | 4 | 16.08 | 16.521 |
| Wazirpur, Delhi - DPCC | 4 | 7.763 | 7.857 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

