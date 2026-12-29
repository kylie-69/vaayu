# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 623 (train: 445, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 3.44 | 5.05 |
| persistence | 178 | 3.618 | 4.658 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 67.7002 | 1.7556 |
| origin_observation_age_minutes | 0.0 | 0.0 |
| forecast_lead_minutes | 0.0 | 0.0 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | 0.0 | 0.0 |
| forecast_wind_speed_10m | 0.0 | 0.0 |
| forecast_wind_direction_10m | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 3.382 | 3.952 |
| Anand Vihar, Delhi - DPCC | 2 | 2.717 | 2.898 |
| Ashok Vihar, Delhi - DPCC | 2 | 7.667 | 8.556 |
| Aya Nagar, Delhi - IITM | 2 | 4.473 | 5.779 |
| Badarpur, Delhi-DPCC | 2 | 1.174 | 1.174 |
| Bawana, Delhi - DPCC | 2 | 1.771 | 2.084 |
| Burari Crossing, Delhi - IITM | 2 | 2.455 | 2.466 |
| Burari, Delhi-DPCC | 2 | 1.098 | 1.203 |
| CRRI Mathura Road, Delhi - IITM | 2 | 6.705 | 7.423 |
| Cantonment Area, Delhi - DPCC | 2 | 1.848 | 1.97 |
| Chandni Chowk, Delhi - IITM | 2 | 6.0 | 6.02 |
| Chhawla, Delhi-DPCC | 2 | 1.545 | 1.626 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 5.187 | 5.551 |
| DTU, Delhi - CPCB | 2 | 6.041 | 6.187 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 2.988 | 3.031 |
| Duhai, Ghaziabad-UPPCB | 2 | 1.603 | 1.696 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 5.262 | 5.324 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 1.359 | 1.369 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 4.093 | 4.208 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 3.263 | 3.944 |
| Ghoga, Delhi-DPCC | 2 | 10.14 | 10.868 |
| Ghummanhera, Delhi-DPCC | 2 | 2.753 | 2.981 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 1.718 | 1.802 |
| IGI Airport (T3), Delhi - IITM | 2 | 4.25 | 5.277 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 3.809 | 3.809 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 0.852 | 0.854 |
| IIT Delhi, Delhi - IITM | 2 | 1.827 | 2.427 |
| IMD Lodhi Road, Delhi - IITM | 2 | 1.755 | 1.755 |
| ITO, Delhi - CPCB | 2 | 1.006 | 1.322 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 0.13 | 0.142 |
| JNU, Delhi - DPCC | 2 | 5.697 | 5.91 |
| Jahangirpuri, Delhi - DPCC | 2 | 2.573 | 2.623 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 0.675 | 0.675 |
| Jharoda Kalan, Delhi-DPCC | 2 | 4.912 | 5.14 |
| Karala, Delhi-DPCC | 2 | 0.588 | 0.588 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 5.328 | 5.389 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 1.187 | 1.646 |
| Lodhi Road, Delhi - IITM | 2 | 1.043 | 1.107 |
| Loni, Ghaziabad - UPPCB | 2 | 7.532 | 8.051 |
| Maidan Garhi, Delhi-DPCC | 2 | 3.359 | 3.462 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 4.784 | 5.365 |
| Mandir Marg, Delhi - DPCC | 2 | 1.772 | 1.984 |
| Mundka, Delhi - DPCC | 2 | 4.004 | 4.417 |
| NIH Narela, Delhi - DPCC | 2 | 1.1 | 1.1 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 1.824 | 1.878 |
| NSIT Dwarka, Delhi - CPCB | 2 | 5.046 | 5.452 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 0.974 | 1.15 |
| Najafgarh, Delhi - DPCC | 2 | 7.942 | 8.159 |
| Nangloi, Delhi-DPCC | 2 | 1.023 | 1.137 |
| Narela, Delhi - DPCC | 2 | 6.285 | 6.662 |
| Nehru Nagar, Delhi - DPCC | 2 | 0.972 | 0.978 |
| New Industrial Town, Faridabad - HSPCB | 2 | 1.133 | 1.134 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 2.08 | 2.31 |
| North Campus, DU, Delhi - IITM | 2 | 7.942 | 7.944 |
| Okhla Phase-2, Delhi - DPCC | 2 | 6.355 | 6.54 |
| Patparganj, Delhi - DPCC | 2 | 3.851 | 4.3 |
| Punjabi Bagh, Delhi - DPCC | 2 | 16.185 | 17.463 |
| Pusa, Delhi - DPCC | 2 | 4.955 | 5.127 |
| Pusa, Delhi - IITM | 2 | 0.975 | 0.977 |
| R K Puram, Delhi - DPCC | 2 | 1.866 | 2.02 |
| Rauni, Greater Noida-UPPCB | 2 | 3.378 | 3.378 |
| Rohini, Delhi - DPCC | 2 | 7.167 | 7.889 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 0.913 | 0.913 |
| Sector 11, Faridabad - HSPCB | 2 | 2.285 | 2.588 |
| Sector 30, Faridabad - HSPCB | 2 | 1.218 | 1.721 |
| Sector-1, Noida - UPPCB | 2 | 0.46 | 0.489 |
| Sector-110, Noida-UPPCB | 2 | 1.445 | 1.597 |
| Sector-116, Noida - UPPCB | 2 | 1.924 | 1.987 |
| Sector-125, Noida - UPPCB | 2 | 1.47 | 1.547 |
| Sector-143, Noida-UPPCB | 2 | 4.602 | 4.617 |
| Sector-150, Noida-UPPCB | 2 | 0.995 | 1.123 |
| Sector-39, Noida-UPPCB | 2 | 1.238 | 1.238 |
| Sector-51, Gurugram - HSPCB | 2 | 4.042 | 4.546 |
| Sector-62, Noida - IITM | 2 | 1.712 | 2.014 |
| Shadipur, Delhi - CPCB | 2 | 1.025 | 1.026 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 0.629 | 0.807 |
| Sirifort, Delhi - CPCB | 2 | 1.013 | 1.073 |
| Sonia Vihar, Delhi - DPCC | 2 | 3.771 | 3.871 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 20.943 | 20.983 |
| Talkatora Garden, Delhi - DPCC | 2 | 1.187 | 1.538 |
| Teri Gram, Gurugram - HSPCB | 2 | 0.509 | 0.553 |
| Tikri Kalan, Delhi-DPCC | 2 | 2.321 | 2.738 |
| Uttam Nagar, Delhi-DPCC | 2 | 2.737 | 2.782 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 1.597 | 1.775 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 3.761 | 3.965 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 13.017 | 13.509 |
| Vivek Vihar, Delhi - DPCC | 2 | 2.981 | 3.343 |
| Wave City, Ghaziabad - UPPCB | 2 | 1.12 | 1.224 |
| Wazirpur, Delhi - DPCC | 2 | 3.895 | 4.477 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** skipped | **Samples:** 445 (train: 0, test: 89)

Training skipped: Need at least 20 training samples and one test sample; got 0 train and 89 test.

