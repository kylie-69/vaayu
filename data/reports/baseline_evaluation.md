# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 269
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 269 | 3.361 | 7.785 |
| rolling_mean_3 | 269 | 6.575 | 11.091 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 13 | 3 | 4.333 | 9.333 |
| Anand Vihar, Delhi - DPCC | 13 | 3 | 4.333 | 9.111 |
| Ashok Vihar, Delhi - DPCC | 13 | 3 | 3.333 | 7.0 |
| Aya Nagar, Delhi - IITM | 13 | 3 | 2.0 | 2.222 |
| Badarpur, Delhi-DPCC | 13 | 3 | 3.0 | 6.111 |
| Bawana, Delhi - DPCC | 13 | 3 | 3.333 | 7.556 |
| Burari Crossing, Delhi - IITM | 13 | 3 | 3.0 | 7.444 |
| Burari, Delhi-DPCC | 13 | 3 | 1.667 | 3.222 |
| CRRI Mathura Road, Delhi - IITM | 13 | 3 | 5.0 | 9.667 |
| Cantonment Area, Delhi - DPCC | 13 | 3 | 4.667 | 9.778 |
| Chandni Chowk, Delhi - IITM | 13 | 3 | 1.0 | 2.0 |
| Chhawla, Delhi-DPCC | 13 | 3 | 3.667 | 7.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 13 | 3 | 4.0 | 8.556 |
| DTU, Delhi - CPCB | 13 | 3 | 4.333 | 8.778 |
| Dasna Dehat, Ghaziabad-UPPCB | 13 | 3 | 2.333 | 4.889 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 2 | 1 | 1.0 | 2.0 |
| Duhai, Ghaziabad-UPPCB | 13 | 3 | 1.667 | 3.0 |
| Dwarka-Sector 8, Delhi - DPCC | 13 | 3 | 4.333 | 8.778 |
| Gaur Yamuna City, Greater Noida-UPPCB | 13 | 3 | 1.0 | 2.222 |
| Gautam Buddha University, Greater Noida-UPPCB | 13 | 3 | 1.667 | 3.444 |
| Ghodi Bachheda, Greater Noida-UPPCB | 13 | 3 | 0.667 | 1.333 |
| Ghoga, Delhi-DPCC | 13 | 3 | 3.667 | 3.222 |
| Ghummanhera, Delhi-DPCC | 13 | 3 | 2.0 | 2.556 |
| Govindpuram, Ghaziabad - UPPCB | 13 | 3 | 1.333 | 2.556 |
| IGI Airport (T3), Delhi - IITM | 13 | 3 | 2.0 | 3.889 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 13 | 3 | 4.0 | 7.889 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 13 | 3 | 1.333 | 3.0 |
| IIT Delhi, Delhi - IITM | 13 | 3 | 4.333 | 9.111 |
| IMD Lodhi Road, Delhi - IITM | 13 | 3 | 2.0 | 3.444 |
| ITO, Delhi - CPCB | 13 | 3 | 38.333 | 76.222 |
| Indirapuram, Ghaziabad - UPPCB | 13 | 3 | 1.333 | 1.556 |
| JNU, Delhi - DPCC | 13 | 3 | 5.333 | 11.222 |
| Jahangirpuri, Delhi - DPCC | 13 | 3 | 5.333 | 10.0 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 13 | 3 | 5.0 | 9.444 |
| Jharoda Kalan, Delhi-DPCC | 13 | 3 | 1.0 | 2.222 |
| Karala, Delhi-DPCC | 13 | 3 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 13 | 3 | 7.333 | 14.111 |
| Knowledge Park-III, Greater Noida - UPPCB | 13 | 3 | 0.667 | 1.444 |
| Lodhi Road, Delhi - IITM | 13 | 3 | 1.0 | 1.667 |
| Loni, Ghaziabad - UPPCB | 13 | 3 | 1.333 | 2.333 |
| Maidan Garhi, Delhi-DPCC | 13 | 3 | 2.333 | 4.778 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 13 | 3 | 6.0 | 12.111 |
| Mandir Marg, Delhi - DPCC | 13 | 3 | 5.333 | 9.667 |
| Mundka, Delhi - DPCC | 13 | 3 | 1.667 | 3.667 |
| NIH Narela, Delhi - DPCC | 13 | 3 | 4.0 | 8.667 |
| NISE Gwal Pahari, Gurugram - IITM | 13 | 3 | 4.0 | 7.444 |
| NSIT Dwarka, Delhi - CPCB | 13 | 3 | 1.0 | 1.889 |
| NSUT Jaffarpur, Delhi - DPCC | 13 | 3 | 1.0 | 1.889 |
| Najafgarh, Delhi - DPCC | 13 | 3 | 4.0 | 4.778 |
| Nangloi, Delhi-DPCC | 13 | 3 | 1.333 | 2.667 |
| Narela, Delhi - DPCC | 13 | 3 | 5.333 | 9.556 |
| Nehru Nagar, Delhi - DPCC | 13 | 3 | 4.0 | 8.111 |
| New Industrial Town, Faridabad - HSPCB | 13 | 3 | 1.333 | 2.111 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 13 | 3 | 4.667 | 9.667 |
| North Campus, DU, Delhi - IITM | 13 | 3 | 5.333 | 10.222 |
| Okhla Phase-2, Delhi - DPCC | 13 | 3 | 6.667 | 13.222 |
| Patparganj, Delhi - DPCC | 13 | 3 | 6.0 | 11.667 |
| Punjabi Bagh, Delhi - DPCC | 13 | 3 | 5.667 | 12.889 |
| Pusa, Delhi - DPCC | 13 | 3 | 6.0 | 11.556 |
| Pusa, Delhi - IITM | 13 | 3 | 2.0 | 4.889 |
| R K Puram, Delhi - DPCC | 13 | 3 | 6.0 | 12.111 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 13 | 3 | 4.667 | 7.778 |
| Sanjay Nagar, Ghaziabad - UPPCB | 13 | 3 | 1.0 | 2.111 |
| Sector 11, Faridabad - HSPCB | 13 | 3 | 2.0 | 4.444 |
| Sector 30, Faridabad - HSPCB | 13 | 3 | 1.667 | 3.0 |
| Sector-1, Noida - UPPCB | 13 | 3 | 1.333 | 2.778 |
| Sector-110, Noida-UPPCB | 13 | 3 | 1.333 | 2.667 |
| Sector-116, Noida - UPPCB | 13 | 3 | 2.0 | 3.0 |
| Sector-125, Noida - UPPCB | 13 | 3 | 1.0 | 2.0 |
| Sector-143, Noida-UPPCB | 13 | 3 | 0.667 | 1.667 |
| Sector-150, Noida-UPPCB | 13 | 3 | 0.667 | 0.556 |
| Sector-39, Noida-UPPCB | 13 | 3 | 1.333 | 2.889 |
| Sector-51, Gurugram - HSPCB | 13 | 3 | 6.0 | 12.0 |
| Sector-62, Noida - IITM | 13 | 3 | 5.0 | 10.222 |
| Shadipur, Delhi - CPCB | 13 | 3 | 1.667 | 3.222 |
| Shiv Nadar University, Greater Noida-UPPCB | 13 | 3 | 1.0 | 2.0 |
| Sirifort, Delhi - CPCB | 13 | 3 | 5.0 | 10.111 |
| Sonia Vihar, Delhi - DPCC | 13 | 3 | 3.0 | 6.778 |
| Sri Aurobindo Marg, Delhi - DPCC | 13 | 3 | 3.333 | 7.889 |
| Talkatora Garden, Delhi - DPCC | 13 | 3 | 4.667 | 9.333 |
| Teri Gram, Gurugram - HSPCB | 13 | 3 | 1.333 | 2.667 |
| Tikri Kalan, Delhi-DPCC | 13 | 3 | 6.0 | 9.333 |
| Uttam Nagar, Delhi-DPCC | 13 | 3 | 1.333 | 2.667 |
| Vasundhara Enclave, Delhi - DPCC | 13 | 3 | 0.333 | 1.444 |
| Vasundhara, Ghaziabad - UPPCB | 13 | 3 | 1.667 | 3.778 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 2 | 1 | 1.0 | 1.0 |
| Vikas Sadan, Gurugram - HSPCB | 13 | 3 | 1.333 | 1.667 |
| Vivek Vihar, Delhi - DPCC | 13 | 3 | 4.667 | 9.333 |
| Wave City, Ghaziabad - UPPCB | 13 | 3 | 2.0 | 4.111 |
| Wazirpur, Delhi - DPCC | 13 | 3 | 4.0 | 7.778 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

