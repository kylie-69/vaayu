# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 269
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 269 | 1.981 | 2.515 |
| rolling_mean_3 | 269 | 5.17 | 7.867 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 14 | 3 | 2.333 | 6.778 |
| Anand Vihar, Delhi - DPCC | 14 | 3 | 3.0 | 7.444 |
| Ashok Vihar, Delhi - DPCC | 14 | 3 | 2.333 | 5.889 |
| Aya Nagar, Delhi - IITM | 14 | 3 | 2.333 | 2.778 |
| Badarpur, Delhi-DPCC | 14 | 3 | 2.0 | 5.0 |
| Bawana, Delhi - DPCC | 14 | 3 | 2.0 | 5.556 |
| Burari Crossing, Delhi - IITM | 14 | 3 | 1.333 | 3.889 |
| Burari, Delhi-DPCC | 14 | 3 | 1.0 | 2.667 |
| CRRI Mathura Road, Delhi - IITM | 14 | 3 | 2.667 | 7.556 |
| Cantonment Area, Delhi - DPCC | 14 | 3 | 2.667 | 7.444 |
| Chandni Chowk, Delhi - IITM | 14 | 3 | 1.333 | 2.333 |
| Chhawla, Delhi-DPCC | 14 | 3 | 1.667 | 5.222 |
| Commonwealth Sports Complex, Delhi - DPCC | 14 | 3 | 3.0 | 7.111 |
| DTU, Delhi - CPCB | 14 | 3 | 3.0 | 7.333 |
| Dasna Dehat, Ghaziabad-UPPCB | 14 | 3 | 1.333 | 3.778 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 3 | 1 | 4.0 | 5.333 |
| Duhai, Ghaziabad-UPPCB | 14 | 3 | 1.0 | 2.556 |
| Dwarka-Sector 8, Delhi - DPCC | 14 | 3 | 2.0 | 5.556 |
| Gaur Yamuna City, Greater Noida-UPPCB | 14 | 3 | 0.667 | 1.778 |
| Gautam Buddha University, Greater Noida-UPPCB | 14 | 3 | 0.667 | 2.333 |
| Ghodi Bachheda, Greater Noida-UPPCB | 14 | 3 | 0.667 | 1.333 |
| Ghoga, Delhi-DPCC | 14 | 3 | 3.0 | 4.444 |
| Ghummanhera, Delhi-DPCC | 14 | 3 | 1.333 | 1.778 |
| Govindpuram, Ghaziabad - UPPCB | 14 | 3 | 1.0 | 2.333 |
| IGI Airport (T3), Delhi - IITM | 14 | 3 | 1.667 | 2.778 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 14 | 3 | 3.667 | 7.556 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 14 | 3 | 1.0 | 2.444 |
| IIT Delhi, Delhi - IITM | 14 | 3 | 2.667 | 7.111 |
| IMD Lodhi Road, Delhi - IITM | 14 | 3 | 1.333 | 3.222 |
| ITO, Delhi - CPCB | 14 | 3 | 2.0 | 40.222 |
| Indirapuram, Ghaziabad - UPPCB | 14 | 3 | 1.0 | 2.0 |
| JNU, Delhi - DPCC | 14 | 3 | 3.0 | 8.444 |
| Jahangirpuri, Delhi - DPCC | 14 | 3 | 3.333 | 8.444 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 14 | 3 | 3.667 | 8.444 |
| Jharoda Kalan, Delhi-DPCC | 14 | 3 | 0.667 | 1.222 |
| Karala, Delhi-DPCC | 14 | 3 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 14 | 3 | 3.667 | 10.889 |
| Knowledge Park-III, Greater Noida - UPPCB | 14 | 3 | 0.333 | 1.0 |
| Lodhi Road, Delhi - IITM | 14 | 3 | 1.0 | 1.889 |
| Loni, Ghaziabad - UPPCB | 14 | 3 | 1.0 | 2.222 |
| Maidan Garhi, Delhi-DPCC | 14 | 3 | 1.333 | 3.667 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 14 | 3 | 4.333 | 10.333 |
| Mandir Marg, Delhi - DPCC | 14 | 3 | 4.333 | 9.333 |
| Mundka, Delhi - DPCC | 14 | 3 | 0.667 | 1.444 |
| NIH Narela, Delhi - DPCC | 14 | 3 | 2.667 | 6.889 |
| NISE Gwal Pahari, Gurugram - IITM | 14 | 3 | 2.0 | 5.889 |
| NSIT Dwarka, Delhi - CPCB | 14 | 3 | 0.333 | 1.333 |
| NSUT Jaffarpur, Delhi - DPCC | 14 | 3 | 2.333 | 2.889 |
| Najafgarh, Delhi - DPCC | 14 | 3 | 2.0 | 2.444 |
| Nangloi, Delhi-DPCC | 14 | 3 | 1.0 | 2.333 |
| Narela, Delhi - DPCC | 14 | 3 | 2.0 | 7.0 |
| Nehru Nagar, Delhi - DPCC | 14 | 3 | 2.333 | 6.333 |
| New Industrial Town, Faridabad - HSPCB | 14 | 3 | 1.0 | 2.111 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 14 | 3 | 3.0 | 7.778 |
| North Campus, DU, Delhi - IITM | 14 | 3 | 2.667 | 7.778 |
| Okhla Phase-2, Delhi - DPCC | 14 | 3 | 5.333 | 12.0 |
| Patparganj, Delhi - DPCC | 14 | 3 | 4.333 | 10.222 |
| Punjabi Bagh, Delhi - DPCC | 14 | 3 | 5.333 | 11.556 |
| Pusa, Delhi - DPCC | 14 | 3 | 3.333 | 9.111 |
| Pusa, Delhi - IITM | 14 | 3 | 0.667 | 2.889 |
| R K Puram, Delhi - DPCC | 14 | 3 | 3.333 | 9.333 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 14 | 3 | 3.0 | 7.333 |
| Sanjay Nagar, Ghaziabad - UPPCB | 14 | 3 | 0.333 | 1.333 |
| Sector 11, Faridabad - HSPCB | 14 | 3 | 1.0 | 3.111 |
| Sector 30, Faridabad - HSPCB | 14 | 3 | 0.667 | 2.222 |
| Sector-1, Noida - UPPCB | 14 | 3 | 1.0 | 2.333 |
| Sector-110, Noida-UPPCB | 14 | 3 | 1.0 | 2.333 |
| Sector-116, Noida - UPPCB | 14 | 3 | 1.667 | 3.444 |
| Sector-125, Noida - UPPCB | 14 | 3 | 1.0 | 2.0 |
| Sector-143, Noida-UPPCB | 14 | 3 | 0.333 | 1.111 |
| Sector-150, Noida-UPPCB | 14 | 3 | 0.333 | 0.333 |
| Sector-39, Noida-UPPCB | 14 | 3 | 1.333 | 2.778 |
| Sector-51, Gurugram - HSPCB | 14 | 3 | 4.667 | 10.667 |
| Sector-62, Noida - IITM | 14 | 3 | 4.0 | 9.0 |
| Shadipur, Delhi - CPCB | 14 | 3 | 1.333 | 3.0 |
| Shiv Nadar University, Greater Noida-UPPCB | 14 | 3 | 0.667 | 1.667 |
| Sirifort, Delhi - CPCB | 14 | 3 | 2.667 | 7.667 |
| Sonia Vihar, Delhi - DPCC | 14 | 3 | 2.0 | 5.222 |
| Sri Aurobindo Marg, Delhi - DPCC | 14 | 3 | 2.0 | 5.667 |
| Talkatora Garden, Delhi - DPCC | 14 | 3 | 2.667 | 7.333 |
| Teri Gram, Gurugram - HSPCB | 14 | 3 | 1.0 | 2.333 |
| Tikri Kalan, Delhi-DPCC | 14 | 3 | 5.667 | 11.0 |
| Uttam Nagar, Delhi-DPCC | 14 | 3 | 1.0 | 2.333 |
| Vasundhara Enclave, Delhi - DPCC | 14 | 3 | 0.667 | 1.111 |
| Vasundhara, Ghaziabad - UPPCB | 14 | 3 | 1.0 | 2.778 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 3 | 1 | 1.0 | 1.667 |
| Vikas Sadan, Gurugram - HSPCB | 14 | 3 | 0.667 | 1.222 |
| Vivek Vihar, Delhi - DPCC | 14 | 3 | 3.333 | 8.0 |
| Wave City, Ghaziabad - UPPCB | 14 | 3 | 1.0 | 3.0 |
| Wazirpur, Delhi - DPCC | 14 | 3 | 3.0 | 7.0 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

