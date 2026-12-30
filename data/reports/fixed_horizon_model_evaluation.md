# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1696 (train: 1246, test: 360)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 360 | 4.111 | 5.709 |
| persistence | 360 | 3.15 | 4.368 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 77.0014 | 1.5882 |
| forecast_wind_speed_10m | 0.0079 | 0.0042 |
| forecast_wind_direction_10m | 0.0031 | 0.0032 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |
| forecast_shortwave_radiation | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0023 | 0.0174 |
| origin_observation_age_minutes | -0.0024 | 0.0069 |
| forecast_dew_point_2m | -0.0048 | 0.002 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 3.271 | 4.058 |
| Anand Vihar, Delhi - DPCC | 4 | 2.594 | 2.843 |
| Ashok Vihar, Delhi - DPCC | 4 | 4.329 | 5.336 |
| Aya Nagar, Delhi - IITM | 4 | 9.348 | 9.744 |
| Badarpur, Delhi-DPCC | 4 | 3.978 | 4.836 |
| Bawana, Delhi - DPCC | 4 | 2.894 | 3.091 |
| Burari Crossing, Delhi - IITM | 4 | 3.22 | 4.574 |
| Burari, Delhi-DPCC | 4 | 0.767 | 0.878 |
| CRRI Mathura Road, Delhi - IITM | 4 | 3.717 | 4.397 |
| Cantonment Area, Delhi - DPCC | 4 | 1.786 | 2.143 |
| Chandni Chowk, Delhi - IITM | 4 | 2.158 | 3.232 |
| Chhawla, Delhi-DPCC | 4 | 2.383 | 2.584 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 3.713 | 3.838 |
| DTU, Delhi - CPCB | 4 | 4.32 | 4.412 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 2.028 | 2.23 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 4 | 1.646 | 1.99 |
| Duhai, Ghaziabad-UPPCB | 4 | 1.76 | 1.952 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 3.506 | 3.604 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 3.17 | 4.014 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 0.976 | 1.226 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 1.071 | 1.493 |
| Ghoga, Delhi-DPCC | 4 | 13.314 | 17.049 |
| Ghummanhera, Delhi-DPCC | 4 | 7.983 | 8.275 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 1.216 | 1.412 |
| IGI Airport (T3), Delhi - IITM | 4 | 3.932 | 4.043 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 3.614 | 4.041 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 1.96 | 2.169 |
| IIT Delhi, Delhi - IITM | 4 | 4.661 | 5.584 |
| IMD Lodhi Road, Delhi - IITM | 4 | 3.099 | 3.33 |
| ITO, Delhi - CPCB | 4 | 7.27 | 8.502 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 7.7 | 7.769 |
| JNU, Delhi - DPCC | 4 | 6.749 | 6.996 |
| Jahangirpuri, Delhi - DPCC | 4 | 13.269 | 13.326 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 5.68 | 6.488 |
| Jharoda Kalan, Delhi-DPCC | 4 | 7.567 | 7.675 |
| Karala, Delhi-DPCC | 4 | 1.269 | 1.294 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 3.961 | 4.179 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 1.007 | 1.32 |
| Lodhi Road, Delhi - IITM | 4 | 2.01 | 2.055 |
| Loni, Ghaziabad - UPPCB | 4 | 4.505 | 7.667 |
| Maidan Garhi, Delhi-DPCC | 4 | 1.01 | 1.058 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 2.362 | 2.449 |
| Mandir Marg, Delhi - DPCC | 4 | 4.131 | 4.657 |
| Mundka, Delhi - DPCC | 4 | 3.722 | 3.93 |
| NIH Narela, Delhi - DPCC | 4 | 6.847 | 9.61 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 6.805 | 7.354 |
| NSIT Dwarka, Delhi - CPCB | 4 | 9.342 | 10.415 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 13.524 | 15.082 |
| Najafgarh, Delhi - DPCC | 4 | 10.312 | 10.483 |
| Nangloi, Delhi-DPCC | 4 | 1.414 | 1.438 |
| Narela, Delhi - DPCC | 4 | 4.275 | 5.09 |
| Nehru Nagar, Delhi - DPCC | 4 | 2.503 | 2.808 |
| New Industrial Town, Faridabad - HSPCB | 4 | 1.572 | 1.609 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 13.269 | 13.304 |
| North Campus, DU, Delhi - IITM | 4 | 4.559 | 5.188 |
| Okhla Phase-2, Delhi - DPCC | 4 | 1.61 | 1.984 |
| Patparganj, Delhi - DPCC | 4 | 1.483 | 1.651 |
| Punjabi Bagh, Delhi - DPCC | 4 | 4.973 | 5.956 |
| Pusa, Delhi - DPCC | 4 | 1.339 | 2.15 |
| Pusa, Delhi - IITM | 4 | 1.562 | 2.334 |
| R K Puram, Delhi - DPCC | 4 | 4.445 | 5.179 |
| Rohini, Delhi - DPCC | 4 | 5.26 | 5.837 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 0.927 | 1.215 |
| Sector 11, Faridabad - HSPCB | 4 | 1.108 | 1.281 |
| Sector 30, Faridabad - HSPCB | 4 | 3.431 | 3.512 |
| Sector-1, Noida - UPPCB | 4 | 1.174 | 1.324 |
| Sector-110, Noida-UPPCB | 4 | 0.878 | 0.955 |
| Sector-116, Noida - UPPCB | 4 | 3.276 | 3.466 |
| Sector-125, Noida - UPPCB | 4 | 0.332 | 0.435 |
| Sector-143, Noida-UPPCB | 4 | 4.718 | 4.883 |
| Sector-150, Noida-UPPCB | 4 | 4.372 | 4.454 |
| Sector-39, Noida-UPPCB | 4 | 1.575 | 1.694 |
| Sector-51, Gurugram - HSPCB | 4 | 3.096 | 3.363 |
| Sector-62, Noida - IITM | 4 | 4.111 | 4.33 |
| Shadipur, Delhi - CPCB | 4 | 1.099 | 1.372 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 1.359 | 1.534 |
| Sirifort, Delhi - CPCB | 4 | 3.017 | 3.39 |
| Sonia Vihar, Delhi - DPCC | 4 | 5.995 | 6.032 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 5.979 | 5.989 |
| Talkatora Garden, Delhi - DPCC | 4 | 2.817 | 3.218 |
| Teri Gram, Gurugram - HSPCB | 4 | 2.214 | 2.545 |
| Tikri Kalan, Delhi-DPCC | 4 | 9.444 | 11.121 |
| Uttam Nagar, Delhi-DPCC | 4 | 2.621 | 2.969 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 10.664 | 10.714 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 2.019 | 2.209 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 4 | 1.88 | 2.016 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 3.445 | 4.267 |
| Vivek Vihar, Delhi - DPCC | 4 | 4.8 | 5.398 |
| Wave City, Ghaziabad - UPPCB | 4 | 8.044 | 9.054 |
| Wazirpur, Delhi - DPCC | 4 | 5.882 | 5.965 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1334 (train: 890, test: 268)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 268 | 7.065 | 11.344 |
| persistence | 268 | 8.295 | 12.115 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 71.0261 | 2.1383 |
| forecast_relative_humidity_2m | 0.115 | 0.0101 |
| forecast_temperature_2m | 0.0898 | 0.0234 |
| forecast_boundary_layer_height | 0.0749 | 0.0271 |
| forecast_wind_speed_10m | 0.0352 | 0.0219 |
| forecast_dew_point_2m | 0.0327 | 0.039 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_wind_direction_10m | 0.0 | 0.0 |
| forecast_precipitation | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 14.048 | 20.543 |
| Anand Vihar, Delhi - DPCC | 3 | 5.048 | 5.269 |
| Ashok Vihar, Delhi - DPCC | 3 | 3.999 | 5.653 |
| Aya Nagar, Delhi - IITM | 3 | 13.353 | 14.33 |
| Badarpur, Delhi-DPCC | 3 | 6.561 | 6.62 |
| Bawana, Delhi - DPCC | 3 | 5.492 | 6.011 |
| Burari Crossing, Delhi - IITM | 3 | 9.777 | 11.214 |
| Burari, Delhi-DPCC | 3 | 3.959 | 4.342 |
| CRRI Mathura Road, Delhi - IITM | 3 | 16.263 | 17.661 |
| Cantonment Area, Delhi - DPCC | 3 | 9.973 | 10.705 |
| Chandni Chowk, Delhi - IITM | 3 | 7.188 | 8.958 |
| Chhawla, Delhi-DPCC | 3 | 2.034 | 2.206 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 7.154 | 9.134 |
| DTU, Delhi - CPCB | 3 | 3.449 | 4.5 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 2.365 | 2.761 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 2 | 3.505 | 4.911 |
| Duhai, Ghaziabad-UPPCB | 3 | 0.563 | 0.64 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 0.839 | 1.088 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 1.287 | 1.603 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 2.048 | 2.079 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 2.4 | 2.55 |
| Ghoga, Delhi-DPCC | 3 | 15.256 | 18.574 |
| Ghummanhera, Delhi-DPCC | 3 | 16.758 | 17.046 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 2.574 | 2.925 |
| IGI Airport (T3), Delhi - IITM | 3 | 4.192 | 4.45 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 6.056 | 6.096 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1.36 | 1.513 |
| IIT Delhi, Delhi - IITM | 3 | 8.949 | 9.207 |
| IMD Lodhi Road, Delhi - IITM | 3 | 2.694 | 3.128 |
| ITO, Delhi - CPCB | 3 | 37.658 | 60.785 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 8.82 | 10.917 |
| JNU, Delhi - DPCC | 3 | 11.588 | 11.958 |
| Jahangirpuri, Delhi - DPCC | 3 | 17.794 | 17.869 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 7.276 | 7.822 |
| Jharoda Kalan, Delhi-DPCC | 3 | 13.001 | 13.076 |
| Karala, Delhi-DPCC | 3 | 4.068 | 4.087 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 11.127 | 12.196 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 1.774 | 1.785 |
| Lodhi Road, Delhi - IITM | 3 | 0.178 | 0.215 |
| Loni, Ghaziabad - UPPCB | 3 | 3.404 | 3.729 |
| Maidan Garhi, Delhi-DPCC | 3 | 1.878 | 1.991 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 17.722 | 24.579 |
| Mandir Marg, Delhi - DPCC | 3 | 7.202 | 7.498 |
| Mundka, Delhi - DPCC | 3 | 6.548 | 6.676 |
| NIH Narela, Delhi - DPCC | 3 | 5.636 | 8.133 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 4.356 | 5.719 |
| NSIT Dwarka, Delhi - CPCB | 3 | 10.929 | 11.191 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 12.453 | 13.156 |
| Najafgarh, Delhi - DPCC | 3 | 16.267 | 16.545 |
| Nangloi, Delhi-DPCC | 3 | 1.511 | 1.798 |
| Narela, Delhi - DPCC | 3 | 7.374 | 8.916 |
| Nehru Nagar, Delhi - DPCC | 3 | 3.362 | 4.714 |
| New Industrial Town, Faridabad - HSPCB | 3 | 2.549 | 3.053 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 17.461 | 17.605 |
| North Campus, DU, Delhi - IITM | 3 | 15.136 | 24.166 |
| Okhla Phase-2, Delhi - DPCC | 3 | 6.516 | 7.14 |
| Patparganj, Delhi - DPCC | 3 | 5.519 | 5.982 |
| Punjabi Bagh, Delhi - DPCC | 3 | 7.96 | 8.219 |
| Pusa, Delhi - DPCC | 3 | 4.857 | 5.631 |
| Pusa, Delhi - IITM | 3 | 2.317 | 2.814 |
| R K Puram, Delhi - DPCC | 3 | 8.087 | 8.5 |
| Rohini, Delhi - DPCC | 3 | 5.284 | 5.515 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 2.824 | 3.445 |
| Sector 11, Faridabad - HSPCB | 3 | 3.061 | 3.578 |
| Sector 30, Faridabad - HSPCB | 3 | 2.259 | 2.608 |
| Sector-1, Noida - UPPCB | 3 | 2.409 | 2.67 |
| Sector-110, Noida-UPPCB | 3 | 2.208 | 2.775 |
| Sector-116, Noida - UPPCB | 3 | 6.585 | 6.622 |
| Sector-125, Noida - UPPCB | 3 | 1.226 | 1.367 |
| Sector-143, Noida-UPPCB | 3 | 7.418 | 7.596 |
| Sector-150, Noida-UPPCB | 3 | 9.495 | 9.589 |
| Sector-39, Noida-UPPCB | 3 | 3.441 | 3.484 |
| Sector-51, Gurugram - HSPCB | 3 | 9.944 | 11.525 |
| Sector-62, Noida - IITM | 3 | 7.088 | 7.921 |
| Shadipur, Delhi - CPCB | 3 | 1.993 | 2.677 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 1.706 | 1.756 |
| Sirifort, Delhi - CPCB | 3 | 3.37 | 3.78 |
| Sonia Vihar, Delhi - DPCC | 3 | 5.175 | 5.639 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 6.436 | 7.945 |
| Talkatora Garden, Delhi - DPCC | 3 | 9.307 | 9.667 |
| Teri Gram, Gurugram - HSPCB | 3 | 5.428 | 5.436 |
| Tikri Kalan, Delhi-DPCC | 3 | 15.402 | 18.677 |
| Uttam Nagar, Delhi-DPCC | 3 | 2.686 | 2.926 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 16.727 | 17.703 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 2.284 | 2.309 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 2 | 2.826 | 3.082 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 10.824 | 11.008 |
| Vivek Vihar, Delhi - DPCC | 3 | 9.37 | 10.218 |
| Wave City, Ghaziabad - UPPCB | 3 | 10.599 | 11.679 |
| Wazirpur, Delhi - DPCC | 3 | 4.369 | 4.571 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

