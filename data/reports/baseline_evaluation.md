# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 269
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 269 | 1.755 | 2.272 |
| rolling_mean_3 | 269 | 3.985 | 5.38 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 15 | 3 | 2.333 | 5.333 |
| Anand Vihar, Delhi - DPCC | 15 | 3 | 2.333 | 5.778 |
| Ashok Vihar, Delhi - DPCC | 15 | 3 | 1.667 | 4.333 |
| Aya Nagar, Delhi - IITM | 15 | 3 | 4.0 | 5.333 |
| Badarpur, Delhi-DPCC | 15 | 3 | 2.0 | 4.333 |
| Bawana, Delhi - DPCC | 15 | 3 | 1.333 | 3.778 |
| Burari Crossing, Delhi - IITM | 15 | 3 | 1.333 | 2.111 |
| Burari, Delhi-DPCC | 15 | 3 | 1.0 | 2.222 |
| CRRI Mathura Road, Delhi - IITM | 15 | 3 | 3.333 | 6.778 |
| Cantonment Area, Delhi - DPCC | 15 | 3 | 3.0 | 6.333 |
| Chandni Chowk, Delhi - IITM | 15 | 3 | 1.667 | 2.889 |
| Chhawla, Delhi-DPCC | 15 | 3 | 1.333 | 3.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 15 | 3 | 2.0 | 5.333 |
| DTU, Delhi - CPCB | 15 | 3 | 3.333 | 6.778 |
| Dasna Dehat, Ghaziabad-UPPCB | 15 | 3 | 1.0 | 2.667 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 4 | 1 | 2.0 | 5.0 |
| Duhai, Ghaziabad-UPPCB | 15 | 3 | 1.0 | 2.222 |
| Dwarka-Sector 8, Delhi - DPCC | 15 | 3 | 1.667 | 3.333 |
| Gaur Yamuna City, Greater Noida-UPPCB | 15 | 3 | 0.667 | 1.444 |
| Gautam Buddha University, Greater Noida-UPPCB | 15 | 3 | 0.667 | 1.667 |
| Ghodi Bachheda, Greater Noida-UPPCB | 15 | 3 | 1.0 | 1.667 |
| Ghoga, Delhi-DPCC | 15 | 3 | 5.0 | 5.111 |
| Ghummanhera, Delhi-DPCC | 15 | 3 | 1.0 | 1.667 |
| Govindpuram, Ghaziabad - UPPCB | 15 | 3 | 1.0 | 2.111 |
| IGI Airport (T3), Delhi - IITM | 15 | 3 | 1.0 | 1.667 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 15 | 3 | 3.0 | 6.111 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 15 | 3 | 1.0 | 2.111 |
| IIT Delhi, Delhi - IITM | 15 | 3 | 2.0 | 4.111 |
| IMD Lodhi Road, Delhi - IITM | 15 | 3 | 1.0 | 2.556 |
| ITO, Delhi - CPCB | 15 | 3 | 2.333 | 16.444 |
| Indirapuram, Ghaziabad - UPPCB | 15 | 3 | 1.333 | 2.0 |
| JNU, Delhi - DPCC | 15 | 3 | 1.667 | 4.778 |
| Jahangirpuri, Delhi - DPCC | 15 | 3 | 2.0 | 6.0 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 15 | 3 | 2.667 | 6.778 |
| Jharoda Kalan, Delhi-DPCC | 15 | 3 | 1.0 | 1.111 |
| Karala, Delhi-DPCC | 15 | 3 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 15 | 3 | 3.333 | 8.222 |
| Knowledge Park-III, Greater Noida - UPPCB | 15 | 3 | 0.667 | 1.111 |
| Lodhi Road, Delhi - IITM | 15 | 3 | 1.0 | 2.0 |
| Loni, Ghaziabad - UPPCB | 15 | 3 | 1.0 | 2.111 |
| Maidan Garhi, Delhi-DPCC | 15 | 3 | 1.333 | 3.0 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 15 | 3 | 3.667 | 8.556 |
| Mandir Marg, Delhi - DPCC | 15 | 3 | 3.667 | 8.333 |
| Mundka, Delhi - DPCC | 15 | 3 | 0.667 | 0.778 |
| NIH Narela, Delhi - DPCC | 15 | 3 | 2.667 | 5.778 |
| NISE Gwal Pahari, Gurugram - IITM | 15 | 3 | 1.0 | 3.667 |
| NSIT Dwarka, Delhi - CPCB | 15 | 3 | 0.333 | 0.889 |
| NSUT Jaffarpur, Delhi - DPCC | 15 | 3 | 3.0 | 4.889 |
| Najafgarh, Delhi - DPCC | 15 | 3 | 1.667 | 2.556 |
| Nangloi, Delhi-DPCC | 15 | 3 | 1.0 | 2.111 |
| Narela, Delhi - DPCC | 15 | 3 | 1.333 | 4.444 |
| Nehru Nagar, Delhi - DPCC | 15 | 3 | 1.667 | 3.889 |
| New Industrial Town, Faridabad - HSPCB | 15 | 3 | 1.333 | 2.444 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 15 | 3 | 2.667 | 6.222 |
| North Campus, DU, Delhi - IITM | 15 | 3 | 3.0 | 6.556 |
| Okhla Phase-2, Delhi - DPCC | 15 | 3 | 4.333 | 10.111 |
| Patparganj, Delhi - DPCC | 15 | 3 | 4.0 | 8.889 |
| Punjabi Bagh, Delhi - DPCC | 15 | 3 | 3.0 | 8.444 |
| Pusa, Delhi - DPCC | 15 | 3 | 2.667 | 6.889 |
| Pusa, Delhi - IITM | 15 | 3 | 1.0 | 2.111 |
| R K Puram, Delhi - DPCC | 15 | 3 | 2.667 | 6.889 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 15 | 3 | 2.333 | 5.889 |
| Sanjay Nagar, Ghaziabad - UPPCB | 15 | 3 | 1.0 | 1.556 |
| Sector 11, Faridabad - HSPCB | 15 | 3 | 1.333 | 2.667 |
| Sector 30, Faridabad - HSPCB | 15 | 3 | 0.667 | 1.667 |
| Sector-1, Noida - UPPCB | 15 | 3 | 1.0 | 2.111 |
| Sector-110, Noida-UPPCB | 15 | 3 | 1.0 | 2.111 |
| Sector-116, Noida - UPPCB | 15 | 3 | 1.667 | 3.444 |
| Sector-125, Noida - UPPCB | 15 | 3 | 1.0 | 2.0 |
| Sector-143, Noida-UPPCB | 15 | 3 | 0.0 | 0.444 |
| Sector-150, Noida-UPPCB | 15 | 3 | 0.0 | 0.222 |
| Sector-39, Noida-UPPCB | 15 | 3 | 1.0 | 2.333 |
| Sector-51, Gurugram - HSPCB | 15 | 3 | 4.333 | 9.444 |
| Sector-62, Noida - IITM | 15 | 3 | 3.0 | 7.333 |
| Shadipur, Delhi - CPCB | 15 | 3 | 1.0 | 2.444 |
| Shiv Nadar University, Greater Noida-UPPCB | 15 | 3 | 0.333 | 1.111 |
| Sirifort, Delhi - CPCB | 15 | 3 | 2.0 | 5.444 |
| Sonia Vihar, Delhi - DPCC | 15 | 3 | 0.667 | 3.0 |
| Sri Aurobindo Marg, Delhi - DPCC | 15 | 3 | 2.0 | 3.111 |
| Talkatora Garden, Delhi - DPCC | 15 | 3 | 2.0 | 5.333 |
| Teri Gram, Gurugram - HSPCB | 15 | 3 | 1.0 | 2.111 |
| Tikri Kalan, Delhi-DPCC | 15 | 3 | 3.333 | 8.444 |
| Uttam Nagar, Delhi-DPCC | 15 | 3 | 0.667 | 1.778 |
| Vasundhara Enclave, Delhi - DPCC | 15 | 3 | 1.667 | 2.222 |
| Vasundhara, Ghaziabad - UPPCB | 15 | 3 | 1.667 | 2.889 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 4 | 1 | 0.0 | 1.0 |
| Vikas Sadan, Gurugram - HSPCB | 15 | 3 | 0.667 | 0.889 |
| Vivek Vihar, Delhi - DPCC | 15 | 3 | 2.0 | 5.778 |
| Wave City, Ghaziabad - UPPCB | 15 | 3 | 1.667 | 3.0 |
| Wazirpur, Delhi - DPCC | 15 | 3 | 2.0 | 5.333 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

