# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 2416 (train: 1786, test: 540)

**Deployment recommendation:** `random_forest_candidate`
**Baseline comparison:** MAE improvement = 0.646; RMSE improvement = 0.7.
**Promotion check:** PASS — Promote only when both MAE and RMSE improve on the same chronological test set.

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 540 | 3.487 | 4.675 |
| persistence | 540 | 4.133 | 5.375 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 83.8179 | 4.0847 |
| forecast_shortwave_radiation | 0.0242 | 0.01 |
| forecast_lead_minutes | 0.0204 | 0.0149 |
| forecast_boundary_layer_height | 0.0055 | 0.0035 |
| forecast_relative_humidity_2m | 0.003 | 0.0017 |
| forecast_temperature_2m | 0.0027 | 0.0023 |
| forecast_wind_direction_10m | 0.0022 | 0.0025 |
| origin_observation_age_minutes | 0.0018 | 0.0034 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 6 | 3.316 | 4.726 |
| Anand Vihar, Delhi - DPCC | 6 | 1.49 | 1.553 |
| Ashok Vihar, Delhi - DPCC | 6 | 5.701 | 5.857 |
| Aya Nagar, Delhi - IITM | 6 | 5.793 | 6.351 |
| Badarpur, Delhi-DPCC | 6 | 1.172 | 1.775 |
| Bawana, Delhi - DPCC | 6 | 3.635 | 3.965 |
| Burari Crossing, Delhi - IITM | 6 | 1.355 | 1.535 |
| Burari, Delhi-DPCC | 6 | 2.396 | 2.435 |
| CRRI Mathura Road, Delhi - IITM | 6 | 1.995 | 2.373 |
| Cantonment Area, Delhi - DPCC | 6 | 2.959 | 3.494 |
| Chandni Chowk, Delhi - IITM | 6 | 2.752 | 3.472 |
| Chhawla, Delhi-DPCC | 6 | 0.792 | 0.936 |
| Commonwealth Sports Complex, Delhi - DPCC | 6 | 4.621 | 4.698 |
| DTU, Delhi - CPCB | 6 | 2.686 | 2.924 |
| Dasna Dehat, Ghaziabad-UPPCB | 6 | 0.945 | 1.248 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 6 | 6.536 | 6.77 |
| Duhai, Ghaziabad-UPPCB | 6 | 1.499 | 1.583 |
| Dwarka-Sector 8, Delhi - DPCC | 6 | 2.485 | 2.82 |
| Gaur Yamuna City, Greater Noida-UPPCB | 6 | 0.827 | 1.253 |
| Gautam Buddha University, Greater Noida-UPPCB | 6 | 0.611 | 0.82 |
| Ghodi Bachheda, Greater Noida-UPPCB | 6 | 6.706 | 7.54 |
| Ghoga, Delhi-DPCC | 6 | 4.498 | 5.814 |
| Ghummanhera, Delhi-DPCC | 6 | 2.506 | 2.817 |
| Govindpuram, Ghaziabad - UPPCB | 6 | 0.524 | 0.615 |
| IGI Airport (T3), Delhi - IITM | 6 | 1.187 | 1.406 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 6 | 1.507 | 2.283 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 6 | 1.377 | 1.638 |
| IIT Delhi, Delhi - IITM | 6 | 1.913 | 2.607 |
| IMD Lodhi Road, Delhi - IITM | 6 | 1.804 | 2.346 |
| ITO, Delhi - CPCB | 6 | 5.733 | 5.975 |
| Indirapuram, Ghaziabad - UPPCB | 6 | 5.806 | 6.04 |
| JNU, Delhi - DPCC | 6 | 4.084 | 5.567 |
| Jahangirpuri, Delhi - DPCC | 6 | 10.144 | 10.459 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 6 | 4.829 | 5.313 |
| Jharoda Kalan, Delhi-DPCC | 6 | 1.288 | 1.441 |
| Karala, Delhi-DPCC | 6 | 2.319 | 2.633 |
| Knowledge Park - V, Greater Noida - UPPCB | 6 | 3.097 | 3.174 |
| Knowledge Park-III, Greater Noida - UPPCB | 6 | 2.196 | 2.271 |
| Lodhi Road, Delhi - IITM | 6 | 1.181 | 1.549 |
| Loni, Ghaziabad - UPPCB | 6 | 5.029 | 5.943 |
| Maidan Garhi, Delhi-DPCC | 6 | 2.125 | 2.46 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 6 | 1.204 | 1.301 |
| Mandir Marg, Delhi - DPCC | 6 | 6.508 | 6.979 |
| Mundka, Delhi - DPCC | 6 | 5.924 | 6.276 |
| NIH Narela, Delhi - DPCC | 6 | 1.341 | 1.542 |
| NISE Gwal Pahari, Gurugram - IITM | 6 | 2.597 | 4.913 |
| NSIT Dwarka, Delhi - CPCB | 6 | 4.271 | 4.381 |
| NSUT Jaffarpur, Delhi - DPCC | 6 | 1.49 | 1.778 |
| Najafgarh, Delhi - DPCC | 6 | 3.9 | 4.449 |
| Nangloi, Delhi-DPCC | 6 | 1.241 | 1.276 |
| Narela, Delhi - DPCC | 6 | 1.294 | 1.483 |
| Nehru Nagar, Delhi - DPCC | 6 | 3.537 | 5.086 |
| New Industrial Town, Faridabad - HSPCB | 6 | 2.038 | 2.059 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 6 | 4.352 | 4.48 |
| North Campus, DU, Delhi - IITM | 6 | 4.343 | 5.013 |
| Okhla Phase-2, Delhi - DPCC | 6 | 8.243 | 9.153 |
| Patparganj, Delhi - DPCC | 6 | 3.57 | 3.866 |
| Punjabi Bagh, Delhi - DPCC | 6 | 1.678 | 2.021 |
| Pusa, Delhi - DPCC | 6 | 5.4 | 6.32 |
| Pusa, Delhi - IITM | 6 | 4.193 | 6.197 |
| R K Puram, Delhi - DPCC | 6 | 6.545 | 7.144 |
| Rohini, Delhi - DPCC | 6 | 7.359 | 7.522 |
| Sanjay Nagar, Ghaziabad - UPPCB | 6 | 1.334 | 1.639 |
| Sector 11, Faridabad - HSPCB | 6 | 2.439 | 2.627 |
| Sector 30, Faridabad - HSPCB | 6 | 1.84 | 2.05 |
| Sector-1, Noida - UPPCB | 6 | 1.234 | 1.296 |
| Sector-110, Noida-UPPCB | 6 | 1.435 | 1.564 |
| Sector-116, Noida - UPPCB | 6 | 1.152 | 1.238 |
| Sector-125, Noida - UPPCB | 6 | 1.572 | 1.929 |
| Sector-143, Noida-UPPCB | 6 | 8.219 | 8.709 |
| Sector-150, Noida-UPPCB | 6 | 5.485 | 5.501 |
| Sector-39, Noida-UPPCB | 6 | 1.769 | 2.443 |
| Sector-51, Gurugram - HSPCB | 6 | 6.038 | 6.563 |
| Sector-62, Noida - IITM | 6 | 4.452 | 4.842 |
| Shadipur, Delhi - CPCB | 6 | 1.736 | 1.884 |
| Shiv Nadar University, Greater Noida-UPPCB | 6 | 0.709 | 1.252 |
| Sirifort, Delhi - CPCB | 6 | 5.702 | 5.965 |
| Sonia Vihar, Delhi - DPCC | 6 | 8.303 | 8.448 |
| Sri Aurobindo Marg, Delhi - DPCC | 6 | 2.651 | 3.069 |
| Talkatora Garden, Delhi - DPCC | 6 | 2.579 | 3.143 |
| Teri Gram, Gurugram - HSPCB | 6 | 13.246 | 13.869 |
| Tikri Kalan, Delhi-DPCC | 6 | 7.476 | 8.279 |
| Uttam Nagar, Delhi-DPCC | 6 | 0.787 | 0.913 |
| Vasundhara Enclave, Delhi - DPCC | 6 | 0.811 | 0.893 |
| Vasundhara, Ghaziabad - UPPCB | 6 | 4.439 | 5.277 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 6 | 4.587 | 4.662 |
| Vikas Sadan, Gurugram - HSPCB | 6 | 6.082 | 6.411 |
| Vivek Vihar, Delhi - DPCC | 6 | 6.546 | 6.939 |
| Wave City, Ghaziabad - UPPCB | 6 | 4.251 | 4.474 |
| Wazirpur, Delhi - DPCC | 6 | 2.521 | 2.893 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 1874 (train: 1244, test: 450)

