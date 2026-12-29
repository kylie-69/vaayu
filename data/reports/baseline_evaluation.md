# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 89
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 89 | 1.742 | 2.373 |
| rolling_mean_3 | 89 | 2.798 | 3.778 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 4 | 1 | 4.0 | 5.0 |
| Anand Vihar, Delhi - DPCC | 4 | 1 | 1.0 | 2.667 |
| Ashok Vihar, Delhi - DPCC | 4 | 1 | 2.0 | 3.333 |
| Aya Nagar, Delhi - IITM | 4 | 1 | 3.0 | 2.0 |
| Badarpur, Delhi-DPCC | 4 | 1 | 0.0 | 0.0 |
| Bawana, Delhi - DPCC | 4 | 1 | 3.0 | 5.667 |
| Burari Crossing, Delhi - IITM | 4 | 1 | 3.0 | 4.333 |
| Burari, Delhi-DPCC | 4 | 1 | 1.0 | 1.333 |
| CRRI Mathura Road, Delhi - IITM | 4 | 1 | 3.0 | 6.333 |
| Cantonment Area, Delhi - DPCC | 4 | 1 | 2.0 | 3.333 |
| Chandni Chowk, Delhi - IITM | 4 | 1 | 1.0 | 0.667 |
| Chhawla, Delhi-DPCC | 4 | 1 | 1.0 | 1.667 |
| Commonwealth Sports Complex, Delhi - DPCC | 4 | 1 | 2.0 | 2.667 |
| DTU, Delhi - CPCB | 4 | 1 | 2.0 | 2.667 |
| Dasna Dehat, Ghaziabad-UPPCB | 4 | 1 | 0.0 | 0.667 |
| Duhai, Ghaziabad-UPPCB | 4 | 1 | 0.0 | 0.0 |
| Dwarka-Sector 8, Delhi - DPCC | 4 | 1 | 4.0 | 5.667 |
| Gaur Yamuna City, Greater Noida-UPPCB | 4 | 1 | 1.0 | 1.667 |
| Gautam Buddha University, Greater Noida-UPPCB | 4 | 1 | 3.0 | 5.0 |
| Ghodi Bachheda, Greater Noida-UPPCB | 4 | 1 | 6.0 | 6.333 |
| Ghoga, Delhi-DPCC | 4 | 1 | 10.0 | 12.333 |
| Ghummanhera, Delhi-DPCC | 4 | 1 | 1.0 | 2.0 |
| Govindpuram, Ghaziabad - UPPCB | 4 | 1 | 1.0 | 1.667 |
| IGI Airport (T3), Delhi - IITM | 4 | 1 | 1.0 | 1.333 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 4 | 1 | 2.0 | 2.0 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 4 | 1 | 0.0 | 0.0 |
| IIT Delhi, Delhi - IITM | 4 | 1 | 3.0 | 4.333 |
| IMD Lodhi Road, Delhi - IITM | 4 | 1 | 1.0 | 1.0 |
| ITO, Delhi - CPCB | 4 | 1 | 0.0 | 0.667 |
| Indirapuram, Ghaziabad - UPPCB | 4 | 1 | 2.0 | 5.0 |
| JNU, Delhi - DPCC | 4 | 1 | 3.0 | 2.333 |
| Jahangirpuri, Delhi - DPCC | 4 | 1 | 1.0 | 0.333 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 4 | 1 | 1.0 | 1.333 |
| Jharoda Kalan, Delhi-DPCC | 4 | 1 | 2.0 | 3.667 |
| Karala, Delhi-DPCC | 4 | 1 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 4 | 1 | 3.0 | 6.0 |
| Knowledge Park-III, Greater Noida - UPPCB | 4 | 1 | 1.0 | 1.0 |
| Lodhi Road, Delhi - IITM | 4 | 1 | 0.0 | 0.0 |
| Loni, Ghaziabad - UPPCB | 4 | 1 | 1.0 | 0.333 |
| Maidan Garhi, Delhi-DPCC | 4 | 1 | 1.0 | 1.0 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 4 | 1 | 3.0 | 4.667 |
| Mandir Marg, Delhi - DPCC | 4 | 1 | 1.0 | 3.0 |
| Mundka, Delhi - DPCC | 4 | 1 | 2.0 | 6.667 |
| NIH Narela, Delhi - DPCC | 4 | 1 | 0.0 | 0.667 |
| NISE Gwal Pahari, Gurugram - IITM | 4 | 1 | 2.0 | 2.667 |
| NSIT Dwarka, Delhi - CPCB | 4 | 1 | 3.0 | 3.0 |
| NSUT Jaffarpur, Delhi - DPCC | 4 | 1 | 1.0 | 1.667 |
| Najafgarh, Delhi - DPCC | 4 | 1 | 4.0 | 7.0 |
| Nangloi, Delhi-DPCC | 4 | 1 | 0.0 | 0.0 |
| Narela, Delhi - DPCC | 4 | 1 | 1.0 | 2.0 |
| Nehru Nagar, Delhi - DPCC | 4 | 1 | 1.0 | 2.0 |
| New Industrial Town, Faridabad - HSPCB | 4 | 1 | 1.0 | 1.0 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 4 | 1 | 0.0 | 2.667 |
| North Campus, DU, Delhi - IITM | 4 | 1 | 5.0 | 5.667 |
| Okhla Phase-2, Delhi - DPCC | 4 | 1 | 1.0 | 1.333 |
| Patparganj, Delhi - DPCC | 4 | 1 | 4.0 | 6.0 |
| Punjabi Bagh, Delhi - DPCC | 4 | 1 | 5.0 | 7.333 |
| Pusa, Delhi - DPCC | 4 | 1 | 2.0 | 2.667 |
| Pusa, Delhi - IITM | 4 | 1 | 1.0 | 1.667 |
| R K Puram, Delhi - DPCC | 4 | 1 | 1.0 | 2.667 |
| Rauni, Greater Noida-UPPCB | 4 | 1 | 0.0 | 0.333 |
| Rohini, Delhi - DPCC | 4 | 1 | 2.0 | 3.333 |
| Sanjay Nagar, Ghaziabad - UPPCB | 4 | 1 | 0.0 | 0.0 |
| Sector 11, Faridabad - HSPCB | 4 | 1 | 1.0 | 1.667 |
| Sector 30, Faridabad - HSPCB | 4 | 1 | 1.0 | 1.333 |
| Sector-1, Noida - UPPCB | 4 | 1 | 1.0 | 1.333 |
| Sector-110, Noida-UPPCB | 4 | 1 | 1.0 | 1.0 |
| Sector-116, Noida - UPPCB | 4 | 1 | 1.0 | 0.667 |
| Sector-125, Noida - UPPCB | 4 | 1 | 0.0 | 0.667 |
| Sector-143, Noida-UPPCB | 4 | 1 | 2.0 | 0.667 |
| Sector-150, Noida-UPPCB | 4 | 1 | 1.0 | 1.667 |
| Sector-39, Noida-UPPCB | 4 | 1 | 0.0 | 0.667 |
| Sector-51, Gurugram - HSPCB | 4 | 1 | 3.0 | 6.0 |
| Sector-62, Noida - IITM | 4 | 1 | 2.0 | 5.333 |
| Shadipur, Delhi - CPCB | 4 | 1 | 1.0 | 1.667 |
| Shiv Nadar University, Greater Noida-UPPCB | 4 | 1 | 1.0 | 1.0 |
| Sirifort, Delhi - CPCB | 4 | 1 | 3.0 | 4.333 |
| Sonia Vihar, Delhi - DPCC | 4 | 1 | 1.0 | 3.0 |
| Sri Aurobindo Marg, Delhi - DPCC | 4 | 1 | 3.0 | 4.333 |
| Talkatora Garden, Delhi - DPCC | 4 | 1 | 1.0 | 2.0 |
| Teri Gram, Gurugram - HSPCB | 4 | 1 | 1.0 | 0.333 |
| Tikri Kalan, Delhi-DPCC | 4 | 1 | 1.0 | 3.0 |
| Uttam Nagar, Delhi-DPCC | 4 | 1 | 1.0 | 1.333 |
| Vasundhara Enclave, Delhi - DPCC | 4 | 1 | 1.0 | 1.667 |
| Vasundhara, Ghaziabad - UPPCB | 4 | 1 | 4.0 | 8.667 |
| Vikas Sadan, Gurugram - HSPCB | 4 | 1 | 5.0 | 13.333 |
| Vivek Vihar, Delhi - DPCC | 4 | 1 | 0.0 | 2.0 |
| Wave City, Ghaziabad - UPPCB | 4 | 1 | 1.0 | 2.0 |
| Wazirpur, Delhi - DPCC | 4 | 1 | 2.0 | 4.0 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

