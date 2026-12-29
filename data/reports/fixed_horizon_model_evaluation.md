# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 712 (train: 534, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 3.353 | 4.93 |
| persistence | 178 | 4.185 | 5.345 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 68.5611 | 1.5475 |
| forecast_lead_minutes | 0.0084 | 0.0095 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | 0.0 | 0.0 |
| forecast_temperature_2m | -0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | 0.0 | 0.0 |
| forecast_wind_speed_10m | 0.0 | 0.0 |
| forecast_wind_direction_10m | 0.0 | 0.0 |
| forecast_surface_pressure | 0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 6.711 | 7.012 |
| Anand Vihar, Delhi - DPCC | 2 | 1.444 | 1.494 |
| Ashok Vihar, Delhi - DPCC | 2 | 10.178 | 10.184 |
| Aya Nagar, Delhi - IITM | 2 | 5.376 | 5.385 |
| Badarpur, Delhi-DPCC | 2 | 1.414 | 1.63 |
| Bawana, Delhi - DPCC | 2 | 1.002 | 1.002 |
| Burari Crossing, Delhi - IITM | 2 | 1.633 | 1.716 |
| Burari, Delhi-DPCC | 2 | 0.178 | 0.212 |
| CRRI Mathura Road, Delhi - IITM | 2 | 4.749 | 4.769 |
| Cantonment Area, Delhi - DPCC | 2 | 2.019 | 2.316 |
| Chandni Chowk, Delhi - IITM | 2 | 4.473 | 4.633 |
| Chhawla, Delhi-DPCC | 2 | 1.564 | 2.14 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 7.017 | 7.261 |
| DTU, Delhi - CPCB | 2 | 5.307 | 5.332 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 2.597 | 2.635 |
| Duhai, Ghaziabad-UPPCB | 2 | 0.369 | 0.37 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 4.385 | 4.487 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 0.414 | 0.455 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 0.808 | 1.039 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 2.273 | 2.975 |
| Ghoga, Delhi-DPCC | 2 | 11.703 | 11.976 |
| Ghummanhera, Delhi-DPCC | 2 | 1.968 | 2.365 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 2.332 | 2.385 |
| IGI Airport (T3), Delhi - IITM | 2 | 6.645 | 6.668 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 1.865 | 1.866 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 0.37 | 0.499 |
| IIT Delhi, Delhi - IITM | 2 | 0.674 | 0.825 |
| IMD Lodhi Road, Delhi - IITM | 2 | 2.372 | 2.557 |
| ITO, Delhi - CPCB | 2 | 1.666 | 1.699 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 1.08 | 1.087 |
| JNU, Delhi - DPCC | 2 | 6.11 | 6.11 |
| Jahangirpuri, Delhi - DPCC | 2 | 3.837 | 4.195 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 1.755 | 2.082 |
| Jharoda Kalan, Delhi-DPCC | 2 | 6.503 | 6.555 |
| Karala, Delhi-DPCC | 2 | 1.289 | 1.29 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 3.021 | 3.582 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 1.452 | 1.661 |
| Lodhi Road, Delhi - IITM | 2 | 2.067 | 2.282 |
| Loni, Ghaziabad - UPPCB | 2 | 7.807 | 7.873 |
| Maidan Garhi, Delhi-DPCC | 2 | 3.054 | 3.103 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 3.512 | 4.064 |
| Mandir Marg, Delhi - DPCC | 2 | 1.383 | 1.646 |
| Mundka, Delhi - DPCC | 2 | 5.214 | 5.219 |
| NIH Narela, Delhi - DPCC | 2 | 1.58 | 1.624 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 0.957 | 0.964 |
| NSIT Dwarka, Delhi - CPCB | 2 | 6.486 | 6.494 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 1.859 | 2.01 |
| Najafgarh, Delhi - DPCC | 2 | 3.414 | 4.322 |
| Nangloi, Delhi-DPCC | 2 | 1.072 | 1.228 |
| Narela, Delhi - DPCC | 2 | 4.511 | 5.104 |
| Nehru Nagar, Delhi - DPCC | 2 | 0.792 | 0.793 |
| New Industrial Town, Faridabad - HSPCB | 2 | 1.154 | 1.297 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 3.837 | 4.195 |
| North Campus, DU, Delhi - IITM | 2 | 8.439 | 8.495 |
| Okhla Phase-2, Delhi - DPCC | 2 | 0.736 | 0.875 |
| Patparganj, Delhi - DPCC | 2 | 2.289 | 2.896 |
| Punjabi Bagh, Delhi - DPCC | 2 | 14.675 | 15.083 |
| Pusa, Delhi - DPCC | 2 | 5.333 | 5.377 |
| Pusa, Delhi - IITM | 2 | 2.459 | 2.489 |
| R K Puram, Delhi - DPCC | 2 | 1.929 | 1.991 |
| Rauni, Greater Noida-UPPCB | 2 | 2.932 | 2.975 |
| Rohini, Delhi - DPCC | 2 | 10.178 | 10.267 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 1.087 | 1.209 |
| Sector 11, Faridabad - HSPCB | 2 | 3.099 | 3.239 |
| Sector 30, Faridabad - HSPCB | 2 | 1.119 | 1.25 |
| Sector-1, Noida - UPPCB | 2 | 0.535 | 0.58 |
| Sector-110, Noida-UPPCB | 2 | 2.398 | 2.399 |
| Sector-116, Noida - UPPCB | 2 | 1.236 | 1.461 |
| Sector-125, Noida - UPPCB | 2 | 1.967 | 1.967 |
| Sector-143, Noida-UPPCB | 2 | 3.698 | 3.705 |
| Sector-150, Noida-UPPCB | 2 | 1.118 | 1.118 |
| Sector-39, Noida-UPPCB | 2 | 0.609 | 0.687 |
| Sector-51, Gurugram - HSPCB | 2 | 4.386 | 4.688 |
| Sector-62, Noida - IITM | 2 | 4.173 | 4.373 |
| Shadipur, Delhi - CPCB | 2 | 0.612 | 0.813 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 0.435 | 0.579 |
| Sirifort, Delhi - CPCB | 2 | 0.361 | 0.373 |
| Sonia Vihar, Delhi - DPCC | 2 | 0.32 | 0.322 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 10.19 | 13.597 |
| Talkatora Garden, Delhi - DPCC | 2 | 2.153 | 2.939 |
| Teri Gram, Gurugram - HSPCB | 2 | 0.84 | 0.903 |
| Tikri Kalan, Delhi-DPCC | 2 | 6.308 | 7.563 |
| Uttam Nagar, Delhi-DPCC | 2 | 1.316 | 1.666 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 2.397 | 2.878 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 3.798 | 4.451 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 18.25 | 18.536 |
| Vivek Vihar, Delhi - DPCC | 2 | 3.356 | 3.387 |
| Wave City, Ghaziabad - UPPCB | 2 | 0.277 | 0.279 |
| Wazirpur, Delhi - DPCC | 2 | 6.196 | 6.62 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** skipped | **Samples:** 534 (train: 0, test: 178)

Training skipped: Need at least 20 training samples and one test sample; got 0 train and 178 test.

