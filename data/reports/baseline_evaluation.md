# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 267
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 267 | 3.494 | 7.866 |
| rolling_mean_3 | 267 | 5.748 | 9.502 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 11 | 3 | 5.667 | 10.0 |
| Anand Vihar, Delhi - DPCC | 11 | 3 | 5.0 | 8.333 |
| Ashok Vihar, Delhi - DPCC | 11 | 3 | 3.0 | 4.667 |
| Aya Nagar, Delhi - IITM | 11 | 3 | 2.0 | 1.667 |
| Badarpur, Delhi-DPCC | 11 | 3 | 3.333 | 5.667 |
| Bawana, Delhi - DPCC | 11 | 3 | 4.667 | 8.333 |
| Burari Crossing, Delhi - IITM | 11 | 3 | 6.0 | 11.556 |
| Burari, Delhi-DPCC | 11 | 3 | 1.333 | 2.0 |
| CRRI Mathura Road, Delhi - IITM | 11 | 3 | 4.667 | 8.333 |
| Cantonment Area, Delhi - DPCC | 11 | 3 | 5.333 | 9.333 |
| Chandni Chowk, Delhi - IITM | 11 | 3 | 1.0 | 1.667 |
| Chhawla, Delhi-DPCC | 11 | 3 | 3.333 | 5.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 11 | 3 | 5.0 | 9.444 |
| DTU, Delhi - CPCB | 11 | 3 | 4.667 | 7.444 |
| Dasna Dehat, Ghaziabad-UPPCB | 11 | 3 | 2.333 | 3.778 |
| Duhai, Ghaziabad-UPPCB | 11 | 3 | 1.333 | 2.0 |
| Dwarka-Sector 8, Delhi - DPCC | 11 | 3 | 5.333 | 9.444 |
| Gaur Yamuna City, Greater Noida-UPPCB | 11 | 3 | 1.0 | 1.556 |
| Gautam Buddha University, Greater Noida-UPPCB | 11 | 3 | 2.0 | 3.556 |
| Ghodi Bachheda, Greater Noida-UPPCB | 11 | 3 | 0.667 | 1.222 |
| Ghoga, Delhi-DPCC | 11 | 3 | 3.333 | 2.111 |
| Ghummanhera, Delhi-DPCC | 11 | 3 | 2.333 | 4.222 |
| Govindpuram, Ghaziabad - UPPCB | 11 | 3 | 1.0 | 1.667 |
| IGI Airport (T3), Delhi - IITM | 11 | 3 | 1.667 | 2.333 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 11 | 3 | 4.333 | 8.111 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 11 | 3 | 1.667 | 2.556 |
| IIT Delhi, Delhi - IITM | 11 | 3 | 5.0 | 10.111 |
| IMD Lodhi Road, Delhi - IITM | 11 | 3 | 1.0 | 1.667 |
| ITO, Delhi - CPCB | 11 | 3 | 37.667 | 38.667 |
| Indirapuram, Ghaziabad - UPPCB | 11 | 3 | 0.667 | 0.444 |
| JNU, Delhi - DPCC | 11 | 3 | 6.333 | 12.667 |
| Jahangirpuri, Delhi - DPCC | 11 | 3 | 4.667 | 8.111 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 11 | 3 | 4.667 | 8.444 |
| Jharoda Kalan, Delhi-DPCC | 11 | 3 | 1.667 | 3.222 |
| Karala, Delhi-DPCC | 11 | 3 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 11 | 3 | 6.333 | 9.333 |
| Knowledge Park-III, Greater Noida - UPPCB | 11 | 3 | 1.0 | 1.667 |
| Lodhi Road, Delhi - IITM | 11 | 3 | 0.667 | 1.556 |
| Loni, Ghaziabad - UPPCB | 11 | 3 | 1.0 | 2.0 |
| Maidan Garhi, Delhi-DPCC | 11 | 3 | 2.667 | 4.667 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 11 | 3 | 6.333 | 11.556 |
| Mandir Marg, Delhi - DPCC | 11 | 3 | 4.333 | 8.222 |
| Mundka, Delhi - DPCC | 11 | 3 | 4.0 | 7.556 |
| NIH Narela, Delhi - DPCC | 11 | 3 | 4.667 | 7.0 |
| NISE Gwal Pahari, Gurugram - IITM | 11 | 3 | 3.0 | 4.667 |
| NSIT Dwarka, Delhi - CPCB | 11 | 3 | 0.667 | 1.0 |
| NSUT Jaffarpur, Delhi - DPCC | 11 | 3 | 2.0 | 4.667 |
| Najafgarh, Delhi - DPCC | 11 | 3 | 4.333 | 6.889 |
| Nangloi, Delhi-DPCC | 11 | 3 | 1.333 | 2.333 |
| Narela, Delhi - DPCC | 11 | 3 | 4.667 | 6.556 |
| Nehru Nagar, Delhi - DPCC | 11 | 3 | 4.333 | 7.667 |
| New Industrial Town, Faridabad - HSPCB | 11 | 3 | 1.0 | 1.444 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 11 | 3 | 5.0 | 8.222 |
| North Campus, DU, Delhi - IITM | 11 | 3 | 5.333 | 9.556 |
| Okhla Phase-2, Delhi - DPCC | 11 | 3 | 6.333 | 11.556 |
| Patparganj, Delhi - DPCC | 11 | 3 | 5.667 | 10.0 |
| Punjabi Bagh, Delhi - DPCC | 11 | 3 | 7.0 | 12.556 |
| Pusa, Delhi - DPCC | 11 | 3 | 6.0 | 10.222 |
| Pusa, Delhi - IITM | 11 | 3 | 3.333 | 5.778 |
| R K Puram, Delhi - DPCC | 11 | 3 | 6.333 | 10.667 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 11 | 3 | 2.667 | 3.0 |
| Sanjay Nagar, Ghaziabad - UPPCB | 11 | 3 | 1.333 | 2.333 |
| Sector 11, Faridabad - HSPCB | 11 | 3 | 2.667 | 4.222 |
| Sector 30, Faridabad - HSPCB | 11 | 3 | 1.333 | 1.444 |
| Sector-1, Noida - UPPCB | 11 | 3 | 1.667 | 3.0 |
| Sector-110, Noida-UPPCB | 11 | 3 | 1.333 | 2.222 |
| Sector-116, Noida - UPPCB | 11 | 3 | 1.667 | 1.444 |
| Sector-125, Noida - UPPCB | 11 | 3 | 1.0 | 1.889 |
| Sector-143, Noida-UPPCB | 11 | 3 | 1.0 | 2.444 |
| Sector-150, Noida-UPPCB | 11 | 3 | 0.333 | 0.667 |
| Sector-39, Noida-UPPCB | 11 | 3 | 1.333 | 2.333 |
| Sector-51, Gurugram - HSPCB | 11 | 3 | 6.0 | 10.333 |
| Sector-62, Noida - IITM | 11 | 3 | 5.667 | 11.0 |
| Shadipur, Delhi - CPCB | 11 | 3 | 1.333 | 2.667 |
| Shiv Nadar University, Greater Noida-UPPCB | 11 | 3 | 1.0 | 1.444 |
| Sirifort, Delhi - CPCB | 11 | 3 | 5.333 | 8.889 |
| Sonia Vihar, Delhi - DPCC | 11 | 3 | 4.0 | 8.111 |
| Sri Aurobindo Marg, Delhi - DPCC | 11 | 3 | 5.0 | 9.667 |
| Talkatora Garden, Delhi - DPCC | 11 | 3 | 4.667 | 8.444 |
| Teri Gram, Gurugram - HSPCB | 11 | 3 | 1.333 | 2.333 |
| Tikri Kalan, Delhi-DPCC | 11 | 3 | 2.0 | 5.889 |
| Uttam Nagar, Delhi-DPCC | 11 | 3 | 1.333 | 2.444 |
| Vasundhara Enclave, Delhi - DPCC | 11 | 3 | 2.0 | 4.0 |
| Vasundhara, Ghaziabad - UPPCB | 11 | 3 | 2.333 | 3.889 |
| Vikas Sadan, Gurugram - HSPCB | 11 | 3 | 1.0 | 1.778 |
| Vivek Vihar, Delhi - DPCC | 11 | 3 | 4.667 | 8.889 |
| Wave City, Ghaziabad - UPPCB | 11 | 3 | 2.333 | 3.556 |
| Wazirpur, Delhi - DPCC | 11 | 3 | 3.333 | 6.111 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

