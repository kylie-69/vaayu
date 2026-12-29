# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 445 (train: 267, test: 89)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 89 | 2.745 | 3.751 |
| persistence | 89 | 3.112 | 4.22 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 62.9472 | 3.0951 |
| origin_observation_age_minutes | -0.0 | 0.0 |
| forecast_lead_minutes | -0.0 | 0.0 |
| weather_grid_latitude | -0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | -0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_wind_speed_10m | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 1 | 4.528 | 4.528 |
| Anand Vihar, Delhi - DPCC | 1 | 2.849 | 2.849 |
| Ashok Vihar, Delhi - DPCC | 1 | 2.358 | 2.358 |
| Aya Nagar, Delhi - IITM | 1 | 1.032 | 1.032 |
| Badarpur, Delhi-DPCC | 1 | 0.055 | 0.055 |
| Bawana, Delhi - DPCC | 1 | 3.375 | 3.375 |
| Burari Crossing, Delhi - IITM | 1 | 4.537 | 4.537 |
| Burari, Delhi-DPCC | 1 | 0.096 | 0.096 |
| CRRI Mathura Road, Delhi - IITM | 1 | 3.631 | 3.631 |
| Cantonment Area, Delhi - DPCC | 1 | 2.524 | 2.524 |
| Chandni Chowk, Delhi - IITM | 1 | 2.146 | 2.146 |
| Chhawla, Delhi-DPCC | 1 | 0.329 | 0.329 |
| Commonwealth Sports Complex, Delhi - DPCC | 1 | 5.458 | 5.458 |
| DTU, Delhi - CPCB | 1 | 2.023 | 2.023 |
| Dasna Dehat, Ghaziabad-UPPCB | 1 | 0.946 | 0.946 |
| Duhai, Ghaziabad-UPPCB | 1 | 2.436 | 2.436 |
| Dwarka-Sector 8, Delhi - DPCC | 1 | 4.309 | 4.309 |
| Gaur Yamuna City, Greater Noida-UPPCB | 1 | 0.764 | 0.764 |
| Gautam Buddha University, Greater Noida-UPPCB | 1 | 5.946 | 5.946 |
| Ghodi Bachheda, Greater Noida-UPPCB | 1 | 6.945 | 6.945 |
| Ghoga, Delhi-DPCC | 1 | 10.854 | 10.854 |
| Ghummanhera, Delhi-DPCC | 1 | 1.053 | 1.053 |
| Govindpuram, Ghaziabad - UPPCB | 1 | 0.772 | 0.772 |
| IGI Airport (T3), Delhi - IITM | 1 | 0.714 | 0.714 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 1 | 1.849 | 1.849 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 1 | 0.074 | 0.074 |
| IIT Delhi, Delhi - IITM | 1 | 3.537 | 3.537 |
| IMD Lodhi Road, Delhi - IITM | 1 | 2.054 | 2.054 |
| ITO, Delhi - CPCB | 1 | 2.095 | 2.095 |
| Indirapuram, Ghaziabad - UPPCB | 1 | 5.77 | 5.77 |
| JNU, Delhi - DPCC | 1 | 1.468 | 1.468 |
| Jahangirpuri, Delhi - DPCC | 1 | 0.977 | 0.977 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 1 | 3.395 | 3.395 |
| Jharoda Kalan, Delhi-DPCC | 1 | 2.065 | 2.065 |
| Karala, Delhi-DPCC | 1 | 0.02 | 0.02 |
| Knowledge Park - V, Greater Noida - UPPCB | 1 | 4.067 | 4.067 |
| Knowledge Park-III, Greater Noida - UPPCB | 1 | 1.024 | 1.024 |
| Lodhi Road, Delhi - IITM | 1 | 0.024 | 0.024 |
| Loni, Ghaziabad - UPPCB | 1 | 1.926 | 1.926 |
| Maidan Garhi, Delhi-DPCC | 1 | 0.787 | 0.787 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 1 | 8.032 | 8.032 |
| Mandir Marg, Delhi - DPCC | 1 | 1.485 | 1.485 |
| Mundka, Delhi - DPCC | 1 | 1.204 | 1.204 |
| NIH Narela, Delhi - DPCC | 1 | 0.242 | 0.242 |
| NISE Gwal Pahari, Gurugram - IITM | 1 | 1.524 | 1.524 |
| NSIT Dwarka, Delhi - CPCB | 1 | 2.921 | 2.921 |
| NSUT Jaffarpur, Delhi - DPCC | 1 | 1.096 | 1.096 |
| Najafgarh, Delhi - DPCC | 1 | 4.186 | 4.186 |
| Nangloi, Delhi-DPCC | 1 | 1.921 | 1.921 |
| Narela, Delhi - DPCC | 1 | 0.276 | 0.276 |
| Nehru Nagar, Delhi - DPCC | 1 | 3.634 | 3.634 |
| New Industrial Town, Faridabad - HSPCB | 1 | 2.119 | 2.119 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 1 | 0.977 | 0.977 |
| North Campus, DU, Delhi - IITM | 1 | 6.032 | 6.032 |
| Okhla Phase-2, Delhi - DPCC | 1 | 0.257 | 0.257 |
| Patparganj, Delhi - DPCC | 1 | 5.776 | 5.776 |
| Punjabi Bagh, Delhi - DPCC | 1 | 5.389 | 5.389 |
| Pusa, Delhi - DPCC | 1 | 1.435 | 1.435 |
| Pusa, Delhi - IITM | 1 | 3.921 | 3.921 |
| R K Puram, Delhi - DPCC | 1 | 0.565 | 0.565 |
| Rauni, Greater Noida-UPPCB | 1 | 6.587 | 6.587 |
| Rohini, Delhi - DPCC | 1 | 2.358 | 2.358 |
| Sanjay Nagar, Ghaziabad - UPPCB | 1 | 1.597 | 1.597 |
| Sector 11, Faridabad - HSPCB | 1 | 2.382 | 2.382 |
| Sector 30, Faridabad - HSPCB | 1 | 1.921 | 1.921 |
| Sector-1, Noida - UPPCB | 1 | 0.99 | 0.99 |
| Sector-110, Noida-UPPCB | 1 | 1.18 | 1.18 |
| Sector-116, Noida - UPPCB | 1 | 1.758 | 1.758 |
| Sector-125, Noida - UPPCB | 1 | 0.093 | 0.093 |
| Sector-143, Noida-UPPCB | 1 | 1.82 | 1.82 |
| Sector-150, Noida-UPPCB | 1 | 2.905 | 2.905 |
| Sector-39, Noida-UPPCB | 1 | 0.881 | 0.881 |
| Sector-51, Gurugram - HSPCB | 1 | 6.055 | 6.055 |
| Sector-62, Noida - IITM | 1 | 2.329 | 2.329 |
| Shadipur, Delhi - CPCB | 1 | 3.921 | 3.921 |
| Shiv Nadar University, Greater Noida-UPPCB | 1 | 1.286 | 1.286 |
| Sirifort, Delhi - CPCB | 1 | 3.459 | 3.459 |
| Sonia Vihar, Delhi - DPCC | 1 | 0.375 | 0.375 |
| Sri Aurobindo Marg, Delhi - DPCC | 1 | 6.881 | 6.881 |
| Talkatora Garden, Delhi - DPCC | 1 | 3.458 | 3.458 |
| Teri Gram, Gurugram - HSPCB | 1 | 1.023 | 1.023 |
| Tikri Kalan, Delhi-DPCC | 1 | 5.308 | 5.308 |
| Uttam Nagar, Delhi-DPCC | 1 | 0.827 | 0.827 |
| Vasundhara Enclave, Delhi - DPCC | 1 | 2.492 | 2.492 |
| Vasundhara, Ghaziabad - UPPCB | 1 | 10.382 | 10.382 |
| Vikas Sadan, Gurugram - HSPCB | 1 | 14.224 | 14.224 |
| Vivek Vihar, Delhi - DPCC | 1 | 0.554 | 0.554 |
| Wave City, Ghaziabad - UPPCB | 1 | 2.045 | 2.045 |
| Wazirpur, Delhi - DPCC | 1 | 1.366 | 1.366 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** skipped | **Samples:** 0 (train: 0, test: 0)

Training skipped: Need at least 20 training samples and one test sample; got 0 train and 0 test.

