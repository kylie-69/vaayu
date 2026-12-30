# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 2056 (train: 1516, test: 450)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 450 | 3.961 | 5.51 |
| persistence | 450 | 4.122 | 5.473 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 76.0856 | 1.7723 |
| forecast_lead_minutes | 0.0199 | 0.0133 |
| forecast_shortwave_radiation | 0.0186 | 0.0093 |
| origin_observation_age_minutes | 0.0153 | 0.0188 |
| forecast_wind_speed_10m | 0.0117 | 0.0273 |
| forecast_wind_direction_10m | 0.0007 | 0.0105 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 5 | 3.905 | 4.039 |
| Anand Vihar, Delhi - DPCC | 5 | 0.796 | 0.873 |
| Ashok Vihar, Delhi - DPCC | 5 | 3.257 | 3.586 |
| Aya Nagar, Delhi - IITM | 5 | 5.049 | 5.144 |
| Badarpur, Delhi-DPCC | 5 | 3.071 | 3.553 |
| Bawana, Delhi - DPCC | 5 | 1.5 | 2.205 |
| Burari Crossing, Delhi - IITM | 5 | 3.558 | 4.418 |
| Burari, Delhi-DPCC | 5 | 0.872 | 1.235 |
| CRRI Mathura Road, Delhi - IITM | 5 | 5.047 | 5.907 |
| Cantonment Area, Delhi - DPCC | 5 | 1.881 | 3.13 |
| Chandni Chowk, Delhi - IITM | 5 | 4.357 | 4.703 |
| Chhawla, Delhi-DPCC | 5 | 5.682 | 11.131 |
| Commonwealth Sports Complex, Delhi - DPCC | 5 | 3.369 | 3.716 |
| DTU, Delhi - CPCB | 5 | 2.187 | 2.258 |
| Dasna Dehat, Ghaziabad-UPPCB | 5 | 1.427 | 2.387 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 5 | 7.783 | 8.673 |
| Duhai, Ghaziabad-UPPCB | 5 | 0.939 | 1.042 |
| Dwarka-Sector 8, Delhi - DPCC | 5 | 8.429 | 9.205 |
| Gaur Yamuna City, Greater Noida-UPPCB | 5 | 3.227 | 3.34 |
| Gautam Buddha University, Greater Noida-UPPCB | 5 | 0.789 | 0.813 |
| Ghodi Bachheda, Greater Noida-UPPCB | 5 | 2.272 | 3.14 |
| Ghoga, Delhi-DPCC | 5 | 11.486 | 13.256 |
| Ghummanhera, Delhi-DPCC | 5 | 2.938 | 4.252 |
| Govindpuram, Ghaziabad - UPPCB | 5 | 1.379 | 1.391 |
| IGI Airport (T3), Delhi - IITM | 5 | 1.286 | 1.838 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 5 | 2.882 | 2.912 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 5 | 0.745 | 1.001 |
| IIT Delhi, Delhi - IITM | 5 | 2.024 | 2.198 |
| IMD Lodhi Road, Delhi - IITM | 5 | 4.38 | 4.521 |
| ITO, Delhi - CPCB | 5 | 7.094 | 7.523 |
| Indirapuram, Ghaziabad - UPPCB | 5 | 7.649 | 8.354 |
| JNU, Delhi - DPCC | 5 | 0.875 | 1.079 |
| Jahangirpuri, Delhi - DPCC | 5 | 6.606 | 6.975 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 5 | 4.527 | 5.206 |
| Jharoda Kalan, Delhi-DPCC | 5 | 2.272 | 3.123 |
| Karala, Delhi-DPCC | 5 | 1.274 | 1.304 |
| Knowledge Park - V, Greater Noida - UPPCB | 5 | 2.6 | 2.636 |
| Knowledge Park-III, Greater Noida - UPPCB | 5 | 1.761 | 2.132 |
| Lodhi Road, Delhi - IITM | 5 | 1.126 | 1.327 |
| Loni, Ghaziabad - UPPCB | 5 | 11.297 | 11.688 |
| Maidan Garhi, Delhi-DPCC | 5 | 1.789 | 1.912 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 5 | 2.091 | 4.052 |
| Mandir Marg, Delhi - DPCC | 5 | 4.624 | 5.153 |
| Mundka, Delhi - DPCC | 5 | 3.643 | 4.218 |
| NIH Narela, Delhi - DPCC | 5 | 1.04 | 1.49 |
| NISE Gwal Pahari, Gurugram - IITM | 5 | 13.416 | 14.111 |
| NSIT Dwarka, Delhi - CPCB | 5 | 12.907 | 13.588 |
| NSUT Jaffarpur, Delhi - DPCC | 5 | 6.654 | 7.075 |
| Najafgarh, Delhi - DPCC | 5 | 5.473 | 5.794 |
| Nangloi, Delhi-DPCC | 5 | 1.413 | 1.424 |
| Narela, Delhi - DPCC | 5 | 3.802 | 4.25 |
| Nehru Nagar, Delhi - DPCC | 5 | 4.388 | 5.029 |
| New Industrial Town, Faridabad - HSPCB | 5 | 2.413 | 2.469 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 5 | 2.206 | 2.402 |
| North Campus, DU, Delhi - IITM | 5 | 4.495 | 5.09 |
| Okhla Phase-2, Delhi - DPCC | 5 | 11.866 | 13.221 |
| Patparganj, Delhi - DPCC | 5 | 9.017 | 9.861 |
| Punjabi Bagh, Delhi - DPCC | 5 | 1.708 | 2.337 |
| Pusa, Delhi - DPCC | 5 | 1.185 | 1.638 |
| Pusa, Delhi - IITM | 5 | 6.161 | 8.607 |
| R K Puram, Delhi - DPCC | 5 | 5.722 | 6.139 |
| Rohini, Delhi - DPCC | 5 | 3.315 | 3.534 |
| Sanjay Nagar, Ghaziabad - UPPCB | 5 | 0.813 | 1.048 |
| Sector 11, Faridabad - HSPCB | 5 | 3.603 | 3.707 |
| Sector 30, Faridabad - HSPCB | 5 | 3.546 | 3.899 |
| Sector-1, Noida - UPPCB | 5 | 2.275 | 2.299 |
| Sector-110, Noida-UPPCB | 5 | 1.309 | 1.402 |
| Sector-116, Noida - UPPCB | 5 | 2.084 | 2.289 |
| Sector-125, Noida - UPPCB | 5 | 2.339 | 2.394 |
| Sector-143, Noida-UPPCB | 5 | 4.495 | 4.623 |
| Sector-150, Noida-UPPCB | 5 | 4.309 | 4.629 |
| Sector-39, Noida-UPPCB | 5 | 1.163 | 1.328 |
| Sector-51, Gurugram - HSPCB | 5 | 4.018 | 4.333 |
| Sector-62, Noida - IITM | 5 | 2.718 | 3.622 |
| Shadipur, Delhi - CPCB | 5 | 1.623 | 1.733 |
| Shiv Nadar University, Greater Noida-UPPCB | 5 | 1.892 | 1.984 |
| Sirifort, Delhi - CPCB | 5 | 4.667 | 5.192 |
| Sonia Vihar, Delhi - DPCC | 5 | 6.099 | 7.539 |
| Sri Aurobindo Marg, Delhi - DPCC | 5 | 4.496 | 4.772 |
| Talkatora Garden, Delhi - DPCC | 5 | 3.999 | 4.671 |
| Teri Gram, Gurugram - HSPCB | 5 | 5.589 | 7.897 |
| Tikri Kalan, Delhi-DPCC | 5 | 8.864 | 10.091 |
| Uttam Nagar, Delhi-DPCC | 5 | 2.295 | 2.336 |
| Vasundhara Enclave, Delhi - DPCC | 5 | 4.05 | 4.455 |
| Vasundhara, Ghaziabad - UPPCB | 5 | 4.836 | 5.267 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 5 | 4.409 | 5.056 |
| Vikas Sadan, Gurugram - HSPCB | 5 | 4.657 | 5.204 |
| Vivek Vihar, Delhi - DPCC | 5 | 4.632 | 5.233 |
| Wave City, Ghaziabad - UPPCB | 5 | 5.508 | 6.587 |
| Wazirpur, Delhi - DPCC | 5 | 3.311 | 4.282 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1604 (train: 1154, test: 360)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 360 | 7.298 | 10.436 |
| persistence | 360 | 6.431 | 8.681 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 74.3374 | 1.4062 |
| forecast_wind_speed_10m | 0.0221 | 0.0338 |
| forecast_surface_pressure | 0.0095 | 0.0082 |
| forecast_wind_direction_10m | 0.0067 | 0.0167 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 7.778 | 8.183 |
| Anand Vihar, Delhi - DPCC | 4 | 3.808 | 4.477 |
| Ashok Vihar, Delhi - DPCC | 4 | 7.707 | 8.575 |
| Aya Nagar, Delhi - IITM | 4 | 11.816 | 12.556 |
| Badarpur, Delhi-DPCC | 4 | 4.572 | 5.002 |
| Bawana, Delhi - DPCC | 4 | 4.361 | 4.448 |
| Burari Crossing, Delhi - IITM | 4 | 5.858 | 6.548 |
| Burari, Delhi-DPCC | 4 | 2.491 | 2.913 |
| CRRI Mathura Road, Delhi - IITM | 4 | 6.142 | 7.051 |
| Cantonment Area, Delhi - DPCC | 4 | 5.528 | 5.62 |
| Chandni Chowk, Delhi - IITM | 4 | 2.425 | 2.97 |
| Chhawla, Delhi-DPCC | 4 | 21.752 | 23.653 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 2.281 | 2.724 |
| DTU, Delhi - CPCB | 4 | 3.889 | 4.419 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 2.493 | 2.643 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 4 | 2.975 | 4.819 |
| Duhai, Ghaziabad-UPPCB | 4 | 1.934 | 2.576 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 3.911 | 5.807 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 3.664 | 4.287 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 1.33 | 1.47 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 2.891 | 4.089 |
| Ghoga, Delhi-DPCC | 4 | 23.961 | 26.603 |
| Ghummanhera, Delhi-DPCC | 4 | 12.236 | 14.025 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 0.988 | 1.122 |
| IGI Airport (T3), Delhi - IITM | 4 | 2.976 | 3.349 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 5.655 | 6.317 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 2.48 | 2.81 |
| IIT Delhi, Delhi - IITM | 4 | 4.199 | 4.289 |
| IMD Lodhi Road, Delhi - IITM | 4 | 8.467 | 8.816 |
| ITO, Delhi - CPCB | 4 | 10.578 | 11.12 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 18.51 | 18.515 |
| JNU, Delhi - DPCC | 4 | 9.17 | 9.6 |
| Jahangirpuri, Delhi - DPCC | 4 | 12.876 | 13.113 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 6.621 | 6.752 |
| Jharoda Kalan, Delhi-DPCC | 4 | 12.144 | 12.277 |
| Karala, Delhi-DPCC | 4 | 3.423 | 3.456 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 4.467 | 5.313 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 2.029 | 2.375 |
| Lodhi Road, Delhi - IITM | 4 | 0.667 | 0.733 |
| Loni, Ghaziabad - UPPCB | 4 | 19.451 | 23.518 |
| Maidan Garhi, Delhi-DPCC | 4 | 0.778 | 0.962 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 4.412 | 5.642 |
| Mandir Marg, Delhi - DPCC | 4 | 5.393 | 6.344 |
| Mundka, Delhi - DPCC | 4 | 3.203 | 4.383 |
| NIH Narela, Delhi - DPCC | 4 | 8.06 | 11.865 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 20.777 | 22.991 |
| NSIT Dwarka, Delhi - CPCB | 4 | 30.868 | 35.201 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 20.829 | 25.531 |
| Najafgarh, Delhi - DPCC | 4 | 12.758 | 14.051 |
| Nangloi, Delhi-DPCC | 4 | 3.503 | 3.796 |
| Narela, Delhi - DPCC | 4 | 8.219 | 8.613 |
| Nehru Nagar, Delhi - DPCC | 4 | 5.566 | 6.848 |
| New Industrial Town, Faridabad - HSPCB | 4 | 3.094 | 3.757 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 8.376 | 8.796 |
| North Campus, DU, Delhi - IITM | 4 | 12.948 | 14.316 |
| Okhla Phase-2, Delhi - DPCC | 4 | 7.708 | 11.593 |
| Patparganj, Delhi - DPCC | 4 | 4.617 | 7.056 |
| Punjabi Bagh, Delhi - DPCC | 4 | 7.556 | 7.725 |
| Pusa, Delhi - DPCC | 4 | 4.698 | 5.805 |
| Pusa, Delhi - IITM | 4 | 7.011 | 7.526 |
| R K Puram, Delhi - DPCC | 4 | 6.393 | 7.819 |
| Rohini, Delhi - DPCC | 4 | 10.556 | 11.512 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 1.477 | 1.913 |
| Sector 11, Faridabad - HSPCB | 4 | 6.78 | 6.831 |
| Sector 30, Faridabad - HSPCB | 4 | 1.454 | 1.653 |
| Sector-1, Noida - UPPCB | 4 | 2.407 | 2.64 |
| Sector-110, Noida-UPPCB | 4 | 6.675 | 6.81 |
| Sector-116, Noida - UPPCB | 4 | 4.776 | 5.42 |
| Sector-125, Noida - UPPCB | 4 | 2.211 | 2.298 |
| Sector-143, Noida-UPPCB | 4 | 11.184 | 11.338 |
| Sector-150, Noida-UPPCB | 4 | 7.701 | 7.747 |
| Sector-39, Noida-UPPCB | 4 | 2.542 | 2.676 |
| Sector-51, Gurugram - HSPCB | 4 | 6.233 | 9.09 |
| Sector-62, Noida - IITM | 4 | 7.0 | 7.656 |
| Shadipur, Delhi - CPCB | 4 | 4.925 | 4.952 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 2.029 | 2.437 |
| Sirifort, Delhi - CPCB | 4 | 5.072 | 8.12 |
| Sonia Vihar, Delhi - DPCC | 4 | 6.591 | 8.162 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 7.932 | 8.55 |
| Talkatora Garden, Delhi - DPCC | 4 | 7.295 | 7.944 |
| Teri Gram, Gurugram - HSPCB | 4 | 13.646 | 16.14 |
| Tikri Kalan, Delhi-DPCC | 4 | 13.364 | 17.665 |
| Uttam Nagar, Delhi-DPCC | 4 | 5.52 | 5.906 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 16.374 | 17.387 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 2.777 | 3.097 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 4 | 5.584 | 7.366 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 8.121 | 8.573 |
| Vivek Vihar, Delhi - DPCC | 4 | 5.427 | 6.879 |
| Wave City, Ghaziabad - UPPCB | 4 | 15.274 | 15.487 |
| Wazirpur, Delhi - DPCC | 4 | 8.618 | 9.696 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

