# VAAYU fixed-horizon AQI forecast evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/processed/fixed_horizon_aqi_dataset.csv`
**Overall status:** evaluated

## +1 hour

**Status:** evaluated | **Samples:** 801 (train: 623, test: 178)

| Model | Samples | MAE | RMSE |
|---|---:|---:|---:|
| random_forest | 178 | 3.286 | 4.543 |
| persistence | 178 | 4.584 | 5.71 |

### Permutation feature importance

Positive MAE increase means shuffling that feature worsened test predictions. This is not causal evidence.

| Feature | MAE increase | Variation |
|---|---:|---:|
| origin_aqi | 69.523 | 1.504 |
| forecast_lead_minutes | 0.0106 | 0.0042 |
| weather_grid_latitude | 0.0 | 0.0 |
| weather_grid_longitude | -0.0 | 0.0 |
| forecast_temperature_2m | 0.0 | 0.0 |
| forecast_relative_humidity_2m | 0.0 | 0.0 |
| forecast_dew_point_2m | -0.0 | 0.0 |
| forecast_wind_direction_10m | -0.0 | 0.0 |
| forecast_surface_pressure | -0.0 | 0.0 |
| forecast_precipitation | -0.0 | 0.0 |

### Test error by station

| Station ID | Samples | MAE | RMSE |
|---|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 9.593 | 9.604 |
| Anand Vihar, Delhi - DPCC | 2 | 1.275 | 1.363 |
| Ashok Vihar, Delhi - DPCC | 2 | 5.817 | 6.254 |
| Aya Nagar, Delhi - IITM | 2 | 3.054 | 3.12 |
| Badarpur, Delhi-DPCC | 2 | 2.736 | 2.984 |
| Bawana, Delhi - DPCC | 2 | 1.299 | 1.367 |
| Burari Crossing, Delhi - IITM | 2 | 2.653 | 2.688 |
| Burari, Delhi-DPCC | 2 | 0.376 | 0.381 |
| CRRI Mathura Road, Delhi - IITM | 2 | 5.62 | 5.62 |
| Cantonment Area, Delhi - DPCC | 2 | 3.547 | 3.887 |
| Chandni Chowk, Delhi - IITM | 2 | 4.002 | 4.122 |
| Chhawla, Delhi-DPCC | 2 | 3.74 | 3.76 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 8.996 | 9.02 |
| DTU, Delhi - CPCB | 2 | 1.855 | 2.04 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 2.093 | 2.228 |
| Duhai, Ghaziabad-UPPCB | 2 | 1.864 | 2.483 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 4.48 | 4.486 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 0.691 | 0.73 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 1.628 | 1.781 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 4.072 | 4.111 |
| Ghoga, Delhi-DPCC | 2 | 3.148 | 4.06 |
| Ghummanhera, Delhi-DPCC | 2 | 3.406 | 4.103 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 2.83 | 2.884 |
| IGI Airport (T3), Delhi - IITM | 2 | 2.348 | 2.633 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 2.096 | 2.487 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 0.299 | 0.318 |
| IIT Delhi, Delhi - IITM | 2 | 4.197 | 4.81 |
| IMD Lodhi Road, Delhi - IITM | 2 | 1.905 | 1.905 |
| ITO, Delhi - CPCB | 2 | 0.753 | 0.897 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 1.935 | 2.289 |
| JNU, Delhi - DPCC | 2 | 8.258 | 9.227 |
| Jahangirpuri, Delhi - DPCC | 2 | 6.1 | 6.484 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 1.629 | 1.678 |
| Jharoda Kalan, Delhi-DPCC | 2 | 8.52 | 8.619 |
| Karala, Delhi-DPCC | 2 | 1.579 | 1.579 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 2.775 | 3.07 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 2.613 | 2.614 |
| Lodhi Road, Delhi - IITM | 2 | 2.049 | 2.12 |
| Loni, Ghaziabad - UPPCB | 2 | 3.561 | 3.74 |
| Maidan Garhi, Delhi-DPCC | 2 | 1.306 | 1.462 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 8.483 | 9.156 |
| Mandir Marg, Delhi - DPCC | 2 | 4.352 | 4.446 |
| Mundka, Delhi - DPCC | 2 | 3.76 | 3.98 |
| NIH Narela, Delhi - DPCC | 2 | 0.655 | 0.657 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 0.132 | 0.181 |
| NSIT Dwarka, Delhi - CPCB | 2 | 3.98 | 4.011 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 2.012 | 2.049 |
| Najafgarh, Delhi - DPCC | 2 | 5.803 | 5.816 |
| Nangloi, Delhi-DPCC | 2 | 1.303 | 1.62 |
| Narela, Delhi - DPCC | 2 | 4.338 | 4.374 |
| Nehru Nagar, Delhi - DPCC | 2 | 1.403 | 1.554 |
| New Industrial Town, Faridabad - HSPCB | 2 | 1.162 | 1.163 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 5.6 | 5.852 |
| North Campus, DU, Delhi - IITM | 2 | 10.769 | 11.01 |
| Okhla Phase-2, Delhi - DPCC | 2 | 2.875 | 3.846 |
| Patparganj, Delhi - DPCC | 2 | 4.265 | 4.35 |
| Punjabi Bagh, Delhi - DPCC | 2 | 2.312 | 2.959 |
| Pusa, Delhi - DPCC | 2 | 3.719 | 3.798 |
| Pusa, Delhi - IITM | 2 | 0.712 | 0.945 |
| R K Puram, Delhi - DPCC | 2 | 3.812 | 4.093 |
| Rauni, Greater Noida-UPPCB | 2 | 2.735 | 2.737 |
| Rohini, Delhi - DPCC | 2 | 7.317 | 7.833 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 1.794 | 1.859 |
| Sector 11, Faridabad - HSPCB | 2 | 1.662 | 1.935 |
| Sector 30, Faridabad - HSPCB | 2 | 0.425 | 0.485 |
| Sector-1, Noida - UPPCB | 2 | 1.126 | 1.209 |
| Sector-110, Noida-UPPCB | 2 | 1.499 | 1.582 |
| Sector-116, Noida - UPPCB | 2 | 0.216 | 0.266 |
| Sector-125, Noida - UPPCB | 2 | 1.805 | 1.877 |
| Sector-143, Noida-UPPCB | 2 | 5.463 | 6.14 |
| Sector-150, Noida-UPPCB | 2 | 2.117 | 2.168 |
| Sector-39, Noida-UPPCB | 2 | 1.059 | 1.157 |
| Sector-51, Gurugram - HSPCB | 2 | 3.193 | 3.511 |
| Sector-62, Noida - IITM | 2 | 3.798 | 3.827 |
| Shadipur, Delhi - CPCB | 2 | 1.113 | 1.139 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 1.409 | 1.43 |
| Sirifort, Delhi - CPCB | 2 | 1.544 | 1.596 |
| Sonia Vihar, Delhi - DPCC | 2 | 1.596 | 1.999 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 3.866 | 4.184 |
| Talkatora Garden, Delhi - DPCC | 2 | 4.78 | 5.459 |
| Teri Gram, Gurugram - HSPCB | 2 | 2.738 | 3.226 |
| Tikri Kalan, Delhi-DPCC | 2 | 8.336 | 8.336 |
| Uttam Nagar, Delhi-DPCC | 2 | 0.537 | 0.673 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 0.985 | 1.005 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 1.38 | 1.479 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 18.226 | 18.741 |
| Vivek Vihar, Delhi - DPCC | 2 | 4.312 | 4.372 |
| Wave City, Ghaziabad - UPPCB | 2 | 0.441 | 0.459 |
| Wazirpur, Delhi - DPCC | 2 | 4.817 | 5.837 |

### Limitations

- Only forecast-vintage weather fields and AQI available at forecast issuance are used as inputs.
- Targets are observed station AQI values matched to forecast valid times within the dataset-builder tolerance.
- The forecast archive currently uses a shared central-Delhi weather grid for all stations.
- Metrics are provisional until enough real observations cover multiple stations, seasons, and pollution conditions.

## +3 hour

**Status:** skipped | **Samples:** 623 (train: 0, test: 178)

Training skipped: Need at least 20 training samples and one test sample; got 0 train and 178 test.

