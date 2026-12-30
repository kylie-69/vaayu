# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1516 (train: 1156, test: 360)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 360 | 3.857 | 5.531 |
| persistence | 360 | 4.128 | 5.251 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 76.8963 | 1.6467 |
| forecast_temperature_2m | 0.0192 | 0.0212 |
| forecast_wind_speed_10m | 0.0122 | 0.0119 |
| forecast_boundary_layer_height | 0.0039 | 0.0237 |
| forecast_dew_point_2m | 0.0004 | 0.0031 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |
| forecast_cloud_cover | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 6.237 | 10.425 |
| Anand Vihar, Delhi - DPCC | 4 | 6.465 | 9.247 |
| Ashok Vihar, Delhi - DPCC | 4 | 3.565 | 3.759 |
| Aya Nagar, Delhi - IITM | 4 | 11.427 | 11.563 |
| Badarpur, Delhi-DPCC | 4 | 1.761 | 1.987 |
| Bawana, Delhi - DPCC | 4 | 1.09 | 1.142 |
| Burari Crossing, Delhi - IITM | 4 | 2.852 | 4.259 |
| Burari, Delhi-DPCC | 4 | 1.252 | 1.571 |
| CRRI Mathura Road, Delhi - IITM | 4 | 5.96 | 6.45 |
| Cantonment Area, Delhi - DPCC | 4 | 4.639 | 5.083 |
| Chandni Chowk, Delhi - IITM | 4 | 2.587 | 2.611 |
| Chhawla, Delhi-DPCC | 4 | 1.806 | 1.807 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 4.196 | 4.383 |
| DTU, Delhi - CPCB | 4 | 3.909 | 4.45 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 0.899 | 1.116 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 4 | 0.767 | 0.857 |
| Duhai, Ghaziabad-UPPCB | 4 | 1.601 | 1.827 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 2.8 | 3.137 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 0.676 | 0.78 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 1.839 | 1.935 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 0.4 | 0.422 |
| Ghoga, Delhi-DPCC | 4 | 3.848 | 4.447 |
| Ghummanhera, Delhi-DPCC | 4 | 8.172 | 8.644 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 1.313 | 1.54 |
| IGI Airport (T3), Delhi - IITM | 4 | 3.113 | 3.304 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 4.084 | 5.228 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 1.962 | 2.1 |
| IIT Delhi, Delhi - IITM | 4 | 4.703 | 5.504 |
| IMD Lodhi Road, Delhi - IITM | 4 | 1.87 | 1.949 |
| ITO, Delhi - CPCB | 4 | 2.267 | 2.43 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 3.802 | 5.137 |
| JNU, Delhi - DPCC | 4 | 5.14 | 5.569 |
| Jahangirpuri, Delhi - DPCC | 4 | 16.389 | 16.447 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 4.324 | 4.694 |
| Jharoda Kalan, Delhi-DPCC | 4 | 5.874 | 5.889 |
| Karala, Delhi-DPCC | 4 | 1.254 | 1.282 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 4.597 | 4.875 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 0.588 | 0.715 |
| Lodhi Road, Delhi - IITM | 4 | 1.851 | 1.906 |
| Loni, Ghaziabad - UPPCB | 4 | 2.139 | 3.192 |
| Maidan Garhi, Delhi-DPCC | 4 | 1.115 | 1.182 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 9.514 | 14.177 |
| Mandir Marg, Delhi - DPCC | 4 | 4.135 | 4.409 |
| Mundka, Delhi - DPCC | 4 | 2.262 | 2.298 |
| NIH Narela, Delhi - DPCC | 4 | 2.782 | 2.904 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 4.128 | 4.327 |
| NSIT Dwarka, Delhi - CPCB | 4 | 5.746 | 5.862 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 10.029 | 10.064 |
| Najafgarh, Delhi - DPCC | 4 | 11.708 | 11.895 |
| Nangloi, Delhi-DPCC | 4 | 1.764 | 1.996 |
| Narela, Delhi - DPCC | 4 | 2.826 | 3.174 |
| Nehru Nagar, Delhi - DPCC | 4 | 0.924 | 1.287 |
| New Industrial Town, Faridabad - HSPCB | 4 | 2.3 | 2.449 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 16.889 | 17.035 |
| North Campus, DU, Delhi - IITM | 4 | 7.73 | 11.65 |
| Okhla Phase-2, Delhi - DPCC | 4 | 3.618 | 4.419 |
| Patparganj, Delhi - DPCC | 4 | 2.791 | 3.468 |
| Punjabi Bagh, Delhi - DPCC | 4 | 4.897 | 5.425 |
| Pusa, Delhi - DPCC | 4 | 1.899 | 1.956 |
| Pusa, Delhi - IITM | 4 | 1.755 | 2.177 |
| R K Puram, Delhi - DPCC | 4 | 2.944 | 3.194 |
| Rohini, Delhi - DPCC | 4 | 4.667 | 5.069 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 1.518 | 1.73 |
| Sector 11, Faridabad - HSPCB | 4 | 0.907 | 1.234 |
| Sector 30, Faridabad - HSPCB | 4 | 1.874 | 2.133 |
| Sector-1, Noida - UPPCB | 4 | 1.651 | 1.756 |
| Sector-110, Noida-UPPCB | 4 | 1.227 | 1.319 |
| Sector-116, Noida - UPPCB | 4 | 2.996 | 3.163 |
| Sector-125, Noida - UPPCB | 4 | 1.249 | 1.337 |
| Sector-143, Noida-UPPCB | 4 | 4.132 | 4.203 |
| Sector-150, Noida-UPPCB | 4 | 4.064 | 4.068 |
| Sector-39, Noida-UPPCB | 4 | 2.269 | 2.381 |
| Sector-51, Gurugram - HSPCB | 4 | 6.629 | 7.497 |
| Sector-62, Noida - IITM | 4 | 6.736 | 7.501 |
| Shadipur, Delhi - CPCB | 4 | 1.4 | 1.618 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 0.556 | 0.675 |
| Sirifort, Delhi - CPCB | 4 | 1.97 | 2.228 |
| Sonia Vihar, Delhi - DPCC | 4 | 4.561 | 4.971 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 4.385 | 4.565 |
| Talkatora Garden, Delhi - DPCC | 4 | 3.522 | 4.156 |
| Teri Gram, Gurugram - HSPCB | 4 | 2.878 | 2.942 |
| Tikri Kalan, Delhi-DPCC | 4 | 8.47 | 9.871 |
| Uttam Nagar, Delhi-DPCC | 4 | 1.482 | 1.766 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 9.546 | 9.694 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 1.411 | 1.43 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 4 | 2.265 | 2.4 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 4.74 | 5.072 |
| Vivek Vihar, Delhi - DPCC | 4 | 4.688 | 5.016 |
| Wave City, Ghaziabad - UPPCB | 4 | 3.813 | 4.007 |
| Wazirpur, Delhi - DPCC | 4 | 5.728 | 5.815 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1244 (train: 801, test: 266)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 266 | 7.873 | 13.57 |
| persistence | 266 | 10.496 | 15.355 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 71.5708 | 3.4006 |
| forecast_temperature_2m | 0.0628 | 0.0293 |
| forecast_relative_humidity_2m | 0.0586 | 0.0233 |
| forecast_dew_point_2m | 0.0451 | 0.0234 |
| forecast_boundary_layer_height | 0.0385 | 0.0256 |
| forecast_surface_pressure | 0.0262 | 0.01 |
| forecast_wind_speed_10m | 0.0163 | 0.0061 |
| forecast_lead_minutes | 0.0097 | 0.0184 |
| origin_observation_age_minutes | 0.0016 | 0.0064 |
| weather_grid_latitude | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 12.287 | 19.937 |
| Anand Vihar, Delhi - DPCC | 3 | 6.519 | 6.588 |
| Ashok Vihar, Delhi - DPCC | 3 | 7.395 | 8.57 |
| Aya Nagar, Delhi - IITM | 3 | 8.786 | 9.544 |
| Badarpur, Delhi-DPCC | 3 | 5.185 | 5.416 |
| Bawana, Delhi - DPCC | 3 | 6.729 | 7.172 |
| Burari Crossing, Delhi - IITM | 3 | 7.628 | 9.662 |
| Burari, Delhi-DPCC | 3 | 0.924 | 0.936 |
| CRRI Mathura Road, Delhi - IITM | 3 | 11.054 | 12.232 |
| Cantonment Area, Delhi - DPCC | 3 | 12.659 | 12.877 |
| Chandni Chowk, Delhi - IITM | 3 | 9.31 | 10.111 |
| Chhawla, Delhi-DPCC | 3 | 2.04 | 2.193 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 8.889 | 10.398 |
| DTU, Delhi - CPCB | 3 | 8.159 | 8.342 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 2.94 | 3.045 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 1 | 6.972 | 6.972 |
| Duhai, Ghaziabad-UPPCB | 3 | 1.271 | 1.351 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 1.741 | 2.148 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 1.055 | 1.108 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 1.198 | 1.627 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 2.779 | 3.002 |
| Ghoga, Delhi-DPCC | 3 | 5.022 | 6.661 |
| Ghummanhera, Delhi-DPCC | 3 | 11.609 | 13.241 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 3.374 | 3.827 |
| IGI Airport (T3), Delhi - IITM | 3 | 2.651 | 3.256 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 5.231 | 5.33 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1.804 | 1.866 |
| IIT Delhi, Delhi - IITM | 3 | 9.259 | 9.368 |
| IMD Lodhi Road, Delhi - IITM | 3 | 2.113 | 2.2 |
| ITO, Delhi - CPCB | 3 | 73.654 | 89.437 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 3.52 | 4.501 |
| JNU, Delhi - DPCC | 3 | 12.544 | 13.129 |
| Jahangirpuri, Delhi - DPCC | 3 | 22.792 | 23.281 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 7.203 | 7.588 |
| Jharoda Kalan, Delhi-DPCC | 3 | 9.755 | 10.568 |
| Karala, Delhi-DPCC | 3 | 4.344 | 4.486 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 16.032 | 16.873 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 2.539 | 2.691 |
| Lodhi Road, Delhi - IITM | 3 | 0.773 | 0.905 |
| Loni, Ghaziabad - UPPCB | 3 | 4.676 | 5.082 |
| Maidan Garhi, Delhi-DPCC | 3 | 2.758 | 2.785 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 20.79 | 25.591 |
| Mandir Marg, Delhi - DPCC | 3 | 6.908 | 7.254 |
| Mundka, Delhi - DPCC | 3 | 8.877 | 9.807 |
| NIH Narela, Delhi - DPCC | 3 | 7.122 | 8.547 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 1.827 | 1.863 |
| NSIT Dwarka, Delhi - CPCB | 3 | 11.799 | 11.955 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 8.069 | 8.766 |
| Najafgarh, Delhi - DPCC | 3 | 11.675 | 12.456 |
| Nangloi, Delhi-DPCC | 3 | 0.78 | 0.818 |
| Narela, Delhi - DPCC | 3 | 6.78 | 8.362 |
| Nehru Nagar, Delhi - DPCC | 3 | 8.041 | 9.514 |
| New Industrial Town, Faridabad - HSPCB | 3 | 3.984 | 4.056 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 22.125 | 22.92 |
| North Campus, DU, Delhi - IITM | 3 | 14.374 | 23.921 |
| Okhla Phase-2, Delhi - DPCC | 3 | 9.473 | 9.544 |
| Patparganj, Delhi - DPCC | 3 | 7.997 | 8.117 |
| Punjabi Bagh, Delhi - DPCC | 3 | 9.538 | 9.795 |
| Pusa, Delhi - DPCC | 3 | 9.772 | 9.83 |
| Pusa, Delhi - IITM | 3 | 2.368 | 2.881 |
| R K Puram, Delhi - DPCC | 3 | 9.407 | 9.666 |
| Rohini, Delhi - DPCC | 3 | 10.977 | 12.082 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 1.515 | 2.259 |
| Sector 11, Faridabad - HSPCB | 3 | 2.715 | 2.983 |
| Sector 30, Faridabad - HSPCB | 3 | 2.355 | 2.425 |
| Sector-1, Noida - UPPCB | 3 | 3.921 | 3.947 |
| Sector-110, Noida-UPPCB | 3 | 1.121 | 1.349 |
| Sector-116, Noida - UPPCB | 3 | 5.617 | 5.871 |
| Sector-125, Noida - UPPCB | 3 | 2.587 | 2.699 |
| Sector-143, Noida-UPPCB | 3 | 7.907 | 8.261 |
| Sector-150, Noida-UPPCB | 3 | 11.414 | 11.564 |
| Sector-39, Noida-UPPCB | 3 | 3.76 | 3.878 |
| Sector-51, Gurugram - HSPCB | 3 | 14.722 | 14.975 |
| Sector-62, Noida - IITM | 3 | 11.117 | 13.414 |
| Shadipur, Delhi - CPCB | 3 | 0.991 | 1.037 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 1.216 | 1.348 |
| Sirifort, Delhi - CPCB | 3 | 11.207 | 12.946 |
| Sonia Vihar, Delhi - DPCC | 3 | 8.335 | 10.035 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 3.722 | 4.569 |
| Talkatora Garden, Delhi - DPCC | 3 | 10.45 | 10.548 |
| Teri Gram, Gurugram - HSPCB | 3 | 5.738 | 5.759 |
| Tikri Kalan, Delhi-DPCC | 3 | 16.389 | 19.828 |
| Uttam Nagar, Delhi-DPCC | 3 | 2.306 | 2.756 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 12.459 | 12.679 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 2.78 | 3.037 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 1 | 3.351 | 3.351 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 14.211 | 14.63 |
| Vivek Vihar, Delhi - DPCC | 3 | 8.354 | 9.479 |
| Wave City, Ghaziabad - UPPCB | 3 | 6.592 | 6.961 |
| Wazirpur, Delhi - DPCC | 3 | 8.265 | 9.635 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

