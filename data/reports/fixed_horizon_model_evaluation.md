# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1246 (train: 979, test: 267)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 267 | 5.205 | 11.084 |
| persistence | 267 | 7.206 | 12.374 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 73.3964 | 1.1734 |
| forecast_wind_direction_10m | 0.0018 | 0.0068 |
| forecast_wind_speed_10m | 0.0017 | 0.0041 |
| forecast_surface_pressure | 0.001 | 0.0012 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_precipitation | 0.0 | 0.0 |
| forecast_cloud_cover | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 9.529 | 11.696 |
| Anand Vihar, Delhi - DPCC | 3 | 3.538 | 3.84 |
| Ashok Vihar, Delhi - DPCC | 3 | 3.055 | 3.715 |
| Aya Nagar, Delhi - IITM | 3 | 3.035 | 4.066 |
| Badarpur, Delhi-DPCC | 3 | 4.012 | 4.212 |
| Bawana, Delhi - DPCC | 3 | 4.681 | 4.87 |
| Burari Crossing, Delhi - IITM | 3 | 3.757 | 4.447 |
| Burari, Delhi-DPCC | 3 | 1.981 | 2.101 |
| CRRI Mathura Road, Delhi - IITM | 3 | 7.729 | 7.743 |
| Cantonment Area, Delhi - DPCC | 3 | 7.285 | 7.486 |
| Chandni Chowk, Delhi - IITM | 3 | 4.387 | 5.237 |
| Chhawla, Delhi-DPCC | 3 | 4.104 | 4.279 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 6.842 | 6.955 |
| DTU, Delhi - CPCB | 3 | 3.725 | 3.88 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 1.979 | 2.232 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 1 | 1.3 | 1.3 |
| Duhai, Ghaziabad-UPPCB | 3 | 0.933 | 1.181 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 3.887 | 4.398 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 0.967 | 1.111 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 1.431 | 1.664 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 1.189 | 1.406 |
| Ghoga, Delhi-DPCC | 3 | 3.336 | 4.689 |
| Ghummanhera, Delhi-DPCC | 3 | 5.532 | 7.285 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 2.648 | 2.958 |
| IGI Airport (T3), Delhi - IITM | 3 | 2.147 | 2.269 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 3.691 | 4.95 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1.52 | 1.776 |
| IIT Delhi, Delhi - IITM | 3 | 5.91 | 6.397 |
| IMD Lodhi Road, Delhi - IITM | 3 | 0.781 | 0.909 |
| ITO, Delhi - CPCB | 3 | 72.317 | 88.097 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 1.131 | 1.293 |
| JNU, Delhi - DPCC | 3 | 6.92 | 8.488 |
| Jahangirpuri, Delhi - DPCC | 3 | 16.199 | 16.687 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 4.672 | 4.797 |
| Jharoda Kalan, Delhi-DPCC | 3 | 6.252 | 6.271 |
| Karala, Delhi-DPCC | 3 | 1.491 | 1.6 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 11.99 | 12.676 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 0.599 | 0.701 |
| Lodhi Road, Delhi - IITM | 3 | 0.965 | 1.177 |
| Loni, Ghaziabad - UPPCB | 3 | 2.796 | 2.985 |
| Maidan Garhi, Delhi-DPCC | 3 | 2.292 | 2.651 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 14.319 | 16.612 |
| Mandir Marg, Delhi - DPCC | 3 | 5.295 | 5.628 |
| Mundka, Delhi - DPCC | 3 | 8.456 | 8.706 |
| NIH Narela, Delhi - DPCC | 3 | 5.326 | 5.637 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 2.531 | 2.741 |
| NSIT Dwarka, Delhi - CPCB | 3 | 5.709 | 5.776 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 3.073 | 4.248 |
| Najafgarh, Delhi - DPCC | 3 | 7.885 | 8.817 |
| Nangloi, Delhi-DPCC | 3 | 0.781 | 0.897 |
| Narela, Delhi - DPCC | 3 | 4.13 | 4.587 |
| Nehru Nagar, Delhi - DPCC | 3 | 6.114 | 6.148 |
| New Industrial Town, Faridabad - HSPCB | 3 | 2.475 | 2.476 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 15.533 | 15.956 |
| North Campus, DU, Delhi - IITM | 3 | 10.633 | 12.933 |
| Okhla Phase-2, Delhi - DPCC | 3 | 7.37 | 7.497 |
| Patparganj, Delhi - DPCC | 3 | 5.015 | 5.029 |
| Punjabi Bagh, Delhi - DPCC | 3 | 8.092 | 8.214 |
| Pusa, Delhi - DPCC | 3 | 7.472 | 7.495 |
| Pusa, Delhi - IITM | 3 | 2.938 | 3.522 |
| R K Puram, Delhi - DPCC | 3 | 6.717 | 6.925 |
| Rauni, Greater Noida-UPPCB | 1 | 0.184 | 0.184 |
| Rohini, Delhi - DPCC | 3 | 5.077 | 5.693 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 0.726 | 0.819 |
| Sector 11, Faridabad - HSPCB | 3 | 2.669 | 2.861 |
| Sector 30, Faridabad - HSPCB | 3 | 1.658 | 1.817 |
| Sector-1, Noida - UPPCB | 3 | 1.41 | 1.48 |
| Sector-110, Noida-UPPCB | 3 | 0.823 | 0.995 |
| Sector-116, Noida - UPPCB | 3 | 2.478 | 2.629 |
| Sector-125, Noida - UPPCB | 3 | 0.582 | 0.811 |
| Sector-143, Noida-UPPCB | 3 | 4.572 | 4.611 |
| Sector-150, Noida-UPPCB | 3 | 5.354 | 5.363 |
| Sector-39, Noida-UPPCB | 3 | 2.735 | 2.782 |
| Sector-51, Gurugram - HSPCB | 3 | 9.7 | 9.736 |
| Sector-62, Noida - IITM | 3 | 6.535 | 7.326 |
| Shadipur, Delhi - CPCB | 3 | 0.845 | 1.006 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 0.419 | 0.525 |
| Sirifort, Delhi - CPCB | 3 | 5.988 | 6.037 |
| Sonia Vihar, Delhi - DPCC | 3 | 3.759 | 3.856 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 2.22 | 2.857 |
| Talkatora Garden, Delhi - DPCC | 3 | 7.24 | 7.431 |
| Teri Gram, Gurugram - HSPCB | 3 | 1.726 | 1.782 |
| Tikri Kalan, Delhi-DPCC | 3 | 7.088 | 8.501 |
| Uttam Nagar, Delhi-DPCC | 3 | 1.284 | 1.694 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 5.642 | 5.694 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 2.121 | 2.778 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 1 | 3.093 | 3.093 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 7.357 | 7.556 |
| Vivek Vihar, Delhi - DPCC | 3 | 5.089 | 5.264 |
| Wave City, Ghaziabad - UPPCB | 3 | 3.124 | 3.173 |
| Wazirpur, Delhi - DPCC | 3 | 2.38 | 3.796 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1154 (train: 801, test: 264)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 264 | 7.229 | 14.054 |
| persistence | 264 | 11.061 | 17.034 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 72.3786 | 3.1526 |
| forecast_wind_speed_10m | 0.0168 | 0.0129 |
| origin_observation_age_minutes | 0.0072 | 0.0142 |
| forecast_dew_point_2m | 0.0048 | 0.0034 |
| forecast_lead_minutes | 0.0 | 0.0 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 1.365 | 1.516 |
| Anand Vihar, Delhi - DPCC | 3 | 5.435 | 5.875 |
| Ashok Vihar, Delhi - DPCC | 3 | 10.031 | 10.232 |
| Aya Nagar, Delhi - IITM | 3 | 5.916 | 6.124 |
| Badarpur, Delhi-DPCC | 3 | 2.818 | 3.491 |
| Bawana, Delhi - DPCC | 3 | 6.627 | 7.119 |
| Burari Crossing, Delhi - IITM | 3 | 3.145 | 3.925 |
| Burari, Delhi-DPCC | 3 | 1.373 | 1.491 |
| CRRI Mathura Road, Delhi - IITM | 3 | 6.134 | 6.449 |
| Cantonment Area, Delhi - DPCC | 3 | 10.485 | 10.652 |
| Chandni Chowk, Delhi - IITM | 3 | 10.94 | 11.218 |
| Chhawla, Delhi-DPCC | 3 | 1.842 | 2.049 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 10.977 | 11.36 |
| DTU, Delhi - CPCB | 3 | 6.44 | 7.144 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 3.002 | 3.104 |
| Duhai, Ghaziabad-UPPCB | 3 | 1.634 | 1.816 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 1.364 | 1.924 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 1.351 | 1.533 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 0.957 | 1.23 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 2.056 | 2.34 |
| Ghoga, Delhi-DPCC | 3 | 3.056 | 3.521 |
| Ghummanhera, Delhi-DPCC | 3 | 6.0 | 7.712 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 4.411 | 4.445 |
| IGI Airport (T3), Delhi - IITM | 3 | 1.845 | 2.304 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 3.665 | 4.404 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1.394 | 1.405 |
| IIT Delhi, Delhi - IITM | 3 | 7.423 | 7.54 |
| IMD Lodhi Road, Delhi - IITM | 3 | 1.68 | 1.92 |
| ITO, Delhi - CPCB | 3 | 108.627 | 108.636 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 2.623 | 3.055 |
| JNU, Delhi - DPCC | 3 | 14.804 | 14.852 |
| Jahangirpuri, Delhi - DPCC | 3 | 17.709 | 17.91 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 4.033 | 4.566 |
| Jharoda Kalan, Delhi-DPCC | 3 | 7.488 | 8.579 |
| Karala, Delhi-DPCC | 3 | 5.509 | 5.534 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 18.759 | 18.825 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 3.653 | 3.788 |
| Lodhi Road, Delhi - IITM | 3 | 1.592 | 1.902 |
| Loni, Ghaziabad - UPPCB | 3 | 6.744 | 6.845 |
| Maidan Garhi, Delhi-DPCC | 3 | 2.016 | 2.468 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 10.165 | 10.667 |
| Mandir Marg, Delhi - DPCC | 3 | 3.774 | 4.528 |
| Mundka, Delhi - DPCC | 3 | 9.163 | 9.972 |
| NIH Narela, Delhi - DPCC | 3 | 3.2 | 3.444 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 1.893 | 1.912 |
| NSIT Dwarka, Delhi - CPCB | 3 | 9.965 | 10.0 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 4.485 | 4.938 |
| Najafgarh, Delhi - DPCC | 3 | 7.957 | 8.068 |
| Nangloi, Delhi-DPCC | 3 | 0.557 | 0.616 |
| Narela, Delhi - DPCC | 3 | 2.397 | 2.781 |
| Nehru Nagar, Delhi - DPCC | 3 | 10.178 | 10.422 |
| New Industrial Town, Faridabad - HSPCB | 3 | 3.64 | 3.834 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 16.375 | 16.586 |
| North Campus, DU, Delhi - IITM | 3 | 2.046 | 2.713 |
| Okhla Phase-2, Delhi - DPCC | 3 | 8.683 | 8.976 |
| Patparganj, Delhi - DPCC | 3 | 6.993 | 7.281 |
| Punjabi Bagh, Delhi - DPCC | 3 | 9.867 | 10.044 |
| Pusa, Delhi - DPCC | 3 | 8.15 | 8.806 |
| Pusa, Delhi - IITM | 3 | 3.373 | 3.381 |
| R K Puram, Delhi - DPCC | 3 | 7.581 | 7.772 |
| Rohini, Delhi - DPCC | 3 | 12.856 | 13.095 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 0.522 | 0.589 |
| Sector 11, Faridabad - HSPCB | 3 | 3.271 | 3.31 |
| Sector 30, Faridabad - HSPCB | 3 | 2.485 | 2.521 |
| Sector-1, Noida - UPPCB | 3 | 3.489 | 3.601 |
| Sector-110, Noida-UPPCB | 3 | 0.596 | 0.791 |
| Sector-116, Noida - UPPCB | 3 | 3.885 | 4.137 |
| Sector-125, Noida - UPPCB | 3 | 2.489 | 2.643 |
| Sector-143, Noida-UPPCB | 3 | 10.081 | 10.11 |
| Sector-150, Noida-UPPCB | 3 | 13.121 | 13.133 |
| Sector-39, Noida-UPPCB | 3 | 3.807 | 3.915 |
| Sector-51, Gurugram - HSPCB | 3 | 14.705 | 14.96 |
| Sector-62, Noida - IITM | 3 | 14.888 | 16.618 |
| Shadipur, Delhi - CPCB | 3 | 0.723 | 0.731 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 1.316 | 1.483 |
| Sirifort, Delhi - CPCB | 3 | 5.515 | 5.791 |
| Sonia Vihar, Delhi - DPCC | 3 | 3.516 | 3.816 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 1.599 | 1.676 |
| Talkatora Garden, Delhi - DPCC | 3 | 10.084 | 10.24 |
| Teri Gram, Gurugram - HSPCB | 3 | 6.704 | 6.8 |
| Tikri Kalan, Delhi-DPCC | 3 | 21.755 | 22.093 |
| Uttam Nagar, Delhi-DPCC | 3 | 1.521 | 1.639 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 10.879 | 10.881 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 2.632 | 2.993 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 17.392 | 17.43 |
| Vivek Vihar, Delhi - DPCC | 3 | 3.995 | 4.355 |
| Wave City, Ghaziabad - UPPCB | 3 | 4.489 | 4.576 |
| Wazirpur, Delhi - DPCC | 3 | 10.471 | 11.358 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

