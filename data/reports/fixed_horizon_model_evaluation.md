# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 534 (train: 267, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 3.122 | 4.266 |
| persistence | 178 | 3.208 | 4.214 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 67.3691 | 1.8003 |
| origin_observation_age_minutes | 0.0 | 0.0 |
| forecast_lead_minutes | 0.0 | 0.0 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 3.411 | 3.589 |
| Anand Vihar, Delhi - DPCC | 2 | 2.94 | 2.942 |
| Ashok Vihar, Delhi - DPCC | 2 | 3.918 | 4.217 |
| Aya Nagar, Delhi - IITM | 2 | 2.524 | 2.932 |
| Badarpur, Delhi-DPCC | 2 | 0.551 | 0.741 |
| Bawana, Delhi - DPCC | 2 | 3.064 | 3.08 |
| Burari Crossing, Delhi - IITM | 2 | 6.045 | 6.23 |
| Burari, Delhi-DPCC | 2 | 0.597 | 0.779 |
| CRRI Mathura Road, Delhi - IITM | 2 | 6.209 | 6.723 |
| Cantonment Area, Delhi - DPCC | 2 | 3.352 | 3.453 |
| Chandni Chowk, Delhi - IITM | 2 | 2.148 | 2.148 |
| Chhawla, Delhi-DPCC | 2 | 0.813 | 0.946 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 6.963 | 7.124 |
| DTU, Delhi - CPCB | 2 | 4.027 | 4.498 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 1.023 | 1.026 |
| Duhai, Ghaziabad-UPPCB | 2 | 2.496 | 2.497 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 5.044 | 5.098 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 1.283 | 1.384 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 3.258 | 4.223 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 6.071 | 6.134 |
| Ghoga, Delhi-DPCC | 2 | 11.203 | 11.209 |
| Ghummanhera, Delhi-DPCC | 2 | 2.714 | 3.182 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 0.5 | 0.569 |
| IGI Airport (T3), Delhi - IITM | 2 | 0.72 | 0.72 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 3.853 | 4.343 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 0.51 | 0.67 |
| IIT Delhi, Delhi - IITM | 2 | 4.545 | 4.655 |
| IMD Lodhi Road, Delhi - IITM | 2 | 2.553 | 2.601 |
| ITO, Delhi - CPCB | 2 | 1.068 | 1.482 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 3.172 | 4.1 |
| JNU, Delhi - DPCC | 2 | 3.507 | 4.056 |
| Jahangirpuri, Delhi - DPCC | 2 | 1.978 | 2.217 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 1.944 | 2.426 |
| Jharoda Kalan, Delhi-DPCC | 2 | 3.038 | 3.19 |
| Karala, Delhi-DPCC | 2 | 0.015 | 0.016 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 4.435 | 4.45 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 2.028 | 2.263 |
| Lodhi Road, Delhi - IITM | 2 | 0.028 | 0.028 |
| Loni, Ghaziabad - UPPCB | 2 | 3.979 | 4.477 |
| Maidan Garhi, Delhi-DPCC | 2 | 1.795 | 2.058 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 6.86 | 6.959 |
| Mandir Marg, Delhi - DPCC | 2 | 1.946 | 2.0 |
| Mundka, Delhi - DPCC | 2 | 1.738 | 1.818 |
| NIH Narela, Delhi - DPCC | 2 | 0.549 | 0.63 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 2.007 | 2.064 |
| NSIT Dwarka, Delhi - CPCB | 2 | 3.923 | 4.049 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 1.48 | 1.529 |
| Najafgarh, Delhi - DPCC | 2 | 5.892 | 6.133 |
| Nangloi, Delhi-DPCC | 2 | 1.871 | 1.872 |
| Narela, Delhi - DPCC | 2 | 2.425 | 3.241 |
| Nehru Nagar, Delhi - DPCC | 2 | 2.181 | 2.621 |
| New Industrial Town, Faridabad - HSPCB | 2 | 2.116 | 2.116 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 1.478 | 1.561 |
| North Campus, DU, Delhi - IITM | 2 | 8.024 | 8.267 |
| Okhla Phase-2, Delhi - DPCC | 2 | 1.504 | 1.954 |
| Patparganj, Delhi - DPCC | 2 | 3.625 | 4.215 |
| Punjabi Bagh, Delhi - DPCC | 2 | 5.856 | 5.875 |
| Pusa, Delhi - DPCC | 2 | 2.594 | 2.842 |
| Pusa, Delhi - IITM | 2 | 2.227 | 2.798 |
| R K Puram, Delhi - DPCC | 2 | 0.986 | 1.072 |
| Rauni, Greater Noida-UPPCB | 2 | 6.57 | 6.57 |
| Rohini, Delhi - DPCC | 2 | 3.918 | 4.217 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 1.612 | 1.612 |
| Sector 11, Faridabad - HSPCB | 2 | 2.929 | 2.98 |
| Sector 30, Faridabad - HSPCB | 2 | 1.923 | 1.923 |
| Sector-1, Noida - UPPCB | 2 | 0.991 | 0.991 |
| Sector-110, Noida-UPPCB | 2 | 1.178 | 1.178 |
| Sector-116, Noida - UPPCB | 2 | 2.254 | 2.308 |
| Sector-125, Noida - UPPCB | 2 | 0.063 | 0.07 |
| Sector-143, Noida-UPPCB | 2 | 2.822 | 2.995 |
| Sector-150, Noida-UPPCB | 2 | 2.917 | 2.917 |
| Sector-39, Noida-UPPCB | 2 | 0.884 | 0.884 |
| Sector-51, Gurugram - HSPCB | 2 | 5.89 | 5.892 |
| Sector-62, Noida - IITM | 2 | 3.768 | 4.033 |
| Shadipur, Delhi - CPCB | 2 | 2.694 | 2.96 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 0.78 | 0.93 |
| Sirifort, Delhi - CPCB | 2 | 4.411 | 4.512 |
| Sonia Vihar, Delhi - DPCC | 2 | 2.564 | 3.372 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 13.898 | 15.569 |
| Talkatora Garden, Delhi - DPCC | 2 | 4.463 | 4.575 |
| Teri Gram, Gurugram - HSPCB | 2 | 1.027 | 1.027 |
| Tikri Kalan, Delhi-DPCC | 2 | 3.162 | 3.821 |
| Uttam Nagar, Delhi-DPCC | 2 | 1.818 | 2.071 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 1.991 | 2.053 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 6.184 | 7.474 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 13.077 | 13.127 |
| Vivek Vihar, Delhi - DPCC | 2 | 1.064 | 1.181 |
| Wave City, Ghaziabad - UPPCB | 2 | 1.971 | 1.972 |
| Wazirpur, Delhi - DPCC | 2 | 2.386 | 2.595 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** skipped | **Samples:** 267 (train: 0, test: 89)

Training skipped: Need at least 20 training samples and one test sample; got 0 train and 89 test.

