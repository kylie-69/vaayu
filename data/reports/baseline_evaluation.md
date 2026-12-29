# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 178
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 178 | 1.989 | 2.717 |
| rolling_mean_3 | 178 | 3.526 | 4.59 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 6 | 2 | 3.0 | 6.0 |
| Anand Vihar, Delhi - DPCC | 6 | 2 | 2.0 | 3.5 |
| Ashok Vihar, Delhi - DPCC | 6 | 2 | 3.5 | 5.833 |
| Aya Nagar, Delhi - IITM | 6 | 2 | 4.5 | 7.0 |
| Badarpur, Delhi-DPCC | 6 | 2 | 0.5 | 0.833 |
| Bawana, Delhi - DPCC | 6 | 2 | 3.0 | 5.333 |
| Burari Crossing, Delhi - IITM | 6 | 2 | 3.0 | 5.833 |
| Burari, Delhi-DPCC | 6 | 2 | 1.0 | 1.833 |
| CRRI Mathura Road, Delhi - IITM | 6 | 2 | 5.0 | 8.667 |
| Cantonment Area, Delhi - DPCC | 6 | 2 | 2.0 | 4.0 |
| Chandni Chowk, Delhi - IITM | 6 | 2 | 0.0 | 0.5 |
| Chhawla, Delhi-DPCC | 6 | 2 | 1.0 | 2.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 6 | 2 | 3.5 | 5.667 |
| DTU, Delhi - CPCB | 6 | 2 | 3.5 | 5.833 |
| Dasna Dehat, Ghaziabad-UPPCB | 6 | 2 | 1.5 | 2.0 |
| Duhai, Ghaziabad-UPPCB | 6 | 2 | 0.5 | 0.5 |
| Dwarka-Sector 8, Delhi - DPCC | 6 | 2 | 3.5 | 7.0 |
| Gaur Yamuna City, Greater Noida-UPPCB | 6 | 2 | 0.5 | 1.5 |
| Gautam Buddha University, Greater Noida-UPPCB | 6 | 2 | 1.5 | 1.167 |
| Ghodi Bachheda, Greater Noida-UPPCB | 6 | 2 | 0.5 | 2.5 |
| Ghoga, Delhi-DPCC | 6 | 2 | 7.5 | 13.333 |
| Ghummanhera, Delhi-DPCC | 6 | 2 | 1.5 | 2.5 |
| Govindpuram, Ghaziabad - UPPCB | 6 | 2 | 1.0 | 2.0 |
| IGI Airport (T3), Delhi - IITM | 6 | 2 | 0.5 | 1.0 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 6 | 2 | 2.5 | 4.833 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 6 | 2 | 0.5 | 0.833 |
| IIT Delhi, Delhi - IITM | 6 | 2 | 2.0 | 4.5 |
| IMD Lodhi Road, Delhi - IITM | 6 | 2 | 1.0 | 1.833 |
| ITO, Delhi - CPCB | 6 | 2 | 2.0 | 2.833 |
| Indirapuram, Ghaziabad - UPPCB | 6 | 2 | 1.0 | 2.833 |
| JNU, Delhi - DPCC | 6 | 2 | 4.0 | 6.667 |
| Jahangirpuri, Delhi - DPCC | 6 | 2 | 1.5 | 2.5 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 6 | 2 | 0.5 | 1.5 |
| Jharoda Kalan, Delhi-DPCC | 6 | 2 | 2.5 | 4.5 |
| Karala, Delhi-DPCC | 6 | 2 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 6 | 2 | 3.0 | 5.667 |
| Knowledge Park-III, Greater Noida - UPPCB | 6 | 2 | 1.0 | 2.167 |
| Lodhi Road, Delhi - IITM | 6 | 2 | 1.0 | 1.0 |
| Loni, Ghaziabad - UPPCB | 6 | 2 | 5.0 | 6.667 |
| Maidan Garhi, Delhi-DPCC | 6 | 2 | 2.0 | 3.167 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 6 | 2 | 3.5 | 6.5 |
| Mandir Marg, Delhi - DPCC | 6 | 2 | 2.0 | 3.667 |
| Mundka, Delhi - DPCC | 6 | 2 | 4.0 | 7.167 |
| NIH Narela, Delhi - DPCC | 6 | 2 | 0.5 | 1.0 |
| NISE Gwal Pahari, Gurugram - IITM | 6 | 2 | 1.5 | 3.0 |
| NSIT Dwarka, Delhi - CPCB | 6 | 2 | 1.0 | 3.167 |
| NSUT Jaffarpur, Delhi - DPCC | 6 | 2 | 1.5 | 2.5 |
| Najafgarh, Delhi - DPCC | 6 | 2 | 3.5 | 7.167 |
| Nangloi, Delhi-DPCC | 6 | 2 | 0.5 | 0.5 |
| Narela, Delhi - DPCC | 6 | 2 | 4.0 | 6.167 |
| Nehru Nagar, Delhi - DPCC | 6 | 2 | 2.0 | 2.833 |
| New Industrial Town, Faridabad - HSPCB | 6 | 2 | 0.0 | 0.5 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 6 | 2 | 1.5 | 2.0 |
| North Campus, DU, Delhi - IITM | 6 | 2 | 5.5 | 9.5 |
| Okhla Phase-2, Delhi - DPCC | 6 | 2 | 2.5 | 3.833 |
| Patparganj, Delhi - DPCC | 6 | 2 | 2.5 | 5.5 |
| Punjabi Bagh, Delhi - DPCC | 6 | 2 | 4.0 | 8.167 |
| Pusa, Delhi - DPCC | 6 | 2 | 2.0 | 1.833 |
| Pusa, Delhi - IITM | 6 | 2 | 1.5 | 2.833 |
| R K Puram, Delhi - DPCC | 6 | 2 | 1.5 | 2.833 |
| Rauni, Greater Noida-UPPCB | 6 | 2 | 0.0 | 0.167 |
| Rohini, Delhi - DPCC | 6 | 2 | 3.0 | 5.333 |
| Sanjay Nagar, Ghaziabad - UPPCB | 6 | 2 | 0.0 | 0.0 |
| Sector 11, Faridabad - HSPCB | 6 | 2 | 1.5 | 2.5 |
| Sector 30, Faridabad - HSPCB | 6 | 2 | 0.5 | 1.0 |
| Sector-1, Noida - UPPCB | 6 | 2 | 0.5 | 1.0 |
| Sector-110, Noida-UPPCB | 6 | 2 | 0.5 | 1.0 |
| Sector-116, Noida - UPPCB | 6 | 2 | 1.0 | 1.833 |
| Sector-125, Noida - UPPCB | 6 | 2 | 0.5 | 0.667 |
| Sector-143, Noida-UPPCB | 6 | 2 | 1.5 | 3.0 |
| Sector-150, Noida-UPPCB | 6 | 2 | 0.5 | 1.0 |
| Sector-39, Noida-UPPCB | 6 | 2 | 0.0 | 0.167 |
| Sector-51, Gurugram - HSPCB | 6 | 2 | 3.0 | 6.0 |
| Sector-62, Noida - IITM | 6 | 2 | 3.5 | 5.833 |
| Shadipur, Delhi - CPCB | 6 | 2 | 0.5 | 1.167 |
| Shiv Nadar University, Greater Noida-UPPCB | 6 | 2 | 0.5 | 0.333 |
| Sirifort, Delhi - CPCB | 6 | 2 | 2.0 | 4.5 |
| Sonia Vihar, Delhi - DPCC | 6 | 2 | 2.0 | 3.5 |
| Sri Aurobindo Marg, Delhi - DPCC | 6 | 2 | 2.5 | 5.0 |
| Talkatora Garden, Delhi - DPCC | 6 | 2 | 2.0 | 3.333 |
| Teri Gram, Gurugram - HSPCB | 6 | 2 | 0.5 | 0.833 |
| Tikri Kalan, Delhi-DPCC | 6 | 2 | 3.5 | 3.667 |
| Uttam Nagar, Delhi-DPCC | 6 | 2 | 1.5 | 2.667 |
| Vasundhara Enclave, Delhi - DPCC | 6 | 2 | 1.0 | 0.667 |
| Vasundhara, Ghaziabad - UPPCB | 6 | 2 | 3.0 | 7.0 |
| Vikas Sadan, Gurugram - HSPCB | 6 | 2 | 8.0 | 14.667 |
| Vivek Vihar, Delhi - DPCC | 6 | 2 | 2.0 | 2.667 |
| Wave City, Ghaziabad - UPPCB | 6 | 2 | 0.5 | 0.833 |
| Wazirpur, Delhi - DPCC | 6 | 2 | 3.0 | 5.0 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

