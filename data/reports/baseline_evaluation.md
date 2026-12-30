# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 359
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 359 | 2.323 | 3.477 |
| rolling_mean_3 | 359 | 4.032 | 5.538 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 19 | 4 | 1.5 | 2.0 |
| Anand Vihar, Delhi - DPCC | 19 | 4 | 2.0 | 4.083 |
| Ashok Vihar, Delhi - DPCC | 19 | 4 | 1.25 | 2.083 |
| Aya Nagar, Delhi - IITM | 19 | 4 | 3.25 | 5.083 |
| Badarpur, Delhi-DPCC | 19 | 4 | 4.25 | 8.083 |
| Bawana, Delhi - DPCC | 19 | 4 | 1.0 | 1.083 |
| Burari Crossing, Delhi - IITM | 19 | 4 | 2.75 | 3.0 |
| Burari, Delhi-DPCC | 19 | 4 | 1.0 | 2.083 |
| CRRI Mathura Road, Delhi - IITM | 19 | 4 | 5.5 | 10.75 |
| Cantonment Area, Delhi - DPCC | 19 | 4 | 2.75 | 5.583 |
| Chandni Chowk, Delhi - IITM | 19 | 4 | 4.5 | 8.5 |
| Chhawla, Delhi-DPCC | 19 | 4 | 7.5 | 12.333 |
| Commonwealth Sports Complex, Delhi - DPCC | 19 | 4 | 3.5 | 6.0 |
| DTU, Delhi - CPCB | 19 | 4 | 1.75 | 2.25 |
| Dasna Dehat, Ghaziabad-UPPCB | 19 | 4 | 2.5 | 4.833 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 8 | 2 | 5.0 | 9.833 |
| Duhai, Ghaziabad-UPPCB | 19 | 4 | 1.0 | 2.25 |
| Dwarka-Sector 8, Delhi - DPCC | 19 | 4 | 2.25 | 2.417 |
| Gaur Yamuna City, Greater Noida-UPPCB | 19 | 4 | 3.0 | 5.833 |
| Gautam Buddha University, Greater Noida-UPPCB | 19 | 4 | 1.75 | 3.25 |
| Ghodi Bachheda, Greater Noida-UPPCB | 19 | 4 | 1.25 | 2.417 |
| Ghoga, Delhi-DPCC | 19 | 4 | 12.0 | 20.083 |
| Ghummanhera, Delhi-DPCC | 19 | 4 | 2.75 | 4.667 |
| Govindpuram, Ghaziabad - UPPCB | 19 | 4 | 1.0 | 2.25 |
| IGI Airport (T3), Delhi - IITM | 19 | 4 | 0.75 | 1.417 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 19 | 4 | 1.5 | 1.583 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 19 | 4 | 1.5 | 2.917 |
| IIT Delhi, Delhi - IITM | 19 | 4 | 2.25 | 3.583 |
| IMD Lodhi Road, Delhi - IITM | 19 | 4 | 0.75 | 1.167 |
| ITO, Delhi - CPCB | 19 | 4 | 4.5 | 8.417 |
| Indirapuram, Ghaziabad - UPPCB | 19 | 4 | 4.0 | 7.5 |
| JNU, Delhi - DPCC | 19 | 4 | 1.0 | 1.583 |
| Jahangirpuri, Delhi - DPCC | 19 | 4 | 1.0 | 0.917 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 19 | 4 | 2.0 | 3.083 |
| Jharoda Kalan, Delhi-DPCC | 19 | 4 | 1.0 | 2.25 |
| Karala, Delhi-DPCC | 19 | 4 | 0.25 | 0.5 |
| Knowledge Park - V, Greater Noida - UPPCB | 19 | 4 | 4.0 | 8.333 |
| Knowledge Park-III, Greater Noida - UPPCB | 19 | 4 | 0.5 | 0.833 |
| Lodhi Road, Delhi - IITM | 19 | 4 | 1.0 | 2.083 |
| Loni, Ghaziabad - UPPCB | 19 | 4 | 1.25 | 2.5 |
| Maidan Garhi, Delhi-DPCC | 19 | 4 | 2.0 | 3.917 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 19 | 4 | 3.75 | 6.75 |
| Mandir Marg, Delhi - DPCC | 19 | 4 | 2.75 | 5.0 |
| Mundka, Delhi - DPCC | 19 | 4 | 1.5 | 2.333 |
| NIH Narela, Delhi - DPCC | 19 | 4 | 1.75 | 4.25 |
| NISE Gwal Pahari, Gurugram - IITM | 19 | 4 | 1.0 | 1.167 |
| NSIT Dwarka, Delhi - CPCB | 19 | 4 | 2.0 | 3.5 |
| NSUT Jaffarpur, Delhi - DPCC | 19 | 4 | 2.0 | 4.333 |
| Najafgarh, Delhi - DPCC | 19 | 4 | 3.0 | 4.0 |
| Nangloi, Delhi-DPCC | 19 | 4 | 1.0 | 2.167 |
| Narela, Delhi - DPCC | 19 | 4 | 2.0 | 2.167 |
| Nehru Nagar, Delhi - DPCC | 19 | 4 | 1.75 | 2.417 |
| New Industrial Town, Faridabad - HSPCB | 19 | 4 | 0.75 | 1.167 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 19 | 4 | 1.0 | 2.0 |
| North Campus, DU, Delhi - IITM | 19 | 4 | 3.5 | 5.583 |
| Okhla Phase-2, Delhi - DPCC | 19 | 4 | 3.5 | 6.25 |
| Patparganj, Delhi - DPCC | 19 | 4 | 3.0 | 5.75 |
| Punjabi Bagh, Delhi - DPCC | 19 | 4 | 1.25 | 2.333 |
| Pusa, Delhi - DPCC | 19 | 4 | 1.5 | 2.667 |
| Pusa, Delhi - IITM | 19 | 4 | 4.25 | 7.5 |
| R K Puram, Delhi - DPCC | 19 | 4 | 3.0 | 5.0 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 19 | 4 | 1.5 | 1.917 |
| Sanjay Nagar, Ghaziabad - UPPCB | 19 | 4 | 1.5 | 3.333 |
| Sector 11, Faridabad - HSPCB | 19 | 4 | 0.5 | 1.167 |
| Sector 30, Faridabad - HSPCB | 19 | 4 | 3.5 | 6.083 |
| Sector-1, Noida - UPPCB | 19 | 4 | 1.0 | 2.0 |
| Sector-110, Noida-UPPCB | 19 | 4 | 1.0 | 1.167 |
| Sector-116, Noida - UPPCB | 19 | 4 | 2.5 | 5.167 |
| Sector-125, Noida - UPPCB | 19 | 4 | 0.75 | 1.5 |
| Sector-143, Noida-UPPCB | 19 | 4 | 1.75 | 2.5 |
| Sector-150, Noida-UPPCB | 19 | 4 | 0.75 | 1.083 |
| Sector-39, Noida-UPPCB | 19 | 4 | 2.0 | 3.917 |
| Sector-51, Gurugram - HSPCB | 19 | 4 | 3.5 | 7.333 |
| Sector-62, Noida - IITM | 19 | 4 | 2.5 | 4.5 |
| Shadipur, Delhi - CPCB | 19 | 4 | 0.75 | 1.75 |
| Shiv Nadar University, Greater Noida-UPPCB | 19 | 4 | 1.0 | 1.667 |
| Sirifort, Delhi - CPCB | 19 | 4 | 2.25 | 3.667 |
| Sonia Vihar, Delhi - DPCC | 19 | 4 | 1.5 | 2.0 |
| Sri Aurobindo Marg, Delhi - DPCC | 19 | 4 | 2.0 | 2.5 |
| Talkatora Garden, Delhi - DPCC | 19 | 4 | 2.5 | 4.167 |
| Teri Gram, Gurugram - HSPCB | 19 | 4 | 5.25 | 8.25 |
| Tikri Kalan, Delhi-DPCC | 19 | 4 | 5.5 | 6.833 |
| Uttam Nagar, Delhi-DPCC | 19 | 4 | 0.5 | 0.583 |
| Vasundhara Enclave, Delhi - DPCC | 19 | 4 | 2.25 | 5.333 |
| Vasundhara, Ghaziabad - UPPCB | 19 | 4 | 1.75 | 4.083 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 8 | 2 | 4.5 | 7.333 |
| Vikas Sadan, Gurugram - HSPCB | 19 | 4 | 1.75 | 2.083 |
| Vivek Vihar, Delhi - DPCC | 19 | 4 | 2.25 | 3.667 |
| Wave City, Ghaziabad - UPPCB | 19 | 4 | 6.5 | 12.5 |
| Wazirpur, Delhi - DPCC | 19 | 4 | 1.5 | 2.417 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

