# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 178
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 178 | 2.489 | 3.179 |
| rolling_mean_3 | 178 | 4.734 | 5.843 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 9 | 2 | 4.5 | 8.5 |
| Anand Vihar, Delhi - DPCC | 9 | 2 | 3.0 | 6.0 |
| Ashok Vihar, Delhi - DPCC | 9 | 2 | 1.0 | 2.833 |
| Aya Nagar, Delhi - IITM | 9 | 2 | 1.0 | 1.833 |
| Badarpur, Delhi-DPCC | 9 | 2 | 2.5 | 4.167 |
| Bawana, Delhi - DPCC | 9 | 2 | 4.0 | 6.667 |
| Burari Crossing, Delhi - IITM | 9 | 2 | 6.0 | 10.167 |
| Burari, Delhi-DPCC | 9 | 2 | 0.5 | 1.5 |
| CRRI Mathura Road, Delhi - IITM | 9 | 2 | 3.5 | 8.833 |
| Cantonment Area, Delhi - DPCC | 9 | 2 | 4.0 | 7.667 |
| Chandni Chowk, Delhi - IITM | 9 | 2 | 0.5 | 1.0 |
| Chhawla, Delhi-DPCC | 9 | 2 | 1.5 | 3.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 9 | 2 | 4.5 | 9.0 |
| DTU, Delhi - CPCB | 9 | 2 | 2.5 | 5.333 |
| Dasna Dehat, Ghaziabad-UPPCB | 9 | 2 | 1.0 | 3.0 |
| Duhai, Ghaziabad-UPPCB | 9 | 2 | 1.0 | 1.5 |
| Dwarka-Sector 8, Delhi - DPCC | 9 | 2 | 4.5 | 8.5 |
| Gaur Yamuna City, Greater Noida-UPPCB | 9 | 2 | 0.5 | 0.833 |
| Gautam Buddha University, Greater Noida-UPPCB | 9 | 2 | 2.0 | 2.833 |
| Ghodi Bachheda, Greater Noida-UPPCB | 9 | 2 | 0.5 | 0.833 |
| Ghoga, Delhi-DPCC | 9 | 2 | 5.0 | 6.5 |
| Ghummanhera, Delhi-DPCC | 9 | 2 | 2.0 | 4.5 |
| Govindpuram, Ghaziabad - UPPCB | 9 | 2 | 0.5 | 1.5 |
| IGI Airport (T3), Delhi - IITM | 9 | 2 | 0.5 | 1.167 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 9 | 2 | 4.5 | 6.5 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 9 | 2 | 0.5 | 1.0 |
| IIT Delhi, Delhi - IITM | 9 | 2 | 5.5 | 10.333 |
| IMD Lodhi Road, Delhi - IITM | 9 | 2 | 0.5 | 1.5 |
| ITO, Delhi - CPCB | 9 | 2 | 1.0 | 2.167 |
| Indirapuram, Ghaziabad - UPPCB | 9 | 2 | 0.0 | 0.167 |
| JNU, Delhi - DPCC | 9 | 2 | 7.5 | 12.833 |
| Jahangirpuri, Delhi - DPCC | 9 | 2 | 4.0 | 7.0 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 9 | 2 | 4.5 | 7.333 |
| Jharoda Kalan, Delhi-DPCC | 9 | 2 | 1.5 | 3.833 |
| Karala, Delhi-DPCC | 9 | 2 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 9 | 2 | 3.0 | 6.167 |
| Knowledge Park-III, Greater Noida - UPPCB | 9 | 2 | 0.5 | 1.0 |
| Lodhi Road, Delhi - IITM | 9 | 2 | 1.0 | 2.667 |
| Loni, Ghaziabad - UPPCB | 9 | 2 | 1.0 | 3.833 |
| Maidan Garhi, Delhi-DPCC | 9 | 2 | 2.0 | 4.0 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 9 | 2 | 5.5 | 10.167 |
| Mandir Marg, Delhi - DPCC | 9 | 2 | 4.5 | 8.5 |
| Mundka, Delhi - DPCC | 9 | 2 | 3.0 | 6.333 |
| NIH Narela, Delhi - DPCC | 9 | 2 | 2.0 | 2.833 |
| NISE Gwal Pahari, Gurugram - IITM | 9 | 2 | 1.5 | 3.5 |
| NSIT Dwarka, Delhi - CPCB | 9 | 2 | 0.5 | 0.833 |
| NSUT Jaffarpur, Delhi - DPCC | 9 | 2 | 3.0 | 5.0 |
| Najafgarh, Delhi - DPCC | 9 | 2 | 2.0 | 5.833 |
| Nangloi, Delhi-DPCC | 9 | 2 | 1.0 | 1.667 |
| Narela, Delhi - DPCC | 9 | 2 | 3.5 | 7.5 |
| Nehru Nagar, Delhi - DPCC | 9 | 2 | 4.0 | 6.667 |
| New Industrial Town, Faridabad - HSPCB | 9 | 2 | 0.5 | 1.0 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 9 | 2 | 3.0 | 5.833 |
| North Campus, DU, Delhi - IITM | 9 | 2 | 5.0 | 10.833 |
| Okhla Phase-2, Delhi - DPCC | 9 | 2 | 5.5 | 10.0 |
| Patparganj, Delhi - DPCC | 9 | 2 | 4.5 | 8.667 |
| Punjabi Bagh, Delhi - DPCC | 9 | 2 | 6.5 | 8.833 |
| Pusa, Delhi - DPCC | 9 | 2 | 4.5 | 7.0 |
| Pusa, Delhi - IITM | 9 | 2 | 2.5 | 3.833 |
| R K Puram, Delhi - DPCC | 9 | 2 | 4.5 | 8.167 |
| Rauni, Greater Noida-UPPCB | 9 | 2 | 0.0 | 0.5 |
| Rohini, Delhi - DPCC | 9 | 2 | 2.0 | 4.0 |
| Sanjay Nagar, Ghaziabad - UPPCB | 9 | 2 | 1.0 | 1.833 |
| Sector 11, Faridabad - HSPCB | 9 | 2 | 1.5 | 2.667 |
| Sector 30, Faridabad - HSPCB | 9 | 2 | 0.0 | 0.333 |
| Sector-1, Noida - UPPCB | 9 | 2 | 1.5 | 2.5 |
| Sector-110, Noida-UPPCB | 9 | 2 | 1.0 | 1.5 |
| Sector-116, Noida - UPPCB | 9 | 2 | 0.5 | 0.833 |
| Sector-125, Noida - UPPCB | 9 | 2 | 1.0 | 1.5 |
| Sector-143, Noida-UPPCB | 9 | 2 | 1.5 | 3.333 |
| Sector-150, Noida-UPPCB | 9 | 2 | 0.5 | 1.0 |
| Sector-39, Noida-UPPCB | 9 | 2 | 1.0 | 1.833 |
| Sector-51, Gurugram - HSPCB | 9 | 2 | 4.5 | 7.333 |
| Sector-62, Noida - IITM | 9 | 2 | 6.0 | 11.167 |
| Shadipur, Delhi - CPCB | 9 | 2 | 1.5 | 2.833 |
| Shiv Nadar University, Greater Noida-UPPCB | 9 | 2 | 0.5 | 1.0 |
| Sirifort, Delhi - CPCB | 9 | 2 | 3.5 | 6.333 |
| Sonia Vihar, Delhi - DPCC | 9 | 2 | 4.5 | 8.167 |
| Sri Aurobindo Marg, Delhi - DPCC | 9 | 2 | 5.0 | 9.5 |
| Talkatora Garden, Delhi - DPCC | 9 | 2 | 4.0 | 8.0 |
| Teri Gram, Gurugram - HSPCB | 9 | 2 | 1.0 | 2.0 |
| Tikri Kalan, Delhi-DPCC | 9 | 2 | 4.5 | 11.833 |
| Uttam Nagar, Delhi-DPCC | 9 | 2 | 1.0 | 2.5 |
| Vasundhara Enclave, Delhi - DPCC | 9 | 2 | 2.5 | 3.5 |
| Vasundhara, Ghaziabad - UPPCB | 9 | 2 | 1.5 | 3.167 |
| Vikas Sadan, Gurugram - HSPCB | 9 | 2 | 0.5 | 4.5 |
| Vivek Vihar, Delhi - DPCC | 9 | 2 | 4.5 | 9.167 |
| Wave City, Ghaziabad - UPPCB | 9 | 2 | 1.5 | 2.0 |
| Wazirpur, Delhi - DPCC | 9 | 2 | 3.0 | 5.5 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

