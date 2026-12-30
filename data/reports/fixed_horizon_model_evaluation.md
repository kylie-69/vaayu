# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1966 (train: 1516, test: 450)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 450 | 4.037 | 5.719 |
| persistence | 450 | 4.08 | 5.543 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 75.4376 | 1.6162 |
| forecast_shortwave_radiation | 0.0179 | 0.0039 |
| origin_observation_age_minutes | 0.0129 | 0.0074 |
| forecast_surface_pressure | 0.0104 | 0.0099 |
| forecast_wind_direction_10m | 0.0066 | 0.007 |
| forecast_lead_minutes | 0.0062 | 0.0109 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 5 | 3.403 | 3.481 |
| Anand Vihar, Delhi - DPCC | 5 | 1.623 | 2.406 |
| Ashok Vihar, Delhi - DPCC | 5 | 3.483 | 3.707 |
| Aya Nagar, Delhi - IITM | 5 | 5.018 | 5.105 |
| Badarpur, Delhi-DPCC | 5 | 4.418 | 4.731 |
| Bawana, Delhi - DPCC | 5 | 1.139 | 1.594 |
| Burari Crossing, Delhi - IITM | 5 | 3.502 | 4.378 |
| Burari, Delhi-DPCC | 5 | 0.556 | 0.612 |
| CRRI Mathura Road, Delhi - IITM | 5 | 6.632 | 7.339 |
| Cantonment Area, Delhi - DPCC | 5 | 2.032 | 3.165 |
| Chandni Chowk, Delhi - IITM | 5 | 5.708 | 6.038 |
| Chhawla, Delhi-DPCC | 5 | 6.129 | 11.178 |
| Commonwealth Sports Complex, Delhi - DPCC | 5 | 4.189 | 4.447 |
| DTU, Delhi - CPCB | 5 | 2.667 | 2.853 |
| Dasna Dehat, Ghaziabad-UPPCB | 5 | 2.328 | 3.149 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 5 | 5.199 | 6.159 |
| Duhai, Ghaziabad-UPPCB | 5 | 1.203 | 1.441 |
| Dwarka-Sector 8, Delhi - DPCC | 5 | 7.736 | 8.939 |
| Gaur Yamuna City, Greater Noida-UPPCB | 5 | 3.725 | 4.138 |
| Gautam Buddha University, Greater Noida-UPPCB | 5 | 0.841 | 0.891 |
| Ghodi Bachheda, Greater Noida-UPPCB | 5 | 1.249 | 1.33 |
| Ghoga, Delhi-DPCC | 5 | 18.241 | 20.924 |
| Ghummanhera, Delhi-DPCC | 5 | 4.494 | 5.945 |
| Govindpuram, Ghaziabad - UPPCB | 5 | 1.502 | 1.524 |
| IGI Airport (T3), Delhi - IITM | 5 | 2.015 | 2.629 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 5 | 3.178 | 3.224 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 5 | 0.946 | 1.149 |
| IIT Delhi, Delhi - IITM | 5 | 1.941 | 2.114 |
| IMD Lodhi Road, Delhi - IITM | 5 | 4.234 | 4.343 |
| ITO, Delhi - CPCB | 5 | 7.596 | 8.069 |
| Indirapuram, Ghaziabad - UPPCB | 5 | 8.712 | 9.147 |
| JNU, Delhi - DPCC | 5 | 1.544 | 2.416 |
| Jahangirpuri, Delhi - DPCC | 5 | 5.265 | 5.364 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 5 | 4.047 | 4.721 |
| Jharoda Kalan, Delhi-DPCC | 5 | 3.332 | 4.202 |
| Karala, Delhi-DPCC | 5 | 1.117 | 1.158 |
| Knowledge Park - V, Greater Noida - UPPCB | 5 | 2.851 | 2.929 |
| Knowledge Park-III, Greater Noida - UPPCB | 5 | 1.884 | 2.155 |
| Lodhi Road, Delhi - IITM | 5 | 1.474 | 1.708 |
| Loni, Ghaziabad - UPPCB | 5 | 9.181 | 10.05 |
| Maidan Garhi, Delhi-DPCC | 5 | 1.237 | 1.311 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 5 | 2.4 | 4.193 |
| Mandir Marg, Delhi - DPCC | 5 | 3.896 | 4.705 |
| Mundka, Delhi - DPCC | 5 | 3.583 | 4.2 |
| NIH Narela, Delhi - DPCC | 5 | 2.381 | 3.481 |
| NISE Gwal Pahari, Gurugram - IITM | 5 | 11.606 | 12.596 |
| NSIT Dwarka, Delhi - CPCB | 5 | 12.774 | 13.509 |
| NSUT Jaffarpur, Delhi - DPCC | 5 | 9.321 | 10.442 |
| Najafgarh, Delhi - DPCC | 5 | 6.624 | 7.099 |
| Nangloi, Delhi-DPCC | 5 | 1.333 | 1.347 |
| Narela, Delhi - DPCC | 5 | 3.999 | 4.33 |
| Nehru Nagar, Delhi - DPCC | 5 | 3.729 | 4.497 |
| New Industrial Town, Faridabad - HSPCB | 5 | 2.376 | 2.439 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 5 | 2.363 | 2.57 |
| North Campus, DU, Delhi - IITM | 5 | 4.282 | 5.055 |
| Okhla Phase-2, Delhi - DPCC | 5 | 10.249 | 12.429 |
| Patparganj, Delhi - DPCC | 5 | 7.719 | 9.091 |
| Punjabi Bagh, Delhi - DPCC | 5 | 2.196 | 3.283 |
| Pusa, Delhi - DPCC | 5 | 1.258 | 1.712 |
| Pusa, Delhi - IITM | 5 | 3.08 | 4.098 |
| R K Puram, Delhi - DPCC | 5 | 5.039 | 5.686 |
| Rohini, Delhi - DPCC | 5 | 3.84 | 3.863 |
| Sanjay Nagar, Ghaziabad - UPPCB | 5 | 0.685 | 1.006 |
| Sector 11, Faridabad - HSPCB | 5 | 3.011 | 3.066 |
| Sector 30, Faridabad - HSPCB | 5 | 4.286 | 4.311 |
| Sector-1, Noida - UPPCB | 5 | 2.399 | 2.406 |
| Sector-110, Noida-UPPCB | 5 | 1.465 | 1.524 |
| Sector-116, Noida - UPPCB | 5 | 2.463 | 2.655 |
| Sector-125, Noida - UPPCB | 5 | 2.132 | 2.19 |
| Sector-143, Noida-UPPCB | 5 | 4.643 | 4.762 |
| Sector-150, Noida-UPPCB | 5 | 3.522 | 3.906 |
| Sector-39, Noida-UPPCB | 5 | 0.977 | 1.076 |
| Sector-51, Gurugram - HSPCB | 5 | 4.567 | 4.71 |
| Sector-62, Noida - IITM | 5 | 3.743 | 4.745 |
| Shadipur, Delhi - CPCB | 5 | 1.531 | 1.637 |
| Shiv Nadar University, Greater Noida-UPPCB | 5 | 1.669 | 1.757 |
| Sirifort, Delhi - CPCB | 5 | 3.591 | 4.581 |
| Sonia Vihar, Delhi - DPCC | 5 | 4.262 | 5.386 |
| Sri Aurobindo Marg, Delhi - DPCC | 5 | 4.315 | 4.518 |
| Talkatora Garden, Delhi - DPCC | 5 | 3.56 | 4.544 |
| Teri Gram, Gurugram - HSPCB | 5 | 3.919 | 6.883 |
| Tikri Kalan, Delhi-DPCC | 5 | 9.213 | 10.221 |
| Uttam Nagar, Delhi-DPCC | 5 | 2.747 | 2.894 |
| Vasundhara Enclave, Delhi - DPCC | 5 | 5.31 | 6.109 |
| Vasundhara, Ghaziabad - UPPCB | 5 | 4.62 | 5.064 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 5 | 4.204 | 4.949 |
| Vikas Sadan, Gurugram - HSPCB | 5 | 4.357 | 5.061 |
| Vivek Vihar, Delhi - DPCC | 5 | 3.994 | 4.686 |
| Wave City, Ghaziabad - UPPCB | 5 | 7.46 | 8.52 |
| Wazirpur, Delhi - DPCC | 5 | 3.043 | 4.045 |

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
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |
| forecast_shortwave_radiation | -0.0 | 0.0 |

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

