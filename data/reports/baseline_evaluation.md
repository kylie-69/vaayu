# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 178
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 178 | 2.433 | 3.111 |
| rolling_mean_3 | 178 | 4.485 | 5.54 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 8 | 2 | 4.0 | 7.667 |
| Anand Vihar, Delhi - DPCC | 8 | 2 | 3.0 | 5.667 |
| Ashok Vihar, Delhi - DPCC | 8 | 2 | 1.5 | 4.333 |
| Aya Nagar, Delhi - IITM | 8 | 2 | 1.0 | 4.833 |
| Badarpur, Delhi-DPCC | 8 | 2 | 2.0 | 2.833 |
| Bawana, Delhi - DPCC | 8 | 2 | 2.5 | 5.5 |
| Burari Crossing, Delhi - IITM | 8 | 2 | 4.5 | 7.833 |
| Burari, Delhi-DPCC | 8 | 2 | 1.0 | 2.0 |
| CRRI Mathura Road, Delhi - IITM | 8 | 2 | 5.0 | 10.667 |
| Cantonment Area, Delhi - DPCC | 8 | 2 | 4.0 | 6.667 |
| Chandni Chowk, Delhi - IITM | 8 | 2 | 0.5 | 0.833 |
| Chhawla, Delhi-DPCC | 8 | 2 | 1.5 | 2.833 |
| Commonwealth Sports Complex, Delhi - DPCC | 8 | 2 | 4.5 | 8.667 |
| DTU, Delhi - CPCB | 8 | 2 | 2.5 | 6.0 |
| Dasna Dehat, Ghaziabad-UPPCB | 8 | 2 | 2.0 | 3.833 |
| Duhai, Ghaziabad-UPPCB | 8 | 2 | 0.5 | 1.0 |
| Dwarka-Sector 8, Delhi - DPCC | 8 | 2 | 4.0 | 7.833 |
| Gaur Yamuna City, Greater Noida-UPPCB | 8 | 2 | 0.5 | 0.667 |
| Gautam Buddha University, Greater Noida-UPPCB | 8 | 2 | 1.0 | 1.833 |
| Ghodi Bachheda, Greater Noida-UPPCB | 8 | 2 | 0.5 | 0.667 |
| Ghoga, Delhi-DPCC | 8 | 2 | 5.5 | 8.667 |
| Ghummanhera, Delhi-DPCC | 8 | 2 | 2.5 | 4.667 |
| Govindpuram, Ghaziabad - UPPCB | 8 | 2 | 1.0 | 2.0 |
| IGI Airport (T3), Delhi - IITM | 8 | 2 | 0.5 | 1.333 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 8 | 2 | 2.5 | 4.0 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 8 | 2 | 0.5 | 1.0 |
| IIT Delhi, Delhi - IITM | 8 | 2 | 5.5 | 8.5 |
| IMD Lodhi Road, Delhi - IITM | 8 | 2 | 1.0 | 2.0 |
| ITO, Delhi - CPCB | 8 | 2 | 1.0 | 2.667 |
| Indirapuram, Ghaziabad - UPPCB | 8 | 2 | 0.0 | 0.667 |
| JNU, Delhi - DPCC | 8 | 2 | 6.0 | 10.0 |
| Jahangirpuri, Delhi - DPCC | 8 | 2 | 3.5 | 5.333 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 8 | 2 | 3.5 | 4.667 |
| Jharoda Kalan, Delhi-DPCC | 8 | 2 | 2.0 | 4.833 |
| Karala, Delhi-DPCC | 8 | 2 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 8 | 2 | 3.0 | 6.333 |
| Knowledge Park-III, Greater Noida - UPPCB | 8 | 2 | 0.5 | 1.167 |
| Lodhi Road, Delhi - IITM | 8 | 2 | 1.5 | 3.167 |
| Loni, Ghaziabad - UPPCB | 8 | 2 | 2.0 | 6.667 |
| Maidan Garhi, Delhi-DPCC | 8 | 2 | 2.0 | 4.0 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 8 | 2 | 5.0 | 8.833 |
| Mandir Marg, Delhi - DPCC | 8 | 2 | 4.5 | 7.167 |
| Mundka, Delhi - DPCC | 8 | 2 | 3.0 | 7.0 |
| NIH Narela, Delhi - DPCC | 8 | 2 | 1.0 | 1.5 |
| NISE Gwal Pahari, Gurugram - IITM | 8 | 2 | 2.0 | 3.833 |
| NSIT Dwarka, Delhi - CPCB | 8 | 2 | 0.5 | 0.833 |
| NSUT Jaffarpur, Delhi - DPCC | 8 | 2 | 2.0 | 3.833 |
| Najafgarh, Delhi - DPCC | 8 | 2 | 3.5 | 7.667 |
| Nangloi, Delhi-DPCC | 8 | 2 | 1.0 | 0.833 |
| Narela, Delhi - DPCC | 8 | 2 | 4.0 | 8.0 |
| Nehru Nagar, Delhi - DPCC | 8 | 2 | 3.0 | 5.0 |
| New Industrial Town, Faridabad - HSPCB | 8 | 2 | 0.5 | 0.833 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 8 | 2 | 3.0 | 5.167 |
| North Campus, DU, Delhi - IITM | 8 | 2 | 5.5 | 11.667 |
| Okhla Phase-2, Delhi - DPCC | 8 | 2 | 5.0 | 8.167 |
| Patparganj, Delhi - DPCC | 8 | 2 | 4.5 | 7.667 |
| Punjabi Bagh, Delhi - DPCC | 8 | 2 | 3.5 | 5.167 |
| Pusa, Delhi - DPCC | 8 | 2 | 3.5 | 3.833 |
| Pusa, Delhi - IITM | 8 | 2 | 1.5 | 2.667 |
| R K Puram, Delhi - DPCC | 8 | 2 | 4.0 | 6.5 |
| Rauni, Greater Noida-UPPCB | 8 | 2 | 0.5 | 0.833 |
| Rohini, Delhi - DPCC | 8 | 2 | 3.0 | 6.0 |
| Sanjay Nagar, Ghaziabad - UPPCB | 8 | 2 | 1.0 | 1.333 |
| Sector 11, Faridabad - HSPCB | 8 | 2 | 1.0 | 2.5 |
| Sector 30, Faridabad - HSPCB | 8 | 2 | 0.5 | 0.333 |
| Sector-1, Noida - UPPCB | 8 | 2 | 1.0 | 1.833 |
| Sector-110, Noida-UPPCB | 8 | 2 | 0.5 | 1.0 |
| Sector-116, Noida - UPPCB | 8 | 2 | 0.5 | 1.5 |
| Sector-125, Noida - UPPCB | 8 | 2 | 0.5 | 1.0 |
| Sector-143, Noida-UPPCB | 8 | 2 | 2.0 | 3.5 |
| Sector-150, Noida-UPPCB | 8 | 2 | 0.5 | 1.0 |
| Sector-39, Noida-UPPCB | 8 | 2 | 1.0 | 1.333 |
| Sector-51, Gurugram - HSPCB | 8 | 2 | 3.0 | 5.667 |
| Sector-62, Noida - IITM | 8 | 2 | 5.5 | 9.667 |
| Shadipur, Delhi - CPCB | 8 | 2 | 1.5 | 2.333 |
| Shiv Nadar University, Greater Noida-UPPCB | 8 | 2 | 0.5 | 1.0 |
| Sirifort, Delhi - CPCB | 8 | 2 | 3.0 | 5.333 |
| Sonia Vihar, Delhi - DPCC | 8 | 2 | 4.0 | 6.667 |
| Sri Aurobindo Marg, Delhi - DPCC | 8 | 2 | 5.0 | 8.167 |
| Talkatora Garden, Delhi - DPCC | 8 | 2 | 4.5 | 7.167 |
| Teri Gram, Gurugram - HSPCB | 8 | 2 | 1.0 | 1.833 |
| Tikri Kalan, Delhi-DPCC | 8 | 2 | 7.5 | 13.333 |
| Uttam Nagar, Delhi-DPCC | 8 | 2 | 1.5 | 3.0 |
| Vasundhara Enclave, Delhi - DPCC | 8 | 2 | 3.0 | 3.0 |
| Vasundhara, Ghaziabad - UPPCB | 8 | 2 | 1.5 | 3.833 |
| Vikas Sadan, Gurugram - HSPCB | 8 | 2 | 4.5 | 11.5 |
| Vivek Vihar, Delhi - DPCC | 8 | 2 | 5.0 | 8.333 |
| Wave City, Ghaziabad - UPPCB | 8 | 2 | 0.5 | 1.0 |
| Wazirpur, Delhi - DPCC | 8 | 2 | 2.5 | 5.167 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

