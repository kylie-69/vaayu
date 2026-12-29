# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 979 (train: 712, test: 267)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 267 | 3.655 | 4.712 |
| persistence | 267 | 4.708 | 5.851 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 70.332 | 2.4324 |
| forecast_lead_minutes | 0.0118 | 0.0075 |
| origin_observation_age_minutes | 0.009 | 0.0095 |
| forecast_wind_speed_10m | 0.0008 | 0.0018 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 8.062 | 9.883 |
| Anand Vihar, Delhi - DPCC | 3 | 1.879 | 2.203 |
| Ashok Vihar, Delhi - DPCC | 3 | 5.779 | 5.999 |
| Aya Nagar, Delhi - IITM | 3 | 4.815 | 4.885 |
| Badarpur, Delhi-DPCC | 3 | 3.398 | 3.448 |
| Bawana, Delhi - DPCC | 3 | 2.42 | 2.908 |
| Burari Crossing, Delhi - IITM | 3 | 4.784 | 5.311 |
| Burari, Delhi-DPCC | 3 | 0.984 | 1.112 |
| CRRI Mathura Road, Delhi - IITM | 3 | 1.869 | 2.726 |
| Cantonment Area, Delhi - DPCC | 3 | 5.409 | 5.732 |
| Chandni Chowk, Delhi - IITM | 3 | 2.817 | 3.288 |
| Chhawla, Delhi-DPCC | 3 | 4.189 | 4.189 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 7.362 | 7.505 |
| DTU, Delhi - CPCB | 3 | 2.87 | 3.344 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 0.867 | 1.006 |
| Duhai, Ghaziabad-UPPCB | 3 | 0.877 | 1.005 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 4.174 | 4.247 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 1.368 | 1.402 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 1.122 | 1.565 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 1.211 | 1.345 |
| Ghoga, Delhi-DPCC | 3 | 4.051 | 5.006 |
| Ghummanhera, Delhi-DPCC | 3 | 3.481 | 4.084 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 3.114 | 3.146 |
| IGI Airport (T3), Delhi - IITM | 3 | 2.416 | 2.586 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 2.386 | 2.566 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 0.775 | 1.002 |
| IIT Delhi, Delhi - IITM | 3 | 4.279 | 4.388 |
| IMD Lodhi Road, Delhi - IITM | 3 | 1.376 | 1.511 |
| ITO, Delhi - CPCB | 3 | 0.375 | 0.461 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 3.366 | 3.394 |
| JNU, Delhi - DPCC | 3 | 10.287 | 10.394 |
| Jahangirpuri, Delhi - DPCC | 3 | 9.438 | 9.754 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 3.047 | 3.35 |
| Jharoda Kalan, Delhi-DPCC | 3 | 7.67 | 7.717 |
| Karala, Delhi-DPCC | 3 | 3.542 | 3.546 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 3.479 | 3.483 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 1.777 | 2.062 |
| Lodhi Road, Delhi - IITM | 3 | 1.675 | 1.888 |
| Loni, Ghaziabad - UPPCB | 3 | 1.057 | 1.163 |
| Maidan Garhi, Delhi-DPCC | 3 | 0.73 | 0.739 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 9.205 | 9.698 |
| Mandir Marg, Delhi - DPCC | 3 | 4.752 | 4.986 |
| Mundka, Delhi - DPCC | 3 | 7.618 | 8.543 |
| NIH Narela, Delhi - DPCC | 3 | 2.233 | 2.925 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 1.235 | 1.508 |
| NSIT Dwarka, Delhi - CPCB | 3 | 2.518 | 2.569 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 3.034 | 3.3 |
| Najafgarh, Delhi - DPCC | 3 | 2.982 | 3.603 |
| Nangloi, Delhi-DPCC | 3 | 1.422 | 1.66 |
| Narela, Delhi - DPCC | 3 | 3.72 | 3.837 |
| Nehru Nagar, Delhi - DPCC | 3 | 2.253 | 2.672 |
| New Industrial Town, Faridabad - HSPCB | 3 | 1.43 | 1.535 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 8.438 | 8.892 |
| North Campus, DU, Delhi - IITM | 3 | 9.047 | 11.17 |
| Okhla Phase-2, Delhi - DPCC | 3 | 5.612 | 5.618 |
| Patparganj, Delhi - DPCC | 3 | 4.731 | 4.796 |
| Punjabi Bagh, Delhi - DPCC | 3 | 5.942 | 7.137 |
| Pusa, Delhi - DPCC | 3 | 3.595 | 3.597 |
| Pusa, Delhi - IITM | 3 | 1.869 | 2.142 |
| R K Puram, Delhi - DPCC | 3 | 3.309 | 3.367 |
| Rauni, Greater Noida-UPPCB | 3 | 1.969 | 1.983 |
| Rohini, Delhi - DPCC | 3 | 5.386 | 5.425 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 3.079 | 3.198 |
| Sector 11, Faridabad - HSPCB | 3 | 1.917 | 2.845 |
| Sector 30, Faridabad - HSPCB | 3 | 0.224 | 0.298 |
| Sector-1, Noida - UPPCB | 3 | 2.766 | 2.93 |
| Sector-110, Noida-UPPCB | 3 | 1.907 | 1.974 |
| Sector-116, Noida - UPPCB | 3 | 1.99 | 2.475 |
| Sector-125, Noida - UPPCB | 3 | 2.33 | 2.365 |
| Sector-143, Noida-UPPCB | 3 | 6.002 | 6.085 |
| Sector-150, Noida-UPPCB | 3 | 4.664 | 4.691 |
| Sector-39, Noida-UPPCB | 3 | 1.871 | 1.934 |
| Sector-51, Gurugram - HSPCB | 3 | 5.899 | 6.35 |
| Sector-62, Noida - IITM | 3 | 6.842 | 6.958 |
| Shadipur, Delhi - CPCB | 3 | 1.351 | 1.375 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 2.883 | 3.172 |
| Sirifort, Delhi - CPCB | 3 | 2.551 | 2.636 |
| Sonia Vihar, Delhi - DPCC | 3 | 2.6 | 2.737 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 4.887 | 4.975 |
| Talkatora Garden, Delhi - DPCC | 3 | 6.004 | 6.286 |
| Teri Gram, Gurugram - HSPCB | 3 | 3.182 | 3.328 |
| Tikri Kalan, Delhi-DPCC | 3 | 8.396 | 8.654 |
| Uttam Nagar, Delhi-DPCC | 3 | 0.896 | 1.0 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 5.525 | 6.356 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 0.908 | 1.108 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 7.93 | 9.206 |
| Vivek Vihar, Delhi - DPCC | 3 | 3.434 | 3.68 |
| Wave City, Ghaziabad - UPPCB | 3 | 1.955 | 2.213 |
| Wazirpur, Delhi - DPCC | 3 | 6.413 | 6.734 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** evaluated | **Samples:** 801 (train: 445, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 7.351 | 9.682 |
| persistence | 178 | 9.18 | 11.131 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 66.5581 | 1.4681 |
| forecast_wind_speed_10m | 0.0033 | 0.0035 |
| origin_observation_age_minutes | -0.0 | 0.0 |
| forecast_lead_minutes | -0.0 | 0.0 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 17.463 | 17.469 |
| Anand Vihar, Delhi - DPCC | 2 | 6.085 | 6.183 |
| Ashok Vihar, Delhi - DPCC | 2 | 12.753 | 13.018 |
| Aya Nagar, Delhi - IITM | 2 | 2.735 | 3.701 |
| Badarpur, Delhi-DPCC | 2 | 7.678 | 7.743 |
| Bawana, Delhi - DPCC | 2 | 3.715 | 3.762 |
| Burari Crossing, Delhi - IITM | 2 | 12.709 | 13.39 |
| Burari, Delhi-DPCC | 2 | 2.044 | 2.09 |
| CRRI Mathura Road, Delhi - IITM | 2 | 7.151 | 7.354 |
| Cantonment Area, Delhi - DPCC | 2 | 10.542 | 10.79 |
| Chandni Chowk, Delhi - IITM | 2 | 10.933 | 10.944 |
| Chhawla, Delhi-DPCC | 2 | 5.226 | 5.373 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 16.402 | 16.402 |
| DTU, Delhi - CPCB | 2 | 6.216 | 6.216 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 2.502 | 2.531 |
| Duhai, Ghaziabad-UPPCB | 2 | 3.911 | 5.051 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 9.445 | 9.511 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 1.178 | 1.281 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 2.181 | 2.259 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 7.73 | 7.755 |
| Ghoga, Delhi-DPCC | 2 | 10.606 | 11.131 |
| Ghummanhera, Delhi-DPCC | 2 | 5.047 | 5.056 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 2.792 | 2.838 |
| IGI Airport (T3), Delhi - IITM | 2 | 5.944 | 8.162 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 4.608 | 4.871 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 1.432 | 1.769 |
| IIT Delhi, Delhi - IITM | 2 | 7.463 | 7.718 |
| IMD Lodhi Road, Delhi - IITM | 2 | 2.194 | 2.26 |
| ITO, Delhi - CPCB | 2 | 1.42 | 1.421 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 6.841 | 6.857 |
| JNU, Delhi - DPCC | 2 | 20.311 | 20.415 |
| Jahangirpuri, Delhi - DPCC | 2 | 12.385 | 12.426 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 2.918 | 3.085 |
| Jharoda Kalan, Delhi-DPCC | 2 | 7.712 | 7.718 |
| Karala, Delhi-DPCC | 2 | 1.057 | 1.057 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 5.429 | 6.68 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 5.764 | 5.797 |
| Lodhi Road, Delhi - IITM | 2 | 4.75 | 4.764 |
| Loni, Ghaziabad - UPPCB | 2 | 3.872 | 4.075 |
| Maidan Garhi, Delhi-DPCC | 2 | 6.931 | 6.949 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 18.185 | 18.573 |
| Mandir Marg, Delhi - DPCC | 2 | 7.539 | 7.591 |
| Mundka, Delhi - DPCC | 2 | 13.486 | 14.27 |
| NIH Narela, Delhi - DPCC | 2 | 2.036 | 2.065 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 1.022 | 1.056 |
| NSIT Dwarka, Delhi - CPCB | 2 | 13.314 | 13.314 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 6.343 | 6.417 |
| Najafgarh, Delhi - DPCC | 2 | 25.344 | 27.601 |
| Nangloi, Delhi-DPCC | 2 | 1.292 | 1.5 |
| Narela, Delhi - DPCC | 2 | 5.154 | 5.16 |
| Nehru Nagar, Delhi - DPCC | 2 | 4.391 | 4.525 |
| New Industrial Town, Faridabad - HSPCB | 2 | 2.387 | 2.387 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 11.385 | 11.561 |
| North Campus, DU, Delhi - IITM | 2 | 16.08 | 16.085 |
| Okhla Phase-2, Delhi - DPCC | 2 | 13.8 | 14.819 |
| Patparganj, Delhi - DPCC | 2 | 16.762 | 16.774 |
| Punjabi Bagh, Delhi - DPCC | 2 | 26.516 | 31.705 |
| Pusa, Delhi - DPCC | 2 | 2.33 | 2.372 |
| Pusa, Delhi - IITM | 2 | 5.271 | 5.355 |
| R K Puram, Delhi - DPCC | 2 | 8.879 | 8.883 |
| Rauni, Greater Noida-UPPCB | 2 | 8.364 | 8.365 |
| Rohini, Delhi - DPCC | 2 | 11.945 | 11.972 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 4.557 | 4.588 |
| Sector 11, Faridabad - HSPCB | 2 | 3.122 | 3.358 |
| Sector 30, Faridabad - HSPCB | 2 | 7.22 | 8.49 |
| Sector-1, Noida - UPPCB | 2 | 3.414 | 3.438 |
| Sector-110, Noida-UPPCB | 2 | 1.401 | 1.436 |
| Sector-116, Noida - UPPCB | 2 | 2.168 | 2.314 |
| Sector-125, Noida - UPPCB | 2 | 3.694 | 3.729 |
| Sector-143, Noida-UPPCB | 2 | 9.762 | 10.028 |
| Sector-150, Noida-UPPCB | 2 | 3.538 | 3.541 |
| Sector-39, Noida-UPPCB | 2 | 1.916 | 1.99 |
| Sector-51, Gurugram - HSPCB | 2 | 11.152 | 11.217 |
| Sector-62, Noida - IITM | 2 | 11.337 | 11.434 |
| Shadipur, Delhi - CPCB | 2 | 3.914 | 3.915 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 1.579 | 1.579 |
| Sirifort, Delhi - CPCB | 2 | 1.421 | 1.56 |
| Sonia Vihar, Delhi - DPCC | 2 | 3.952 | 4.121 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 7.127 | 7.405 |
| Talkatora Garden, Delhi - DPCC | 2 | 10.925 | 11.052 |
| Teri Gram, Gurugram - HSPCB | 2 | 1.889 | 2.211 |
| Tikri Kalan, Delhi-DPCC | 2 | 11.103 | 11.709 |
| Uttam Nagar, Delhi-DPCC | 2 | 1.47 | 1.509 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 8.019 | 8.076 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 3.137 | 3.148 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 21.306 | 21.493 |
| Vivek Vihar, Delhi - DPCC | 2 | 8.417 | 8.55 |
| Wave City, Ghaziabad - UPPCB | 2 | 2.414 | 2.447 |
| Wazirpur, Delhi - DPCC | 2 | 14.424 | 14.61 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

