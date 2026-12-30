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

