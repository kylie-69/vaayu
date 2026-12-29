# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 178
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 178 | 2.32 | 3.073 |
| rolling_mean_3 | 178 | 4.077 | 5.19 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 7 | 2 | 4.0 | 7.0 |
| Anand Vihar, Delhi - DPCC | 7 | 2 | 3.0 | 4.833 |
| Ashok Vihar, Delhi - DPCC | 7 | 2 | 2.5 | 5.667 |
| Aya Nagar, Delhi - IITM | 7 | 2 | 3.5 | 7.5 |
| Badarpur, Delhi-DPCC | 7 | 2 | 1.0 | 1.5 |
| Bawana, Delhi - DPCC | 7 | 2 | 3.0 | 5.667 |
| Burari Crossing, Delhi - IITM | 7 | 2 | 3.5 | 6.5 |
| Burari, Delhi-DPCC | 7 | 2 | 1.0 | 2.0 |
| CRRI Mathura Road, Delhi - IITM | 7 | 2 | 6.0 | 10.5 |
| Cantonment Area, Delhi - DPCC | 7 | 2 | 3.0 | 5.0 |
| Chandni Chowk, Delhi - IITM | 7 | 2 | 0.5 | 0.667 |
| Chhawla, Delhi-DPCC | 7 | 2 | 1.5 | 2.5 |
| Commonwealth Sports Complex, Delhi - DPCC | 7 | 2 | 4.5 | 7.667 |
| DTU, Delhi - CPCB | 7 | 2 | 3.5 | 6.833 |
| Dasna Dehat, Ghaziabad-UPPCB | 7 | 2 | 2.0 | 3.333 |
| Duhai, Ghaziabad-UPPCB | 7 | 2 | 0.5 | 0.833 |
| Dwarka-Sector 8, Delhi - DPCC | 7 | 2 | 4.0 | 7.5 |
| Gaur Yamuna City, Greater Noida-UPPCB | 7 | 2 | 0.0 | 0.667 |
| Gautam Buddha University, Greater Noida-UPPCB | 7 | 2 | 0.5 | 1.333 |
| Ghodi Bachheda, Greater Noida-UPPCB | 7 | 2 | 0.0 | 0.833 |
| Ghoga, Delhi-DPCC | 7 | 2 | 8.5 | 12.333 |
| Ghummanhera, Delhi-DPCC | 7 | 2 | 2.5 | 3.833 |
| Govindpuram, Ghaziabad - UPPCB | 7 | 2 | 1.0 | 2.0 |
| IGI Airport (T3), Delhi - IITM | 7 | 2 | 1.0 | 1.5 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 7 | 2 | 1.0 | 3.667 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 7 | 2 | 0.5 | 1.0 |
| IIT Delhi, Delhi - IITM | 7 | 2 | 3.5 | 5.667 |
| IMD Lodhi Road, Delhi - IITM | 7 | 2 | 1.0 | 2.0 |
| ITO, Delhi - CPCB | 7 | 2 | 1.5 | 3.167 |
| Indirapuram, Ghaziabad - UPPCB | 7 | 2 | 0.5 | 1.667 |
| JNU, Delhi - DPCC | 7 | 2 | 4.0 | 7.833 |
| Jahangirpuri, Delhi - DPCC | 7 | 2 | 2.0 | 3.5 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 7 | 2 | 1.5 | 2.167 |
| Jharoda Kalan, Delhi-DPCC | 7 | 2 | 3.0 | 5.333 |
| Karala, Delhi-DPCC | 7 | 2 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 7 | 2 | 3.5 | 6.333 |
| Knowledge Park-III, Greater Noida - UPPCB | 7 | 2 | 0.5 | 1.667 |
| Lodhi Road, Delhi - IITM | 7 | 2 | 2.0 | 2.667 |
| Loni, Ghaziabad - UPPCB | 7 | 2 | 4.5 | 8.667 |
| Maidan Garhi, Delhi-DPCC | 7 | 2 | 2.0 | 3.833 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 7 | 2 | 4.0 | 7.333 |
| Mandir Marg, Delhi - DPCC | 7 | 2 | 3.0 | 4.833 |
| Mundka, Delhi - DPCC | 7 | 2 | 4.0 | 7.667 |
| NIH Narela, Delhi - DPCC | 7 | 2 | 0.5 | 1.0 |
| NISE Gwal Pahari, Gurugram - IITM | 7 | 2 | 2.0 | 3.5 |
| NSIT Dwarka, Delhi - CPCB | 7 | 2 | 0.0 | 1.5 |
| NSUT Jaffarpur, Delhi - DPCC | 7 | 2 | 2.0 | 3.333 |
| Najafgarh, Delhi - DPCC | 7 | 2 | 4.5 | 8.0 |
| Nangloi, Delhi-DPCC | 7 | 2 | 1.0 | 0.667 |
| Narela, Delhi - DPCC | 7 | 2 | 4.0 | 7.5 |
| Nehru Nagar, Delhi - DPCC | 7 | 2 | 2.0 | 3.833 |
| New Industrial Town, Faridabad - HSPCB | 7 | 2 | 0.5 | 0.667 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 7 | 2 | 2.5 | 3.667 |
| North Campus, DU, Delhi - IITM | 7 | 2 | 6.5 | 11.667 |
| Okhla Phase-2, Delhi - DPCC | 7 | 2 | 3.5 | 5.667 |
| Patparganj, Delhi - DPCC | 7 | 2 | 3.5 | 6.167 |
| Punjabi Bagh, Delhi - DPCC | 7 | 2 | 3.0 | 6.0 |
| Pusa, Delhi - DPCC | 7 | 2 | 2.5 | 1.167 |
| Pusa, Delhi - IITM | 7 | 2 | 1.0 | 2.5 |
| R K Puram, Delhi - DPCC | 7 | 2 | 3.0 | 4.333 |
| Rauni, Greater Noida-UPPCB | 7 | 2 | 0.5 | 0.5 |
| Rohini, Delhi - DPCC | 7 | 2 | 3.0 | 5.833 |
| Sanjay Nagar, Ghaziabad - UPPCB | 7 | 2 | 0.5 | 0.5 |
| Sector 11, Faridabad - HSPCB | 7 | 2 | 1.5 | 2.833 |
| Sector 30, Faridabad - HSPCB | 7 | 2 | 1.0 | 0.833 |
| Sector-1, Noida - UPPCB | 7 | 2 | 1.0 | 1.5 |
| Sector-110, Noida-UPPCB | 7 | 2 | 0.5 | 1.0 |
| Sector-116, Noida - UPPCB | 7 | 2 | 1.0 | 2.0 |
| Sector-125, Noida - UPPCB | 7 | 2 | 0.5 | 0.833 |
| Sector-143, Noida-UPPCB | 7 | 2 | 1.5 | 3.167 |
| Sector-150, Noida-UPPCB | 7 | 2 | 0.5 | 1.0 |
| Sector-39, Noida-UPPCB | 7 | 2 | 0.5 | 0.5 |
| Sector-51, Gurugram - HSPCB | 7 | 2 | 2.5 | 5.5 |
| Sector-62, Noida - IITM | 7 | 2 | 4.5 | 7.5 |
| Shadipur, Delhi - CPCB | 7 | 2 | 1.0 | 1.5 |
| Shiv Nadar University, Greater Noida-UPPCB | 7 | 2 | 0.5 | 0.833 |
| Sirifort, Delhi - CPCB | 7 | 2 | 2.5 | 4.667 |
| Sonia Vihar, Delhi - DPCC | 7 | 2 | 3.0 | 4.833 |
| Sri Aurobindo Marg, Delhi - DPCC | 7 | 2 | 3.5 | 6.0 |
| Talkatora Garden, Delhi - DPCC | 7 | 2 | 3.0 | 4.833 |
| Teri Gram, Gurugram - HSPCB | 7 | 2 | 1.0 | 1.5 |
| Tikri Kalan, Delhi-DPCC | 7 | 2 | 7.0 | 9.333 |
| Uttam Nagar, Delhi-DPCC | 7 | 2 | 1.5 | 3.0 |
| Vasundhara Enclave, Delhi - DPCC | 7 | 2 | 3.0 | 2.667 |
| Vasundhara, Ghaziabad - UPPCB | 7 | 2 | 2.0 | 5.167 |
| Vikas Sadan, Gurugram - HSPCB | 7 | 2 | 8.0 | 15.5 |
| Vivek Vihar, Delhi - DPCC | 7 | 2 | 4.0 | 5.5 |
| Wave City, Ghaziabad - UPPCB | 7 | 2 | 0.5 | 0.667 |
| Wazirpur, Delhi - DPCC | 7 | 2 | 2.5 | 5.167 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

