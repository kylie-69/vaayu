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

**Status:** evaluated | **Samples:** 978 (train: 534, test: 266)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 266 | 8.114 | 13.409 |
| persistence | 266 | 9.748 | 14.556 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 67.1837 | 3.599 |
| forecast_lead_minutes | 0.0105 | 0.0122 |
| forecast_wind_speed_10m | 0.0022 | 0.0049 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | 0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_surface_pressure | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 9.306 | 12.539 |
| Anand Vihar, Delhi - DPCC | 3 | 9.68 | 10.39 |
| Ashok Vihar, Delhi - DPCC | 3 | 18.769 | 18.979 |
| Aya Nagar, Delhi - IITM | 3 | 2.747 | 3.609 |
| Badarpur, Delhi-DPCC | 3 | 6.641 | 6.724 |
| Bawana, Delhi - DPCC | 3 | 11.432 | 13.06 |
| Burari Crossing, Delhi - IITM | 3 | 9.816 | 11.101 |
| Burari, Delhi-DPCC | 3 | 1.144 | 1.267 |
| CRRI Mathura Road, Delhi - IITM | 3 | 3.238 | 4.182 |
| Cantonment Area, Delhi - DPCC | 3 | 10.781 | 10.801 |
| Chandni Chowk, Delhi - IITM | 3 | 8.303 | 8.347 |
| Chhawla, Delhi-DPCC | 3 | 4.371 | 4.821 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 9.388 | 11.717 |
| DTU, Delhi - CPCB | 3 | 8.427 | 9.343 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 5.539 | 5.905 |
| Duhai, Ghaziabad-UPPCB | 3 | 5.626 | 5.725 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 6.589 | 8.177 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 0.473 | 0.487 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 1.428 | 1.504 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 6.532 | 6.541 |
| Ghoga, Delhi-DPCC | 3 | 3.166 | 4.679 |
| Ghummanhera, Delhi-DPCC | 3 | 4.706 | 5.013 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 4.413 | 4.548 |
| IGI Airport (T3), Delhi - IITM | 3 | 0.58 | 0.94 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 7.16 | 7.836 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 2.734 | 2.961 |
| IIT Delhi, Delhi - IITM | 3 | 5.703 | 6.638 |
| IMD Lodhi Road, Delhi - IITM | 3 | 2.114 | 2.394 |
| ITO, Delhi - CPCB | 3 | 73.469 | 89.334 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 8.708 | 8.736 |
| JNU, Delhi - DPCC | 3 | 14.345 | 16.061 |
| Jahangirpuri, Delhi - DPCC | 3 | 18.052 | 18.686 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 2.342 | 2.513 |
| Jharoda Kalan, Delhi-DPCC | 3 | 10.186 | 12.041 |
| Karala, Delhi-DPCC | 3 | 3.11 | 3.117 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 15.432 | 16.554 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 6.073 | 6.117 |
| Lodhi Road, Delhi - IITM | 3 | 4.733 | 5.051 |
| Loni, Ghaziabad - UPPCB | 3 | 2.624 | 2.694 |
| Maidan Garhi, Delhi-DPCC | 3 | 4.275 | 4.467 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 15.806 | 16.12 |
| Mandir Marg, Delhi - DPCC | 3 | 5.303 | 6.133 |
| Mundka, Delhi - DPCC | 3 | 13.835 | 15.706 |
| NIH Narela, Delhi - DPCC | 3 | 4.621 | 5.186 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 6.501 | 7.551 |
| NSIT Dwarka, Delhi - CPCB | 3 | 14.412 | 14.503 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 5.753 | 7.294 |
| Najafgarh, Delhi - DPCC | 3 | 6.28 | 9.738 |
| Nangloi, Delhi-DPCC | 3 | 2.625 | 2.726 |
| Narela, Delhi - DPCC | 3 | 3.173 | 3.607 |
| Nehru Nagar, Delhi - DPCC | 3 | 14.125 | 16.031 |
| New Industrial Town, Faridabad - HSPCB | 3 | 2.592 | 2.759 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 17.718 | 18.274 |
| North Campus, DU, Delhi - IITM | 3 | 8.484 | 12.05 |
| Okhla Phase-2, Delhi - DPCC | 3 | 12.113 | 12.177 |
| Patparganj, Delhi - DPCC | 3 | 8.556 | 8.85 |
| Punjabi Bagh, Delhi - DPCC | 3 | 11.209 | 11.543 |
| Pusa, Delhi - DPCC | 3 | 8.919 | 9.927 |
| Pusa, Delhi - IITM | 3 | 3.471 | 3.932 |
| R K Puram, Delhi - DPCC | 3 | 8.383 | 8.418 |
| Rauni, Greater Noida-UPPCB | 2 | 3.344 | 4.233 |
| Rohini, Delhi - DPCC | 3 | 17.467 | 17.921 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 3.925 | 4.496 |
| Sector 11, Faridabad - HSPCB | 3 | 4.512 | 4.844 |
| Sector 30, Faridabad - HSPCB | 3 | 4.769 | 6.535 |
| Sector-1, Noida - UPPCB | 3 | 5.078 | 5.142 |
| Sector-110, Noida-UPPCB | 3 | 1.426 | 1.773 |
| Sector-116, Noida - UPPCB | 3 | 1.988 | 2.258 |
| Sector-125, Noida - UPPCB | 3 | 3.903 | 3.934 |
| Sector-143, Noida-UPPCB | 3 | 9.291 | 9.756 |
| Sector-150, Noida-UPPCB | 3 | 5.429 | 5.65 |
| Sector-39, Noida-UPPCB | 3 | 3.54 | 3.707 |
| Sector-51, Gurugram - HSPCB | 3 | 11.321 | 11.548 |
| Sector-62, Noida - IITM | 3 | 18.853 | 20.329 |
| Shadipur, Delhi - CPCB | 3 | 2.622 | 3.206 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 4.334 | 6.422 |
| Sirifort, Delhi - CPCB | 3 | 4.719 | 5.203 |
| Sonia Vihar, Delhi - DPCC | 3 | 8.027 | 9.91 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 6.942 | 7.055 |
| Talkatora Garden, Delhi - DPCC | 3 | 10.365 | 10.494 |
| Teri Gram, Gurugram - HSPCB | 3 | 5.232 | 5.283 |
| Tikri Kalan, Delhi-DPCC | 3 | 16.406 | 18.005 |
| Uttam Nagar, Delhi-DPCC | 3 | 6.51 | 7.452 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 6.219 | 6.325 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 1.617 | 1.944 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 14.835 | 15.607 |
| Vivek Vihar, Delhi - DPCC | 3 | 4.257 | 4.747 |
| Wave City, Ghaziabad - UPPCB | 3 | 5.431 | 5.711 |
| Wazirpur, Delhi - DPCC | 3 | 20.134 | 20.383 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

