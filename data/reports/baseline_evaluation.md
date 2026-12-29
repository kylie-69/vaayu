# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 89
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 89 | 1.506 | 2.167 |
| rolling_mean_3 | 89 | 2.105 | 3.146 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 3 | 1 | 2.0 | 1.667 |
| Anand Vihar, Delhi - DPCC | 3 | 1 | 2.0 | 3.0 |
| Ashok Vihar, Delhi - DPCC | 3 | 1 | 2.0 | 2.0 |
| Aya Nagar, Delhi - IITM | 3 | 1 | 0.0 | 2.0 |
| Badarpur, Delhi-DPCC | 3 | 1 | 0.0 | 0.0 |
| Bawana, Delhi - DPCC | 3 | 1 | 3.0 | 4.0 |
| Burari Crossing, Delhi - IITM | 3 | 1 | 2.0 | 2.667 |
| Burari, Delhi-DPCC | 3 | 1 | 0.0 | 1.0 |
| CRRI Mathura Road, Delhi - IITM | 3 | 1 | 5.0 | 5.333 |
| Cantonment Area, Delhi - DPCC | 3 | 1 | 2.0 | 2.0 |
| Chandni Chowk, Delhi - IITM | 3 | 1 | 0.0 | 0.667 |
| Chhawla, Delhi-DPCC | 3 | 1 | 1.0 | 1.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 3 | 1 | 1.0 | 1.333 |
| DTU, Delhi - CPCB | 3 | 1 | 0.0 | 1.0 |
| Dasna Dehat, Ghaziabad-UPPCB | 3 | 1 | 1.0 | 1.0 |
| Duhai, Ghaziabad-UPPCB | 3 | 1 | 0.0 | 0.333 |
| Dwarka-Sector 8, Delhi - DPCC | 3 | 1 | 3.0 | 2.0 |
| Gaur Yamuna City, Greater Noida-UPPCB | 3 | 1 | 1.0 | 0.667 |
| Gautam Buddha University, Greater Noida-UPPCB | 3 | 1 | 3.0 | 4.333 |
| Ghodi Bachheda, Greater Noida-UPPCB | 3 | 1 | 2.0 | 1.667 |
| Ghoga, Delhi-DPCC | 3 | 1 | 3.0 | 3.333 |
| Ghummanhera, Delhi-DPCC | 3 | 1 | 1.0 | 1.667 |
| Govindpuram, Ghaziabad - UPPCB | 3 | 1 | 1.0 | 0.333 |
| IGI Airport (T3), Delhi - IITM | 3 | 1 | 0.0 | 0.333 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 3 | 1 | 0.0 | 0.0 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 3 | 1 | 0.0 | 0.0 |
| IIT Delhi, Delhi - IITM | 3 | 1 | 2.0 | 2.0 |
| IMD Lodhi Road, Delhi - IITM | 3 | 1 | 0.0 | 0.333 |
| ITO, Delhi - CPCB | 3 | 1 | 1.0 | 1.0 |
| Indirapuram, Ghaziabad - UPPCB | 3 | 1 | 3.0 | 6.0 |
| JNU, Delhi - DPCC | 3 | 1 | 1.0 | 1.333 |
| Jahangirpuri, Delhi - DPCC | 3 | 1 | 1.0 | 1.333 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 3 | 1 | 1.0 | 0.333 |
| Jharoda Kalan, Delhi-DPCC | 3 | 1 | 2.0 | 3.0 |
| Karala, Delhi-DPCC | 3 | 1 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 3 | 1 | 3.0 | 6.0 |
| Knowledge Park-III, Greater Noida - UPPCB | 3 | 1 | 0.0 | 0.333 |
| Lodhi Road, Delhi - IITM | 3 | 1 | 0.0 | 0.0 |
| Loni, Ghaziabad - UPPCB | 3 | 1 | 1.0 | 3.0 |
| Maidan Garhi, Delhi-DPCC | 3 | 1 | 0.0 | 0.333 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 3 | 1 | 3.0 | 2.0 |
| Mandir Marg, Delhi - DPCC | 3 | 1 | 3.0 | 3.0 |
| Mundka, Delhi - DPCC | 3 | 1 | 5.0 | 7.0 |
| NIH Narela, Delhi - DPCC | 3 | 1 | 1.0 | 1.0 |
| NISE Gwal Pahari, Gurugram - IITM | 3 | 1 | 1.0 | 1.0 |
| NSIT Dwarka, Delhi - CPCB | 3 | 1 | 0.0 | 0.0 |
| NSUT Jaffarpur, Delhi - DPCC | 3 | 1 | 1.0 | 1.0 |
| Najafgarh, Delhi - DPCC | 3 | 1 | 4.0 | 4.0 |
| Nangloi, Delhi-DPCC | 3 | 1 | 0.0 | 0.0 |
| Narela, Delhi - DPCC | 3 | 1 | 2.0 | 0.667 |
| Nehru Nagar, Delhi - DPCC | 3 | 1 | 2.0 | 8.333 |
| New Industrial Town, Faridabad - HSPCB | 3 | 1 | 0.0 | 0.0 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 3 | 1 | 1.0 | 4.0 |
| North Campus, DU, Delhi - IITM | 3 | 1 | 1.0 | 0.667 |
| Okhla Phase-2, Delhi - DPCC | 3 | 1 | 1.0 | 0.333 |
| Patparganj, Delhi - DPCC | 3 | 1 | 2.0 | 3.667 |
| Punjabi Bagh, Delhi - DPCC | 3 | 1 | 4.0 | 4.0 |
| Pusa, Delhi - DPCC | 3 | 1 | 1.0 | 1.0 |
| Pusa, Delhi - IITM | 3 | 1 | 1.0 | 1.0 |
| R K Puram, Delhi - DPCC | 3 | 1 | 3.0 | 2.0 |
| Rauni, Greater Noida-UPPCB | 3 | 1 | 1.0 | 0.0 |
| Rohini, Delhi - DPCC | 3 | 1 | 2.0 | 1.333 |
| Sanjay Nagar, Ghaziabad - UPPCB | 3 | 1 | 0.0 | 0.0 |
| Sector 11, Faridabad - HSPCB | 3 | 1 | 1.0 | 1.333 |
| Sector 30, Faridabad - HSPCB | 3 | 1 | 0.0 | 1.0 |
| Sector-1, Noida - UPPCB | 3 | 1 | 0.0 | 0.667 |
| Sector-110, Noida-UPPCB | 3 | 1 | 0.0 | 0.333 |
| Sector-116, Noida - UPPCB | 3 | 1 | 0.0 | 0.667 |
| Sector-125, Noida - UPPCB | 3 | 1 | 1.0 | 1.333 |
| Sector-143, Noida-UPPCB | 3 | 1 | 1.0 | 2.333 |
| Sector-150, Noida-UPPCB | 3 | 1 | 0.0 | 1.667 |
| Sector-39, Noida-UPPCB | 3 | 1 | 1.0 | 1.333 |
| Sector-51, Gurugram - HSPCB | 3 | 1 | 3.0 | 6.0 |
| Sector-62, Noida - IITM | 3 | 1 | 4.0 | 5.0 |
| Shadipur, Delhi - CPCB | 3 | 1 | 1.0 | 1.333 |
| Shiv Nadar University, Greater Noida-UPPCB | 3 | 1 | 0.0 | 0.667 |
| Sirifort, Delhi - CPCB | 3 | 1 | 2.0 | 2.333 |
| Sonia Vihar, Delhi - DPCC | 3 | 1 | 2.0 | 4.667 |
| Sri Aurobindo Marg, Delhi - DPCC | 3 | 1 | 2.0 | 2.333 |
| Talkatora Garden, Delhi - DPCC | 3 | 1 | 1.0 | 1.667 |
| Teri Gram, Gurugram - HSPCB | 3 | 1 | 1.0 | 1.0 |
| Tikri Kalan, Delhi-DPCC | 3 | 1 | 4.0 | 2.0 |
| Uttam Nagar, Delhi-DPCC | 3 | 1 | 0.0 | 0.667 |
| Vasundhara Enclave, Delhi - DPCC | 3 | 1 | 1.0 | 2.333 |
| Vasundhara, Ghaziabad - UPPCB | 3 | 1 | 6.0 | 7.333 |
| Vikas Sadan, Gurugram - HSPCB | 3 | 1 | 9.0 | 15.667 |
| Vivek Vihar, Delhi - DPCC | 3 | 1 | 2.0 | 4.0 |
| Wave City, Ghaziabad - UPPCB | 3 | 1 | 1.0 | 2.0 |
| Wazirpur, Delhi - DPCC | 3 | 1 | 2.0 | 3.333 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

