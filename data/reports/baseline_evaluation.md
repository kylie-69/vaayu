# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 178
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 178 | 2.287 | 2.879 |
| rolling_mean_3 | 178 | 4.618 | 5.726 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 10 | 2 | 4.5 | 8.833 |
| Anand Vihar, Delhi - DPCC | 10 | 2 | 4.0 | 7.0 |
| Ashok Vihar, Delhi - DPCC | 10 | 2 | 2.0 | 3.167 |
| Aya Nagar, Delhi - IITM | 10 | 2 | 1.0 | 0.333 |
| Badarpur, Delhi-DPCC | 10 | 2 | 2.5 | 4.833 |
| Bawana, Delhi - DPCC | 10 | 2 | 4.0 | 7.5 |
| Burari Crossing, Delhi - IITM | 10 | 2 | 6.0 | 11.5 |
| Burari, Delhi-DPCC | 10 | 2 | 0.5 | 1.167 |
| CRRI Mathura Road, Delhi - IITM | 10 | 2 | 3.0 | 7.0 |
| Cantonment Area, Delhi - DPCC | 10 | 2 | 4.0 | 8.0 |
| Chandni Chowk, Delhi - IITM | 10 | 2 | 1.0 | 1.5 |
| Chhawla, Delhi-DPCC | 10 | 2 | 2.0 | 3.5 |
| Commonwealth Sports Complex, Delhi - DPCC | 10 | 2 | 4.5 | 9.0 |
| DTU, Delhi - CPCB | 10 | 2 | 3.5 | 6.0 |
| Dasna Dehat, Ghaziabad-UPPCB | 10 | 2 | 1.5 | 2.833 |
| Duhai, Ghaziabad-UPPCB | 10 | 2 | 0.5 | 1.333 |
| Dwarka-Sector 8, Delhi - DPCC | 10 | 2 | 4.0 | 8.333 |
| Gaur Yamuna City, Greater Noida-UPPCB | 10 | 2 | 0.5 | 1.0 |
| Gautam Buddha University, Greater Noida-UPPCB | 10 | 2 | 1.5 | 3.167 |
| Ghodi Bachheda, Greater Noida-UPPCB | 10 | 2 | 0.5 | 1.0 |
| Ghoga, Delhi-DPCC | 10 | 2 | 2.5 | 2.0 |
| Ghummanhera, Delhi-DPCC | 10 | 2 | 1.5 | 3.667 |
| Govindpuram, Ghaziabad - UPPCB | 10 | 2 | 0.5 | 1.167 |
| IGI Airport (T3), Delhi - IITM | 10 | 2 | 1.0 | 1.5 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 10 | 2 | 4.0 | 7.833 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 10 | 2 | 1.5 | 2.0 |
| IIT Delhi, Delhi - IITM | 10 | 2 | 4.5 | 10.0 |
| IMD Lodhi Road, Delhi - IITM | 10 | 2 | 0.5 | 1.167 |
| ITO, Delhi - CPCB | 10 | 2 | 1.0 | 2.0 |
| Indirapuram, Ghaziabad - UPPCB | 10 | 2 | 0.5 | 0.5 |
| JNU, Delhi - DPCC | 10 | 2 | 5.5 | 12.5 |
| Jahangirpuri, Delhi - DPCC | 10 | 2 | 3.0 | 6.833 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 10 | 2 | 3.5 | 7.667 |
| Jharoda Kalan, Delhi-DPCC | 10 | 2 | 1.5 | 3.167 |
| Karala, Delhi-DPCC | 10 | 2 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 10 | 2 | 3.0 | 6.0 |
| Knowledge Park-III, Greater Noida - UPPCB | 10 | 2 | 1.0 | 1.5 |
| Lodhi Road, Delhi - IITM | 10 | 2 | 0.5 | 1.667 |
| Loni, Ghaziabad - UPPCB | 10 | 2 | 0.5 | 1.833 |
| Maidan Garhi, Delhi-DPCC | 10 | 2 | 2.0 | 4.0 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 10 | 2 | 5.0 | 10.333 |
| Mandir Marg, Delhi - DPCC | 10 | 2 | 3.0 | 7.5 |
| Mundka, Delhi - DPCC | 10 | 2 | 4.5 | 7.5 |
| NIH Narela, Delhi - DPCC | 10 | 2 | 3.5 | 5.167 |
| NISE Gwal Pahari, Gurugram - IITM | 10 | 2 | 1.5 | 3.167 |
| NSIT Dwarka, Delhi - CPCB | 10 | 2 | 0.0 | 0.5 |
| NSUT Jaffarpur, Delhi - DPCC | 10 | 2 | 3.0 | 5.667 |
| Najafgarh, Delhi - DPCC | 10 | 2 | 2.5 | 5.0 |
| Nangloi, Delhi-DPCC | 10 | 2 | 1.0 | 2.0 |
| Narela, Delhi - DPCC | 10 | 2 | 2.0 | 4.667 |
| Nehru Nagar, Delhi - DPCC | 10 | 2 | 3.0 | 6.667 |
| New Industrial Town, Faridabad - HSPCB | 10 | 2 | 0.5 | 1.0 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 10 | 2 | 3.5 | 6.5 |
| North Campus, DU, Delhi - IITM | 10 | 2 | 3.0 | 8.167 |
| Okhla Phase-2, Delhi - DPCC | 10 | 2 | 5.0 | 10.333 |
| Patparganj, Delhi - DPCC | 10 | 2 | 4.0 | 8.5 |
| Punjabi Bagh, Delhi - DPCC | 10 | 2 | 6.5 | 11.667 |
| Pusa, Delhi - DPCC | 10 | 2 | 4.5 | 8.667 |
| Pusa, Delhi - IITM | 10 | 2 | 3.0 | 5.167 |
| R K Puram, Delhi - DPCC | 10 | 2 | 4.5 | 8.833 |
| Rauni, Greater Noida-UPPCB | 10 | 2 | 0.0 | 0.167 |
| Rohini, Delhi - DPCC | 10 | 2 | 0.5 | 1.167 |
| Sanjay Nagar, Ghaziabad - UPPCB | 10 | 2 | 1.0 | 2.0 |
| Sector 11, Faridabad - HSPCB | 10 | 2 | 2.0 | 3.333 |
| Sector 30, Faridabad - HSPCB | 10 | 2 | 0.0 | 0.167 |
| Sector-1, Noida - UPPCB | 10 | 2 | 1.5 | 2.833 |
| Sector-110, Noida-UPPCB | 10 | 2 | 1.0 | 1.833 |
| Sector-116, Noida - UPPCB | 10 | 2 | 1.0 | 1.167 |
| Sector-125, Noida - UPPCB | 10 | 2 | 1.0 | 1.833 |
| Sector-143, Noida-UPPCB | 10 | 2 | 1.0 | 2.667 |
| Sector-150, Noida-UPPCB | 10 | 2 | 0.0 | 0.5 |
| Sector-39, Noida-UPPCB | 10 | 2 | 1.0 | 2.0 |
| Sector-51, Gurugram - HSPCB | 10 | 2 | 5.0 | 9.0 |
| Sector-62, Noida - IITM | 10 | 2 | 4.5 | 10.333 |
| Shadipur, Delhi - CPCB | 10 | 2 | 1.0 | 2.5 |
| Shiv Nadar University, Greater Noida-UPPCB | 10 | 2 | 0.5 | 1.0 |
| Sirifort, Delhi - CPCB | 10 | 2 | 4.0 | 7.333 |
| Sonia Vihar, Delhi - DPCC | 10 | 2 | 4.0 | 8.333 |
| Sri Aurobindo Marg, Delhi - DPCC | 10 | 2 | 4.0 | 9.0 |
| Talkatora Garden, Delhi - DPCC | 10 | 2 | 3.0 | 7.167 |
| Teri Gram, Gurugram - HSPCB | 10 | 2 | 1.0 | 2.0 |
| Tikri Kalan, Delhi-DPCC | 10 | 2 | 1.0 | 6.5 |
| Uttam Nagar, Delhi-DPCC | 10 | 2 | 1.0 | 2.167 |
| Vasundhara Enclave, Delhi - DPCC | 10 | 2 | 3.0 | 4.667 |
| Vasundhara, Ghaziabad - UPPCB | 10 | 2 | 1.5 | 3.0 |
| Vikas Sadan, Gurugram - HSPCB | 10 | 2 | 0.0 | 1.167 |
| Vivek Vihar, Delhi - DPCC | 10 | 2 | 3.5 | 8.167 |
| Wave City, Ghaziabad - UPPCB | 10 | 2 | 1.5 | 2.667 |
| Wazirpur, Delhi - DPCC | 10 | 2 | 2.5 | 5.333 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

