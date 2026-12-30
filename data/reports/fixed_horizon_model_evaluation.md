# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 1156 (train: 890, test: 266)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 266 | 4.636 | 10.769 |
| persistence | 266 | 6.778 | 12.147 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 71.7725 | 3.267 |
| origin_observation_age_minutes | 0.0256 | 0.022 |
| forecast_dew_point_2m | 0.0174 | 0.011 |
| forecast_lead_minutes | -0.0 | 0.0 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 3.028 | 3.67 |
| Anand Vihar, Delhi - DPCC | 3 | 3.556 | 3.699 |
| Ashok Vihar, Delhi - DPCC | 3 | 7.502 | 8.022 |
| Aya Nagar, Delhi - IITM | 3 | 1.48 | 1.505 |
| Badarpur, Delhi-DPCC | 3 | 4.404 | 4.523 |
| Bawana, Delhi - DPCC | 3 | 4.874 | 5.551 |
| Burari Crossing, Delhi - IITM | 3 | 4.56 | 5.424 |
| Burari, Delhi-DPCC | 3 | 1.48 | 1.969 |
| CRRI Mathura Road, Delhi - IITM | 3 | 5.932 | 6.835 |
| Cantonment Area, Delhi - DPCC | 3 | 5.265 | 6.417 |
| Chandni Chowk, Delhi - IITM | 3 | 2.794 | 4.343 |
| Chhawla, Delhi-DPCC | 3 | 5.87 | 5.945 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 6.671 | 6.801 |
| DTU, Delhi - CPCB | 3 | 2.468 | 2.719 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 2.142 | 2.556 |
| Duhai, Ghaziabad-UPPCB | 3 | 0.299 | 0.432 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 3.732 | 4.134 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 1.534 | 1.723 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 1.359 | 1.545 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 0.998 | 1.366 |
| Ghoga, Delhi-DPCC | 3 | 5.115 | 7.251 |
| Ghummanhera, Delhi-DPCC | 3 | 1.293 | 1.764 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 3.431 | 3.601 |
| IGI Airport (T3), Delhi - IITM | 3 | 1.613 | 1.756 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 1.678 | 1.866 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1.246 | 1.437 |
| IIT Delhi, Delhi - IITM | 3 | 5.837 | 6.447 |
| IMD Lodhi Road, Delhi - IITM | 3 | 1.117 | 1.373 |
| ITO, Delhi - CPCB | 3 | 73.085 | 89.056 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 1.828 | 2.15 |
| JNU, Delhi - DPCC | 3 | 9.322 | 9.477 |
| Jahangirpuri, Delhi - DPCC | 3 | 12.65 | 13.609 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 2.907 | 3.302 |
| Jharoda Kalan, Delhi-DPCC | 3 | 4.549 | 5.064 |
| Karala, Delhi-DPCC | 3 | 1.498 | 1.51 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 10.563 | 12.148 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 0.943 | 0.945 |
| Lodhi Road, Delhi - IITM | 3 | 0.874 | 1.111 |
| Loni, Ghaziabad - UPPCB | 3 | 4.031 | 4.083 |
| Maidan Garhi, Delhi-DPCC | 3 | 2.984 | 3.127 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 6.39 | 7.018 |
| Mandir Marg, Delhi - DPCC | 3 | 2.322 | 2.782 |
| Mundka, Delhi - DPCC | 3 | 6.698 | 7.851 |
| NIH Narela, Delhi - DPCC | 3 | 6.142 | 6.273 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 1.864 | 1.95 |
| NSIT Dwarka, Delhi - CPCB | 3 | 5.532 | 5.788 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 1.925 | 2.268 |
| Najafgarh, Delhi - DPCC | 3 | 3.262 | 3.689 |
| Nangloi, Delhi-DPCC | 3 | 0.729 | 1.071 |
| Narela, Delhi - DPCC | 3 | 4.878 | 5.234 |
| Nehru Nagar, Delhi - DPCC | 3 | 6.373 | 7.665 |
| New Industrial Town, Faridabad - HSPCB | 3 | 1.857 | 2.124 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 12.317 | 13.176 |
| North Campus, DU, Delhi - IITM | 3 | 3.262 | 4.101 |
| Okhla Phase-2, Delhi - DPCC | 3 | 6.347 | 6.773 |
| Patparganj, Delhi - DPCC | 3 | 3.966 | 4.467 |
| Punjabi Bagh, Delhi - DPCC | 3 | 6.751 | 6.881 |
| Pusa, Delhi - DPCC | 3 | 5.529 | 6.075 |
| Pusa, Delhi - IITM | 3 | 3.199 | 3.761 |
| R K Puram, Delhi - DPCC | 3 | 5.518 | 6.239 |
| Rauni, Greater Noida-UPPCB | 2 | 0.512 | 0.709 |
| Rohini, Delhi - DPCC | 3 | 7.302 | 8.975 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 1.077 | 1.127 |
| Sector 11, Faridabad - HSPCB | 3 | 3.296 | 3.339 |
| Sector 30, Faridabad - HSPCB | 3 | 1.631 | 1.736 |
| Sector-1, Noida - UPPCB | 3 | 1.773 | 1.825 |
| Sector-110, Noida-UPPCB | 3 | 0.612 | 0.69 |
| Sector-116, Noida - UPPCB | 3 | 2.573 | 2.817 |
| Sector-125, Noida - UPPCB | 3 | 0.908 | 1.001 |
| Sector-143, Noida-UPPCB | 3 | 4.6 | 4.64 |
| Sector-150, Noida-UPPCB | 3 | 5.105 | 5.145 |
| Sector-39, Noida-UPPCB | 3 | 2.342 | 2.499 |
| Sector-51, Gurugram - HSPCB | 3 | 9.158 | 9.326 |
| Sector-62, Noida - IITM | 3 | 3.086 | 3.748 |
| Shadipur, Delhi - CPCB | 3 | 1.115 | 1.161 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 1.796 | 2.074 |
| Sirifort, Delhi - CPCB | 3 | 5.056 | 5.409 |
| Sonia Vihar, Delhi - DPCC | 3 | 2.94 | 3.52 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 2.358 | 3.171 |
| Talkatora Garden, Delhi - DPCC | 3 | 5.365 | 6.407 |
| Teri Gram, Gurugram - HSPCB | 3 | 1.088 | 1.219 |
| Tikri Kalan, Delhi-DPCC | 3 | 3.731 | 4.801 |
| Uttam Nagar, Delhi-DPCC | 3 | 0.605 | 0.722 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 8.163 | 8.962 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 2.005 | 3.013 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 7.992 | 8.194 |
| Vivek Vihar, Delhi - DPCC | 3 | 3.35 | 3.966 |
| Wave City, Ghaziabad - UPPCB | 3 | 2.906 | 3.182 |
| Wazirpur, Delhi - DPCC | 3 | 7.431 | 7.845 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1066 (train: 712, test: 265)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 265 | 7.613 | 14.351 |
| persistence | 265 | 10.675 | 16.603 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 71.8038 | 1.4894 |
| forecast_wind_direction_10m | 0.0253 | 0.0226 |
| forecast_wind_speed_10m | 0.0158 | 0.0099 |
| forecast_dew_point_2m | 0.0032 | 0.0028 |
| forecast_lead_minutes | -0.0 | 0.0 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 2.412 | 2.879 |
| Anand Vihar, Delhi - DPCC | 3 | 7.738 | 9.574 |
| Ashok Vihar, Delhi - DPCC | 3 | 13.637 | 13.979 |
| Aya Nagar, Delhi - IITM | 3 | 7.916 | 8.54 |
| Badarpur, Delhi-DPCC | 3 | 3.272 | 3.632 |
| Bawana, Delhi - DPCC | 3 | 7.117 | 7.745 |
| Burari Crossing, Delhi - IITM | 3 | 3.939 | 5.002 |
| Burari, Delhi-DPCC | 3 | 1.236 | 1.54 |
| CRRI Mathura Road, Delhi - IITM | 3 | 3.7 | 4.508 |
| Cantonment Area, Delhi - DPCC | 3 | 10.226 | 10.328 |
| Chandni Chowk, Delhi - IITM | 3 | 6.675 | 7.045 |
| Chhawla, Delhi-DPCC | 3 | 3.716 | 4.299 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 7.825 | 7.917 |
| DTU, Delhi - CPCB | 3 | 8.52 | 8.633 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 3.28 | 3.377 |
| Duhai, Ghaziabad-UPPCB | 3 | 2.131 | 2.403 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 4.915 | 6.498 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 2.195 | 2.221 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 1.114 | 1.3 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 2.176 | 2.241 |
| Ghoga, Delhi-DPCC | 3 | 4.889 | 5.744 |
| Ghummanhera, Delhi-DPCC | 3 | 2.576 | 3.124 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 4.803 | 4.893 |
| IGI Airport (T3), Delhi - IITM | 3 | 1.782 | 2.287 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 7.011 | 7.873 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1.255 | 1.484 |
| IIT Delhi, Delhi - IITM | 3 | 4.681 | 4.839 |
| IMD Lodhi Road, Delhi - IITM | 3 | 1.857 | 2.119 |
| ITO, Delhi - CPCB | 3 | 108.222 | 108.232 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 5.102 | 5.281 |
| JNU, Delhi - DPCC | 3 | 14.865 | 14.99 |
| Jahangirpuri, Delhi - DPCC | 3 | 17.363 | 17.707 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 3.561 | 4.119 |
| Jharoda Kalan, Delhi-DPCC | 3 | 5.425 | 7.704 |
| Karala, Delhi-DPCC | 3 | 7.854 | 7.867 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 18.679 | 18.769 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 4.123 | 4.17 |
| Lodhi Road, Delhi - IITM | 3 | 2.998 | 3.108 |
| Loni, Ghaziabad - UPPCB | 3 | 0.941 | 0.959 |
| Maidan Garhi, Delhi-DPCC | 3 | 1.382 | 1.928 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 13.603 | 13.846 |
| Mandir Marg, Delhi - DPCC | 3 | 4.693 | 5.485 |
| Mundka, Delhi - DPCC | 3 | 6.601 | 7.828 |
| NIH Narela, Delhi - DPCC | 3 | 6.075 | 6.582 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 5.725 | 6.503 |
| NSIT Dwarka, Delhi - CPCB | 3 | 10.399 | 10.405 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 2.166 | 2.376 |
| Najafgarh, Delhi - DPCC | 3 | 3.202 | 3.554 |
| Nangloi, Delhi-DPCC | 3 | 1.407 | 1.738 |
| Narela, Delhi - DPCC | 3 | 1.834 | 2.34 |
| Nehru Nagar, Delhi - DPCC | 3 | 11.27 | 11.949 |
| New Industrial Town, Faridabad - HSPCB | 3 | 2.647 | 2.776 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 16.363 | 16.577 |
| North Campus, DU, Delhi - IITM | 3 | 2.902 | 3.051 |
| Okhla Phase-2, Delhi - DPCC | 3 | 8.14 | 9.304 |
| Patparganj, Delhi - DPCC | 3 | 6.98 | 7.699 |
| Punjabi Bagh, Delhi - DPCC | 3 | 9.965 | 10.003 |
| Pusa, Delhi - DPCC | 3 | 8.166 | 8.985 |
| Pusa, Delhi - IITM | 3 | 4.46 | 4.519 |
| R K Puram, Delhi - DPCC | 3 | 8.51 | 8.729 |
| Rauni, Greater Noida-UPPCB | 1 | 0.837 | 0.837 |
| Rohini, Delhi - DPCC | 3 | 13.004 | 13.563 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 1.958 | 2.724 |
| Sector 11, Faridabad - HSPCB | 3 | 4.782 | 5.17 |
| Sector 30, Faridabad - HSPCB | 3 | 4.217 | 4.325 |
| Sector-1, Noida - UPPCB | 3 | 4.002 | 4.084 |
| Sector-110, Noida-UPPCB | 3 | 0.826 | 0.986 |
| Sector-116, Noida - UPPCB | 3 | 1.926 | 2.196 |
| Sector-125, Noida - UPPCB | 3 | 2.751 | 2.949 |
| Sector-143, Noida-UPPCB | 3 | 10.568 | 10.576 |
| Sector-150, Noida-UPPCB | 3 | 14.789 | 14.822 |
| Sector-39, Noida-UPPCB | 3 | 3.143 | 3.164 |
| Sector-51, Gurugram - HSPCB | 3 | 15.614 | 15.784 |
| Sector-62, Noida - IITM | 3 | 23.65 | 24.156 |
| Shadipur, Delhi - CPCB | 3 | 0.892 | 1.095 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 2.993 | 3.516 |
| Sirifort, Delhi - CPCB | 3 | 6.092 | 6.501 |
| Sonia Vihar, Delhi - DPCC | 3 | 4.073 | 5.188 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 2.006 | 2.485 |
| Talkatora Garden, Delhi - DPCC | 3 | 9.274 | 9.383 |
| Teri Gram, Gurugram - HSPCB | 3 | 5.864 | 5.97 |
| Tikri Kalan, Delhi-DPCC | 3 | 21.976 | 22.926 |
| Uttam Nagar, Delhi-DPCC | 3 | 3.074 | 3.077 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 15.321 | 15.37 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 0.995 | 1.313 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 16.694 | 16.719 |
| Vivek Vihar, Delhi - DPCC | 3 | 3.304 | 3.938 |
| Wave City, Ghaziabad - UPPCB | 3 | 5.012 | 5.076 |
| Wazirpur, Delhi - DPCC | 3 | 15.21 | 15.636 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

