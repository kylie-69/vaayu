# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 89
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 89 | 1.697 | 2.18 |
| rolling_mean_3 | 89 | 3.172 | 4.049 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 5 | 1 | 2.0 | 5.333 |
| Anand Vihar, Delhi - DPCC | 5 | 1 | 2.0 | 3.333 |
| Ashok Vihar, Delhi - DPCC | 5 | 1 | 3.0 | 5.0 |
| Aya Nagar, Delhi - IITM | 5 | 1 | 3.0 | 5.0 |
| Badarpur, Delhi-DPCC | 5 | 1 | 1.0 | 1.0 |
| Bawana, Delhi - DPCC | 5 | 1 | 1.0 | 4.0 |
| Burari Crossing, Delhi - IITM | 5 | 1 | 3.0 | 5.667 |
| Burari, Delhi-DPCC | 5 | 1 | 1.0 | 1.667 |
| CRRI Mathura Road, Delhi - IITM | 5 | 1 | 4.0 | 7.667 |
| Cantonment Area, Delhi - DPCC | 5 | 1 | 2.0 | 4.0 |
| Chandni Chowk, Delhi - IITM | 5 | 1 | 0.0 | 0.667 |
| Chhawla, Delhi-DPCC | 5 | 1 | 1.0 | 2.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 5 | 1 | 3.0 | 4.667 |
| DTU, Delhi - CPCB | 5 | 1 | 4.0 | 5.333 |
| Dasna Dehat, Ghaziabad-UPPCB | 5 | 1 | 2.0 | 1.667 |
| Duhai, Ghaziabad-UPPCB | 5 | 1 | 0.0 | 0.0 |
| Dwarka-Sector 8, Delhi - DPCC | 5 | 1 | 3.0 | 6.667 |
| Gaur Yamuna City, Greater Noida-UPPCB | 5 | 1 | 1.0 | 2.0 |
| Gautam Buddha University, Greater Noida-UPPCB | 5 | 1 | 2.0 | 1.0 |
| Ghodi Bachheda, Greater Noida-UPPCB | 5 | 1 | 1.0 | 3.667 |
| Ghoga, Delhi-DPCC | 5 | 1 | 1.0 | 8.667 |
| Ghummanhera, Delhi-DPCC | 5 | 1 | 1.0 | 2.0 |
| Govindpuram, Ghaziabad - UPPCB | 5 | 1 | 1.0 | 2.0 |
| IGI Airport (T3), Delhi - IITM | 5 | 1 | 0.0 | 0.667 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 5 | 1 | 4.0 | 5.333 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 5 | 1 | 1.0 | 1.0 |
| IIT Delhi, Delhi - IITM | 5 | 1 | 2.0 | 4.667 |
| IMD Lodhi Road, Delhi - IITM | 5 | 1 | 1.0 | 1.667 |
| ITO, Delhi - CPCB | 5 | 1 | 2.0 | 2.333 |
| Indirapuram, Ghaziabad - UPPCB | 5 | 1 | 1.0 | 3.333 |
| JNU, Delhi - DPCC | 5 | 1 | 4.0 | 5.667 |
| Jahangirpuri, Delhi - DPCC | 5 | 1 | 2.0 | 2.333 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 5 | 1 | 1.0 | 2.0 |
| Jharoda Kalan, Delhi-DPCC | 5 | 1 | 2.0 | 4.0 |
| Karala, Delhi-DPCC | 5 | 1 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 5 | 1 | 2.0 | 5.0 |
| Knowledge Park-III, Greater Noida - UPPCB | 5 | 1 | 2.0 | 2.667 |
| Lodhi Road, Delhi - IITM | 5 | 1 | 0.0 | 0.0 |
| Loni, Ghaziabad - UPPCB | 5 | 1 | 4.0 | 4.333 |
| Maidan Garhi, Delhi-DPCC | 5 | 1 | 2.0 | 2.667 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 5 | 1 | 3.0 | 6.0 |
| Mandir Marg, Delhi - DPCC | 5 | 1 | 2.0 | 3.667 |
| Mundka, Delhi - DPCC | 5 | 1 | 4.0 | 7.0 |
| NIH Narela, Delhi - DPCC | 5 | 1 | 1.0 | 1.333 |
| NISE Gwal Pahari, Gurugram - IITM | 5 | 1 | 1.0 | 2.667 |
| NSIT Dwarka, Delhi - CPCB | 5 | 1 | 2.0 | 4.0 |
| NSUT Jaffarpur, Delhi - DPCC | 5 | 1 | 1.0 | 2.0 |
| Najafgarh, Delhi - DPCC | 5 | 1 | 3.0 | 7.0 |
| Nangloi, Delhi-DPCC | 5 | 1 | 0.0 | 0.0 |
| Narela, Delhi - DPCC | 5 | 1 | 4.0 | 5.333 |
| Nehru Nagar, Delhi - DPCC | 5 | 1 | 2.0 | 2.0 |
| New Industrial Town, Faridabad - HSPCB | 5 | 1 | 0.0 | 0.667 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 5 | 1 | 1.0 | 1.333 |
| North Campus, DU, Delhi - IITM | 5 | 1 | 4.0 | 7.667 |
| Okhla Phase-2, Delhi - DPCC | 5 | 1 | 2.0 | 3.0 |
| Patparganj, Delhi - DPCC | 5 | 1 | 2.0 | 5.333 |
| Punjabi Bagh, Delhi - DPCC | 5 | 1 | 3.0 | 7.667 |
| Pusa, Delhi - DPCC | 5 | 1 | 2.0 | 3.667 |
| Pusa, Delhi - IITM | 5 | 1 | 2.0 | 3.0 |
| R K Puram, Delhi - DPCC | 5 | 1 | 1.0 | 2.667 |
| Rauni, Greater Noida-UPPCB | 5 | 1 | 0.0 | 0.333 |
| Rohini, Delhi - DPCC | 5 | 1 | 3.0 | 5.0 |
| Sanjay Nagar, Ghaziabad - UPPCB | 5 | 1 | 0.0 | 0.0 |
| Sector 11, Faridabad - HSPCB | 5 | 1 | 1.0 | 2.0 |
| Sector 30, Faridabad - HSPCB | 5 | 1 | 0.0 | 0.667 |
| Sector-1, Noida - UPPCB | 5 | 1 | 0.0 | 0.667 |
| Sector-110, Noida-UPPCB | 5 | 1 | 0.0 | 0.667 |
| Sector-116, Noida - UPPCB | 5 | 1 | 1.0 | 1.667 |
| Sector-125, Noida - UPPCB | 5 | 1 | 0.0 | 0.333 |
| Sector-143, Noida-UPPCB | 5 | 1 | 2.0 | 3.0 |
| Sector-150, Noida-UPPCB | 5 | 1 | 0.0 | 0.667 |
| Sector-39, Noida-UPPCB | 5 | 1 | 0.0 | 0.333 |
| Sector-51, Gurugram - HSPCB | 5 | 1 | 3.0 | 6.0 |
| Sector-62, Noida - IITM | 5 | 1 | 2.0 | 4.667 |
| Shadipur, Delhi - CPCB | 5 | 1 | 0.0 | 1.0 |
| Shiv Nadar University, Greater Noida-UPPCB | 5 | 1 | 1.0 | 0.333 |
| Sirifort, Delhi - CPCB | 5 | 1 | 2.0 | 4.667 |
| Sonia Vihar, Delhi - DPCC | 5 | 1 | 2.0 | 3.333 |
| Sri Aurobindo Marg, Delhi - DPCC | 5 | 1 | 2.0 | 4.667 |
| Talkatora Garden, Delhi - DPCC | 5 | 1 | 2.0 | 3.0 |
| Teri Gram, Gurugram - HSPCB | 5 | 1 | 0.0 | 0.333 |
| Tikri Kalan, Delhi-DPCC | 5 | 1 | 1.0 | 1.0 |
| Uttam Nagar, Delhi-DPCC | 5 | 1 | 2.0 | 2.667 |
| Vasundhara Enclave, Delhi - DPCC | 5 | 1 | 1.0 | 0.0 |
| Vasundhara, Ghaziabad - UPPCB | 5 | 1 | 3.0 | 7.667 |
| Vikas Sadan, Gurugram - HSPCB | 5 | 1 | 8.0 | 14.333 |
| Vivek Vihar, Delhi - DPCC | 5 | 1 | 1.0 | 1.667 |
| Wave City, Ghaziabad - UPPCB | 5 | 1 | 0.0 | 1.0 |
| Wazirpur, Delhi - DPCC | 5 | 1 | 2.0 | 4.0 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

