# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 267
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 267 | 3.382 | 7.817 |
| rolling_mean_3 | 267 | 6.337 | 10.783 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 12 | 3 | 4.667 | 9.889 |
| Anand Vihar, Delhi - DPCC | 12 | 3 | 4.667 | 9.111 |
| Ashok Vihar, Delhi - DPCC | 12 | 3 | 4.0 | 6.667 |
| Aya Nagar, Delhi - IITM | 12 | 3 | 2.0 | 2.333 |
| Badarpur, Delhi-DPCC | 12 | 3 | 3.0 | 6.0 |
| Bawana, Delhi - DPCC | 12 | 3 | 4.0 | 8.444 |
| Burari Crossing, Delhi - IITM | 12 | 3 | 3.667 | 9.556 |
| Burari, Delhi-DPCC | 12 | 3 | 1.667 | 2.778 |
| CRRI Mathura Road, Delhi - IITM | 12 | 3 | 4.667 | 8.889 |
| Cantonment Area, Delhi - DPCC | 12 | 3 | 5.0 | 9.889 |
| Chandni Chowk, Delhi - IITM | 12 | 3 | 1.0 | 1.889 |
| Chhawla, Delhi-DPCC | 12 | 3 | 3.333 | 6.111 |
| Commonwealth Sports Complex, Delhi - DPCC | 12 | 3 | 4.333 | 9.111 |
| DTU, Delhi - CPCB | 12 | 3 | 4.333 | 8.333 |
| Dasna Dehat, Ghaziabad-UPPCB | 12 | 3 | 2.667 | 4.667 |
| Duhai, Ghaziabad-UPPCB | 12 | 3 | 1.333 | 2.444 |
| Dwarka-Sector 8, Delhi - DPCC | 12 | 3 | 4.0 | 8.889 |
| Gaur Yamuna City, Greater Noida-UPPCB | 12 | 3 | 1.333 | 2.222 |
| Gautam Buddha University, Greater Noida-UPPCB | 12 | 3 | 1.667 | 3.556 |
| Ghodi Bachheda, Greater Noida-UPPCB | 12 | 3 | 0.667 | 1.333 |
| Ghoga, Delhi-DPCC | 12 | 3 | 3.0 | 1.778 |
| Ghummanhera, Delhi-DPCC | 12 | 3 | 2.0 | 3.444 |
| Govindpuram, Ghaziabad - UPPCB | 12 | 3 | 1.333 | 2.222 |
| IGI Airport (T3), Delhi - IITM | 12 | 3 | 2.0 | 3.333 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 12 | 3 | 3.667 | 7.889 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 12 | 3 | 1.667 | 3.111 |
| IIT Delhi, Delhi - IITM | 12 | 3 | 4.667 | 9.667 |
| IMD Lodhi Road, Delhi - IITM | 12 | 3 | 1.667 | 2.556 |
| ITO, Delhi - CPCB | 12 | 3 | 38.0 | 63.444 |
| Indirapuram, Ghaziabad - UPPCB | 12 | 3 | 1.0 | 0.889 |
| JNU, Delhi - DPCC | 12 | 3 | 5.667 | 12.0 |
| Jahangirpuri, Delhi - DPCC | 12 | 3 | 4.667 | 8.889 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 12 | 3 | 4.333 | 8.667 |
| Jharoda Kalan, Delhi-DPCC | 12 | 3 | 1.0 | 2.556 |
| Karala, Delhi-DPCC | 12 | 3 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 12 | 3 | 7.0 | 12.222 |
| Knowledge Park-III, Greater Noida - UPPCB | 12 | 3 | 0.667 | 1.556 |
| Lodhi Road, Delhi - IITM | 12 | 3 | 0.667 | 1.333 |
| Loni, Ghaziabad - UPPCB | 12 | 3 | 1.0 | 1.889 |
| Maidan Garhi, Delhi-DPCC | 12 | 3 | 2.333 | 4.778 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 12 | 3 | 6.0 | 12.0 |
| Mandir Marg, Delhi - DPCC | 12 | 3 | 4.333 | 8.444 |
| Mundka, Delhi - DPCC | 12 | 3 | 3.0 | 6.222 |
| NIH Narela, Delhi - DPCC | 12 | 3 | 4.667 | 8.667 |
| NISE Gwal Pahari, Gurugram - IITM | 12 | 3 | 3.667 | 6.222 |
| NSIT Dwarka, Delhi - CPCB | 12 | 3 | 1.0 | 1.556 |
| NSUT Jaffarpur, Delhi - DPCC | 12 | 3 | 1.0 | 2.778 |
| Najafgarh, Delhi - DPCC | 12 | 3 | 4.667 | 6.333 |
| Nangloi, Delhi-DPCC | 12 | 3 | 1.333 | 2.556 |
| Narela, Delhi - DPCC | 12 | 3 | 5.0 | 7.667 |
| Nehru Nagar, Delhi - DPCC | 12 | 3 | 4.0 | 8.0 |
| New Industrial Town, Faridabad - HSPCB | 12 | 3 | 0.667 | 1.444 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 12 | 3 | 5.0 | 9.444 |
| North Campus, DU, Delhi - IITM | 12 | 3 | 4.667 | 9.444 |
| Okhla Phase-2, Delhi - DPCC | 12 | 3 | 6.667 | 12.667 |
| Patparganj, Delhi - DPCC | 12 | 3 | 5.667 | 10.889 |
| Punjabi Bagh, Delhi - DPCC | 12 | 3 | 7.333 | 14.111 |
| Pusa, Delhi - DPCC | 12 | 3 | 5.333 | 10.778 |
| Pusa, Delhi - IITM | 12 | 3 | 2.667 | 5.778 |
| R K Puram, Delhi - DPCC | 12 | 3 | 6.0 | 11.667 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 12 | 3 | 3.667 | 5.222 |
| Sanjay Nagar, Ghaziabad - UPPCB | 12 | 3 | 1.0 | 2.222 |
| Sector 11, Faridabad - HSPCB | 12 | 3 | 2.333 | 4.667 |
| Sector 30, Faridabad - HSPCB | 12 | 3 | 1.333 | 2.222 |
| Sector-1, Noida - UPPCB | 12 | 3 | 1.333 | 2.889 |
| Sector-110, Noida-UPPCB | 12 | 3 | 1.333 | 2.556 |
| Sector-116, Noida - UPPCB | 12 | 3 | 2.0 | 2.444 |
| Sector-125, Noida - UPPCB | 12 | 3 | 1.0 | 2.0 |
| Sector-143, Noida-UPPCB | 12 | 3 | 1.0 | 2.111 |
| Sector-150, Noida-UPPCB | 12 | 3 | 0.667 | 0.556 |
| Sector-39, Noida-UPPCB | 12 | 3 | 1.667 | 2.889 |
| Sector-51, Gurugram - HSPCB | 12 | 3 | 6.0 | 11.556 |
| Sector-62, Noida - IITM | 12 | 3 | 5.0 | 10.556 |
| Shadipur, Delhi - CPCB | 12 | 3 | 1.667 | 3.0 |
| Shiv Nadar University, Greater Noida-UPPCB | 12 | 3 | 1.0 | 1.778 |
| Sirifort, Delhi - CPCB | 12 | 3 | 5.0 | 9.778 |
| Sonia Vihar, Delhi - DPCC | 12 | 3 | 3.667 | 7.667 |
| Sri Aurobindo Marg, Delhi - DPCC | 12 | 3 | 4.333 | 9.222 |
| Talkatora Garden, Delhi - DPCC | 12 | 3 | 4.667 | 9.0 |
| Teri Gram, Gurugram - HSPCB | 12 | 3 | 1.333 | 2.556 |
| Tikri Kalan, Delhi-DPCC | 12 | 3 | 4.0 | 6.333 |
| Uttam Nagar, Delhi-DPCC | 12 | 3 | 1.333 | 2.556 |
| Vasundhara Enclave, Delhi - DPCC | 12 | 3 | 0.667 | 2.556 |
| Vasundhara, Ghaziabad - UPPCB | 12 | 3 | 2.0 | 4.111 |
| Vikas Sadan, Gurugram - HSPCB | 12 | 3 | 1.0 | 1.778 |
| Vivek Vihar, Delhi - DPCC | 12 | 3 | 4.667 | 9.111 |
| Wave City, Ghaziabad - UPPCB | 12 | 3 | 2.0 | 4.0 |
| Wazirpur, Delhi - DPCC | 12 | 3 | 4.0 | 7.222 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

