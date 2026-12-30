# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1426 (train: 1068, test: 358)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 358 | 4.124 | 7.324 |
| persistence | 358 | 5.377 | 8.696 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 74.2359 | 3.1944 |
| forecast_dew_point_2m | 0.0343 | 0.0207 |
| forecast_boundary_layer_height | 0.0013 | 0.0185 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |
| forecast_cloud_cover | -0.0 | 0.0 |
| forecast_shortwave_radiation | -0.0 | 0.0 |
| origin_observation_age_minutes | -0.0032 | 0.0106 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 5.904 | 10.148 |
| Anand Vihar, Delhi - DPCC | 4 | 3.387 | 4.703 |
| Ashok Vihar, Delhi - DPCC | 4 | 3.519 | 3.799 |
| Aya Nagar, Delhi - IITM | 4 | 8.041 | 9.077 |
| Badarpur, Delhi-DPCC | 4 | 2.288 | 2.505 |
| Bawana, Delhi - DPCC | 4 | 1.07 | 1.158 |
| Burari Crossing, Delhi - IITM | 4 | 3.283 | 4.139 |
| Burari, Delhi-DPCC | 4 | 6.01 | 9.791 |
| CRRI Mathura Road, Delhi - IITM | 4 | 6.338 | 6.902 |
| Cantonment Area, Delhi - DPCC | 4 | 6.902 | 7.412 |
| Chandni Chowk, Delhi - IITM | 4 | 3.687 | 3.716 |
| Chhawla, Delhi-DPCC | 4 | 1.621 | 1.707 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 4.872 | 5.039 |
| DTU, Delhi - CPCB | 4 | 4.115 | 4.742 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 1.042 | 1.194 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 3 | 1.014 | 1.018 |
| Duhai, Ghaziabad-UPPCB | 4 | 1.745 | 1.799 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 2.719 | 3.007 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 1.031 | 1.185 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 1.505 | 1.795 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 0.907 | 1.114 |
| Ghoga, Delhi-DPCC | 4 | 3.855 | 4.703 |
| Ghummanhera, Delhi-DPCC | 4 | 8.364 | 9.346 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 2.052 | 2.114 |
| IGI Airport (T3), Delhi - IITM | 4 | 2.898 | 3.205 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 2.016 | 2.493 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 1.346 | 1.708 |
| IIT Delhi, Delhi - IITM | 4 | 4.764 | 5.821 |
| IMD Lodhi Road, Delhi - IITM | 4 | 1.291 | 1.576 |
| ITO, Delhi - CPCB | 4 | 23.923 | 44.95 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 2.355 | 3.113 |
| JNU, Delhi - DPCC | 4 | 5.752 | 6.843 |
| Jahangirpuri, Delhi - DPCC | 4 | 16.476 | 17.107 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 2.951 | 3.619 |
| Jharoda Kalan, Delhi-DPCC | 4 | 6.164 | 6.194 |
| Karala, Delhi-DPCC | 4 | 0.89 | 0.933 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 6.889 | 7.862 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 0.453 | 0.633 |
| Lodhi Road, Delhi - IITM | 4 | 1.756 | 1.806 |
| Loni, Ghaziabad - UPPCB | 4 | 2.623 | 3.606 |
| Maidan Garhi, Delhi-DPCC | 4 | 1.13 | 1.224 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 10.11 | 14.166 |
| Mandir Marg, Delhi - DPCC | 4 | 4.492 | 4.78 |
| Mundka, Delhi - DPCC | 4 | 1.97 | 2.008 |
| NIH Narela, Delhi - DPCC | 4 | 3.187 | 3.255 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 3.679 | 3.987 |
| NSIT Dwarka, Delhi - CPCB | 4 | 6.189 | 6.523 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 8.446 | 8.94 |
| Najafgarh, Delhi - DPCC | 4 | 10.692 | 11.136 |
| Nangloi, Delhi-DPCC | 4 | 1.647 | 2.138 |
| Narela, Delhi - DPCC | 4 | 2.952 | 3.447 |
| Nehru Nagar, Delhi - DPCC | 4 | 2.145 | 2.454 |
| New Industrial Town, Faridabad - HSPCB | 4 | 2.17 | 2.428 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 16.476 | 17.364 |
| North Campus, DU, Delhi - IITM | 4 | 7.615 | 11.423 |
| Okhla Phase-2, Delhi - DPCC | 4 | 4.793 | 5.154 |
| Patparganj, Delhi - DPCC | 4 | 3.755 | 4.15 |
| Punjabi Bagh, Delhi - DPCC | 4 | 5.445 | 6.143 |
| Pusa, Delhi - DPCC | 4 | 3.252 | 3.46 |
| Pusa, Delhi - IITM | 4 | 1.902 | 2.198 |
| R K Puram, Delhi - DPCC | 4 | 3.913 | 4.112 |
| Rohini, Delhi - DPCC | 4 | 5.009 | 5.382 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 1.076 | 1.433 |
| Sector 11, Faridabad - HSPCB | 4 | 1.48 | 1.577 |
| Sector 30, Faridabad - HSPCB | 4 | 1.274 | 1.717 |
| Sector-1, Noida - UPPCB | 4 | 1.622 | 1.767 |
| Sector-110, Noida-UPPCB | 4 | 1.223 | 1.329 |
| Sector-116, Noida - UPPCB | 4 | 3.348 | 3.44 |
| Sector-125, Noida - UPPCB | 4 | 1.085 | 1.287 |
| Sector-143, Noida-UPPCB | 4 | 4.011 | 4.095 |
| Sector-150, Noida-UPPCB | 4 | 4.239 | 4.252 |
| Sector-39, Noida-UPPCB | 4 | 2.697 | 2.703 |
| Sector-51, Gurugram - HSPCB | 4 | 7.986 | 8.235 |
| Sector-62, Noida - IITM | 4 | 6.412 | 7.546 |
| Shadipur, Delhi - CPCB | 4 | 1.229 | 1.344 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 0.402 | 0.519 |
| Sirifort, Delhi - CPCB | 4 | 2.205 | 2.478 |
| Sonia Vihar, Delhi - DPCC | 4 | 2.744 | 3.206 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 2.797 | 3.185 |
| Talkatora Garden, Delhi - DPCC | 4 | 5.48 | 6.506 |
| Teri Gram, Gurugram - HSPCB | 4 | 2.878 | 2.926 |
| Tikri Kalan, Delhi-DPCC | 4 | 6.806 | 7.913 |
| Uttam Nagar, Delhi-DPCC | 4 | 1.617 | 1.772 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 8.255 | 8.373 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 1.334 | 1.455 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 3 | 2.749 | 2.786 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 4.767 | 4.874 |
| Vivek Vihar, Delhi - DPCC | 4 | 3.393 | 3.796 |
| Wave City, Ghaziabad - UPPCB | 4 | 3.044 | 3.195 |
| Wazirpur, Delhi - DPCC | 4 | 5.141 | 5.413 |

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
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_wind_direction_10m | 0.0 | 0.0 |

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