**Deployment recommendation:** `random_forest_candidate`
**Baseline comparison:** MAE improvement = 1.322; RMSE improvement = 0.929.
**Promotion check:** PASS — Promote only when both MAE and RMSE improve on the same chronological test set.

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 450 | 6.282 | 8.865 |
| persistence | 450 | 7.604 | 9.794 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 75.7185 | 1.7828 |
| forecast_wind_direction_10m | 0.0223 | 0.0346 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |
| forecast_cloud_cover | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 5 | 6.578 | 7.146 |
| Anand Vihar, Delhi - DPCC | 5 | 2.324 | 2.805 |
| Ashok Vihar, Delhi - DPCC | 5 | 3.285 | 4.542 |
| Aya Nagar, Delhi - IITM | 5 | 5.594 | 6.187 |
| Badarpur, Delhi-DPCC | 5 | 2.282 | 3.397 |
| Bawana, Delhi - DPCC | 5 | 2.402 | 3.243 |
| Burari Crossing, Delhi - IITM | 5 | 4.072 | 5.572 |
| Burari, Delhi-DPCC | 5 | 2.032 | 2.507 |
| CRRI Mathura Road, Delhi - IITM | 5 | 3.597 | 4.449 |
| Cantonment Area, Delhi - DPCC | 5 | 4.438 | 5.702 |
| Chandni Chowk, Delhi - IITM | 5 | 3.251 | 3.861 |
| Chhawla, Delhi-DPCC | 5 | 11.944 | 18.24 |
| Commonwealth Sports Complex, Delhi - DPCC | 5 | 1.845 | 1.934 |
| DTU, Delhi - CPCB | 5 | 4.426 | 4.771 |
| Dasna Dehat, Ghaziabad-UPPCB | 5 | 3.043 | 3.07 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 5 | 6.497 | 6.758 |
| Duhai, Ghaziabad-UPPCB | 5 | 1.357 | 2.147 |
| Dwarka-Sector 8, Delhi - DPCC | 5 | 4.245 | 4.996 |
| Gaur Yamuna City, Greater Noida-UPPCB | 5 | 4.031 | 4.157 |
| Gautam Buddha University, Greater Noida-UPPCB | 5 | 2.049 | 2.246 |
| Ghodi Bachheda, Greater Noida-UPPCB | 5 | 4.014 | 4.959 |
| Ghoga, Delhi-DPCC | 5 | 10.976 | 12.755 |
| Ghummanhera, Delhi-DPCC | 5 | 5.997 | 8.437 |
| Govindpuram, Ghaziabad - UPPCB | 5 | 2.209 | 2.48 |
| IGI Airport (T3), Delhi - IITM | 5 | 3.328 | 4.368 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 5 | 1.897 | 2.465 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 5 | 2.1 | 2.491 |
| IIT Delhi, Delhi - IITM | 5 | 5.497 | 5.652 |
| IMD Lodhi Road, Delhi - IITM | 5 | 7.36 | 7.494 |
| ITO, Delhi - CPCB | 5 | 7.087 | 7.625 |
| Indirapuram, Ghaziabad - UPPCB | 5 | 14.127 | 14.585 |
| JNU, Delhi - DPCC | 5 | 4.87 | 6.258 |
| Jahangirpuri, Delhi - DPCC | 5 | 13.318 | 13.726 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 5 | 6.145 | 6.728 |
| Jharoda Kalan, Delhi-DPCC | 5 | 4.862 | 6.672 |
| Karala, Delhi-DPCC | 5 | 3.646 | 3.681 |
| Knowledge Park - V, Greater Noida - UPPCB | 5 | 3.579 | 3.72 |
| Knowledge Park-III, Greater Noida - UPPCB | 5 | 3.595 | 3.922 |
| Lodhi Road, Delhi - IITM | 5 | 1.386 | 1.509 |
| Loni, Ghaziabad - UPPCB | 5 | 17.642 | 21.512 |
| Maidan Garhi, Delhi-DPCC | 5 | 3.366 | 3.737 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 5 | 2.499 | 4.221 |
| Mandir Marg, Delhi - DPCC | 5 | 7.672 | 7.924 |
| Mundka, Delhi - DPCC | 5 | 6.982 | 7.65 |
| NIH Narela, Delhi - DPCC | 5 | 1.508 | 2.332 |
| NISE Gwal Pahari, Gurugram - IITM | 5 | 22.801 | 25.651 |
| NSIT Dwarka, Delhi - CPCB | 5 | 27.384 | 32.254 |
| NSUT Jaffarpur, Delhi - DPCC | 5 | 4.837 | 7.003 |
| Najafgarh, Delhi - DPCC | 5 | 5.04 | 6.461 |
| Nangloi, Delhi-DPCC | 5 | 4.441 | 4.765 |
| Narela, Delhi - DPCC | 5 | 5.524 | 6.464 |
| Nehru Nagar, Delhi - DPCC | 5 | 6.409 | 7.251 |
| New Industrial Town, Faridabad - HSPCB | 5 | 5.487 | 5.515 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 5 | 2.592 | 3.236 |
| North Campus, DU, Delhi - IITM | 5 | 8.28 | 10.389 |
| Okhla Phase-2, Delhi - DPCC | 5 | 14.973 | 16.086 |
| Patparganj, Delhi - DPCC | 5 | 6.229 | 6.753 |
| Punjabi Bagh, Delhi - DPCC | 5 | 6.338 | 6.422 |
| Pusa, Delhi - DPCC | 5 | 6.666 | 6.961 |
| Pusa, Delhi - IITM | 5 | 13.893 | 17.884 |
| R K Puram, Delhi - DPCC | 5 | 9.495 | 11.113 |
| Rohini, Delhi - DPCC | 5 | 8.086 | 9.593 |
| Sanjay Nagar, Ghaziabad - UPPCB | 5 | 1.597 | 1.797 |
| Sector 11, Faridabad - HSPCB | 5 | 6.847 | 6.9 |
| Sector 30, Faridabad - HSPCB | 5 | 3.991 | 4.336 |
| Sector-1, Noida - UPPCB | 5 | 2.982 | 3.27 |
| Sector-110, Noida-UPPCB | 5 | 8.172 | 8.225 |
| Sector-116, Noida - UPPCB | 5 | 2.975 | 3.179 |
| Sector-125, Noida - UPPCB | 5 | 3.377 | 3.448 |
| Sector-143, Noida-UPPCB | 5 | 11.26 | 11.649 |
| Sector-150, Noida-UPPCB | 5 | 11.93 | 11.968 |
| Sector-39, Noida-UPPCB | 5 | 3.084 | 3.377 |
| Sector-51, Gurugram - HSPCB | 5 | 3.98 | 5.107 |
| Sector-62, Noida - IITM | 5 | 3.781 | 4.203 |
| Shadipur, Delhi - CPCB | 5 | 5.892 | 5.927 |
| Shiv Nadar University, Greater Noida-UPPCB | 5 | 1.484 | 1.826 |
| Sirifort, Delhi - CPCB | 5 | 7.826 | 9.526 |
| Sonia Vihar, Delhi - DPCC | 5 | 9.546 | 10.259 |
| Sri Aurobindo Marg, Delhi - DPCC | 5 | 4.711 | 5.679 |
| Talkatora Garden, Delhi - DPCC | 5 | 6.737 | 6.877 |
| Teri Gram, Gurugram - HSPCB | 5 | 12.151 | 14.009 |
| Tikri Kalan, Delhi-DPCC | 5 | 6.644 | 7.817 |
| Uttam Nagar, Delhi-DPCC | 5 | 5.263 | 5.476 |
| Vasundhara Enclave, Delhi - DPCC | 5 | 9.985 | 10.429 |
| Vasundhara, Ghaziabad - UPPCB | 5 | 6.708 | 7.016 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 5 | 8.715 | 9.435 |
| Vikas Sadan, Gurugram - HSPCB | 5 | 10.697 | 12.697 |
| Vivek Vihar, Delhi - DPCC | 5 | 8.3 | 8.879 |
| Wave City, Ghaziabad - UPPCB | 5 | 7.932 | 9.759 |
| Wazirpur, Delhi - DPCC | 5 | 5.368 | 7.189 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

