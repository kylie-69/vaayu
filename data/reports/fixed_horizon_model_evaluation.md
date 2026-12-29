# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 890 (train: 712, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 3.636 | 4.741 |
| persistence | 178 | 4.798 | 5.967 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 70.2076 | 1.7141 |
| origin_observation_age_minutes | 0.0133 | 0.0079 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |
| forecast_cloud_cover | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 11.869 | 12.099 |
| Anand Vihar, Delhi - DPCC | 2 | 1.507 | 1.958 |
| Ashok Vihar, Delhi - DPCC | 2 | 4.641 | 4.641 |
| Aya Nagar, Delhi - IITM | 2 | 5.359 | 5.372 |
| Badarpur, Delhi-DPCC | 2 | 3.644 | 3.69 |
| Bawana, Delhi - DPCC | 2 | 1.9 | 2.588 |
| Burari Crossing, Delhi - IITM | 2 | 3.36 | 3.632 |
| Burari, Delhi-DPCC | 2 | 0.672 | 0.75 |
| CRRI Mathura Road, Delhi - IITM | 2 | 2.363 | 3.28 |
| Cantonment Area, Delhi - DPCC | 2 | 5.415 | 5.892 |
| Chandni Chowk, Delhi - IITM | 2 | 3.926 | 4.004 |
| Chhawla, Delhi-DPCC | 2 | 4.185 | 4.186 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 7.892 | 8.04 |
| DTU, Delhi - CPCB | 2 | 1.784 | 2.017 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 0.876 | 1.075 |
| Duhai, Ghaziabad-UPPCB | 2 | 1.123 | 1.2 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 3.645 | 3.656 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 1.153 | 1.155 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 1.619 | 1.914 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 1.623 | 1.625 |
| Ghoga, Delhi-DPCC | 2 | 1.972 | 1.972 |
| Ghummanhera, Delhi-DPCC | 2 | 4.953 | 4.987 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 2.801 | 2.803 |
| IGI Airport (T3), Delhi - IITM | 2 | 2.476 | 2.718 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 2.739 | 2.91 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 0.35 | 0.429 |
| IIT Delhi, Delhi - IITM | 2 | 4.701 | 4.794 |
| IMD Lodhi Road, Delhi - IITM | 2 | 1.488 | 1.662 |
| ITO, Delhi - CPCB | 2 | 0.484 | 0.553 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 3.056 | 3.056 |
| JNU, Delhi - DPCC | 2 | 11.28 | 11.295 |
| Jahangirpuri, Delhi - DPCC | 2 | 8.176 | 8.436 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 3.056 | 3.5 |
| Jharoda Kalan, Delhi-DPCC | 2 | 7.344 | 7.396 |
| Karala, Delhi-DPCC | 2 | 3.45 | 3.452 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 3.41 | 3.414 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 1.858 | 2.252 |
| Lodhi Road, Delhi - IITM | 2 | 1.293 | 1.541 |
| Loni, Ghaziabad - UPPCB | 2 | 1.202 | 1.316 |
| Maidan Garhi, Delhi-DPCC | 2 | 0.659 | 0.662 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 10.627 | 10.993 |
| Mandir Marg, Delhi - DPCC | 2 | 5.511 | 5.663 |
| Mundka, Delhi - DPCC | 2 | 5.272 | 5.806 |
| NIH Narela, Delhi - DPCC | 2 | 0.897 | 0.899 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 1.847 | 1.847 |
| NSIT Dwarka, Delhi - CPCB | 2 | 2.16 | 2.161 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 2.24 | 2.378 |
| Najafgarh, Delhi - DPCC | 2 | 3.344 | 4.114 |
| Nangloi, Delhi-DPCC | 2 | 1.942 | 2.015 |
| Narela, Delhi - DPCC | 2 | 3.824 | 3.99 |
| Nehru Nagar, Delhi - DPCC | 2 | 1.493 | 1.895 |
| New Industrial Town, Faridabad - HSPCB | 2 | 1.235 | 1.371 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 6.676 | 6.86 |
| North Campus, DU, Delhi - IITM | 2 | 13.473 | 13.68 |
| Okhla Phase-2, Delhi - DPCC | 2 | 5.765 | 5.769 |
| Patparganj, Delhi - DPCC | 2 | 5.151 | 5.189 |
| Punjabi Bagh, Delhi - DPCC | 2 | 5.444 | 7.234 |
| Pusa, Delhi - DPCC | 2 | 3.659 | 3.659 |
| Pusa, Delhi - IITM | 2 | 1.149 | 1.186 |
| R K Puram, Delhi - DPCC | 2 | 3.159 | 3.24 |
| Rauni, Greater Noida-UPPCB | 2 | 1.91 | 1.929 |
| Rohini, Delhi - DPCC | 2 | 5.809 | 5.817 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 2.557 | 2.616 |
| Sector 11, Faridabad - HSPCB | 2 | 0.431 | 0.437 |
| Sector 30, Faridabad - HSPCB | 2 | 0.299 | 0.361 |
| Sector-1, Noida - UPPCB | 2 | 2.222 | 2.334 |
| Sector-110, Noida-UPPCB | 2 | 2.093 | 2.161 |
| Sector-116, Noida - UPPCB | 2 | 1.225 | 1.73 |
| Sector-125, Noida - UPPCB | 2 | 2.433 | 2.477 |
| Sector-143, Noida-UPPCB | 2 | 6.439 | 6.511 |
| Sector-150, Noida-UPPCB | 2 | 4.309 | 4.309 |
| Sector-39, Noida-UPPCB | 2 | 1.993 | 2.07 |
| Sector-51, Gurugram - HSPCB | 2 | 4.923 | 5.446 |
| Sector-62, Noida - IITM | 2 | 6.042 | 6.082 |
| Shadipur, Delhi - CPCB | 2 | 1.297 | 1.331 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 2.388 | 2.757 |
| Sirifort, Delhi - CPCB | 2 | 2.159 | 2.206 |
| Sonia Vihar, Delhi - DPCC | 2 | 3.151 | 3.181 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 5.538 | 5.54 |
| Talkatora Garden, Delhi - DPCC | 2 | 7.05 | 7.185 |
| Teri Gram, Gurugram - HSPCB | 2 | 3.869 | 3.871 |
| Tikri Kalan, Delhi-DPCC | 2 | 9.23 | 9.471 |
| Uttam Nagar, Delhi-DPCC | 2 | 0.629 | 0.692 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 3.683 | 4.265 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 1.356 | 1.357 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 9.422 | 10.718 |
| Vivek Vihar, Delhi - DPCC | 2 | 4.369 | 4.369 |
| Wave City, Ghaziabad - UPPCB | 2 | 1.487 | 1.781 |
| Wazirpur, Delhi - DPCC | 2 | 5.092 | 5.198 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 712 (train: 267, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 7.256 | 9.795 |
| persistence | 178 | 8.904 | 10.819 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 66.0916 | 1.4176 |
| origin_observation_age_minutes | -0.0 | 0.0 |
| forecast_lead_minutes | -0.0 | 0.0 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 15.301 | 15.508 |
| Anand Vihar, Delhi - DPCC | 2 | 7.865 | 7.925 |
| Ashok Vihar, Delhi - DPCC | 2 | 7.627 | 7.629 |
| Aya Nagar, Delhi - IITM | 2 | 3.676 | 4.891 |
| Badarpur, Delhi-DPCC | 2 | 4.908 | 5.127 |
| Bawana, Delhi - DPCC | 2 | 2.271 | 3.041 |
| Burari Crossing, Delhi - IITM | 2 | 7.582 | 8.348 |
| Burari, Delhi-DPCC | 2 | 1.733 | 1.741 |
| CRRI Mathura Road, Delhi - IITM | 2 | 13.323 | 13.404 |
| Cantonment Area, Delhi - DPCC | 2 | 11.439 | 11.619 |
| Chandni Chowk, Delhi - IITM | 2 | 6.649 | 6.667 |
| Chhawla, Delhi-DPCC | 2 | 3.791 | 3.903 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 15.437 | 15.467 |
| DTU, Delhi - CPCB | 2 | 10.132 | 10.266 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 4.356 | 4.384 |
| Duhai, Ghaziabad-UPPCB | 2 | 0.953 | 1.068 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 12.351 | 12.361 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 0.408 | 0.409 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 3.542 | 3.574 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 3.454 | 4.565 |
| Ghoga, Delhi-DPCC | 2 | 15.854 | 15.886 |
| Ghummanhera, Delhi-DPCC | 2 | 0.987 | 1.017 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 1.362 | 1.362 |
| IGI Airport (T3), Delhi - IITM | 2 | 9.068 | 9.081 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 5.948 | 6.012 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 1.581 | 1.616 |
| IIT Delhi, Delhi - IITM | 2 | 5.674 | 6.161 |
| IMD Lodhi Road, Delhi - IITM | 2 | 3.705 | 3.705 |
| ITO, Delhi - CPCB | 2 | 2.048 | 2.049 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 4.5 | 4.534 |
| JNU, Delhi - DPCC | 2 | 19.939 | 20.25 |
| Jahangirpuri, Delhi - DPCC | 2 | 10.563 | 10.744 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 7.576 | 7.954 |
| Jharoda Kalan, Delhi-DPCC | 2 | 10.791 | 10.839 |
| Karala, Delhi-DPCC | 2 | 1.199 | 1.199 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 6.027 | 7.586 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 2.954 | 3.306 |
| Lodhi Road, Delhi - IITM | 2 | 5.431 | 5.452 |
| Loni, Ghaziabad - UPPCB | 2 | 10.632 | 11.09 |
| Maidan Garhi, Delhi-DPCC | 2 | 6.529 | 6.53 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 13.361 | 13.802 |
| Mandir Marg, Delhi - DPCC | 2 | 9.58 | 9.722 |
| Mundka, Delhi - DPCC | 2 | 8.4 | 8.656 |
| NIH Narela, Delhi - DPCC | 2 | 2.0 | 2.212 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 3.939 | 3.976 |
| NSIT Dwarka, Delhi - CPCB | 2 | 8.231 | 8.231 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 4.43 | 4.861 |
| Najafgarh, Delhi - DPCC | 2 | 7.094 | 7.346 |
| Nangloi, Delhi-DPCC | 2 | 2.492 | 2.532 |
| Narela, Delhi - DPCC | 2 | 11.971 | 12.015 |
| Nehru Nagar, Delhi - DPCC | 2 | 4.22 | 4.366 |
| New Industrial Town, Faridabad - HSPCB | 2 | 3.176 | 3.216 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 9.063 | 9.181 |
| North Campus, DU, Delhi - IITM | 2 | 16.022 | 16.141 |
| Okhla Phase-2, Delhi - DPCC | 2 | 9.593 | 9.781 |
| Patparganj, Delhi - DPCC | 2 | 9.095 | 9.548 |
| Punjabi Bagh, Delhi - DPCC | 2 | 39.471 | 39.611 |
| Pusa, Delhi - DPCC | 2 | 2.491 | 3.065 |
| Pusa, Delhi - IITM | 2 | 7.498 | 7.508 |
| R K Puram, Delhi - DPCC | 2 | 7.41 | 7.816 |
| Rauni, Greater Noida-UPPCB | 2 | 11.386 | 11.386 |
| Rohini, Delhi - DPCC | 2 | 9.127 | 9.132 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 4.519 | 4.547 |
| Sector 11, Faridabad - HSPCB | 2 | 2.856 | 3.023 |
| Sector 30, Faridabad - HSPCB | 2 | 1.491 | 1.491 |
| Sector-1, Noida - UPPCB | 2 | 2.16 | 2.381 |
| Sector-110, Noida-UPPCB | 2 | 2.878 | 2.917 |
| Sector-116, Noida - UPPCB | 2 | 1.587 | 1.73 |
| Sector-125, Noida - UPPCB | 2 | 2.585 | 2.633 |
| Sector-143, Noida-UPPCB | 2 | 5.09 | 5.09 |
| Sector-150, Noida-UPPCB | 2 | 5.538 | 5.538 |
| Sector-39, Noida-UPPCB | 2 | 1.176 | 1.28 |
| Sector-51, Gurugram - HSPCB | 2 | 11.459 | 11.466 |
| Sector-62, Noida - IITM | 2 | 14.417 | 14.634 |
| Shadipur, Delhi - CPCB | 2 | 6.356 | 6.374 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 0.825 | 0.847 |
| Sirifort, Delhi - CPCB | 2 | 2.363 | 2.606 |
| Sonia Vihar, Delhi - DPCC | 2 | 2.481 | 3.319 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 24.686 | 29.431 |
| Talkatora Garden, Delhi - DPCC | 2 | 12.939 | 13.03 |
| Teri Gram, Gurugram - HSPCB | 2 | 2.335 | 2.387 |
| Tikri Kalan, Delhi-DPCC | 2 | 17.917 | 17.945 |
| Uttam Nagar, Delhi-DPCC | 2 | 2.757 | 2.996 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 4.32 | 5.022 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 4.503 | 5.806 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 21.146 | 21.165 |
| Vivek Vihar, Delhi - DPCC | 2 | 8.583 | 8.591 |
| Wave City, Ghaziabad - UPPCB | 2 | 1.16 | 1.533 |
| Wazirpur, Delhi - DPCC | 2 | 8.46 | 8.523 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

