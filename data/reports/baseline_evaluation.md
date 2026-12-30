# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 359
**Test horizon (minutes):** 60.0 / 120.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 359 | 2.167 | 3.359 |
| rolling_mean_3 | 359 | 3.658 | 5.048 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 18 | 4 | 1.5 | 2.917 |
| Anand Vihar, Delhi - DPCC | 18 | 4 | 2.0 | 4.333 |
| Ashok Vihar, Delhi - DPCC | 18 | 4 | 0.75 | 1.917 |
| Aya Nagar, Delhi - IITM | 18 | 4 | 3.5 | 6.0 |
| Badarpur, Delhi-DPCC | 18 | 4 | 4.0 | 7.083 |
| Bawana, Delhi - DPCC | 18 | 4 | 0.75 | 1.5 |
| Burari Crossing, Delhi - IITM | 18 | 4 | 2.75 | 2.917 |
| Burari, Delhi-DPCC | 18 | 4 | 1.0 | 2.167 |
| CRRI Mathura Road, Delhi - IITM | 18 | 4 | 5.75 | 9.75 |
| Cantonment Area, Delhi - DPCC | 18 | 4 | 3.0 | 5.667 |
| Chandni Chowk, Delhi - IITM | 18 | 4 | 4.25 | 7.333 |
| Chhawla, Delhi-DPCC | 18 | 4 | 7.5 | 8.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 18 | 4 | 2.5 | 4.833 |
| DTU, Delhi - CPCB | 18 | 4 | 2.5 | 3.417 |
| Dasna Dehat, Ghaziabad-UPPCB | 18 | 4 | 2.5 | 4.25 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 7 | 2 | 5.0 | 9.0 |
| Duhai, Ghaziabad-UPPCB | 18 | 4 | 1.25 | 2.417 |
| Dwarka-Sector 8, Delhi - DPCC | 18 | 4 | 0.75 | 0.833 |
| Gaur Yamuna City, Greater Noida-UPPCB | 18 | 4 | 3.0 | 5.0 |
| Gautam Buddha University, Greater Noida-UPPCB | 18 | 4 | 1.75 | 2.583 |
| Ghodi Bachheda, Greater Noida-UPPCB | 18 | 4 | 1.25 | 2.25 |
| Ghoga, Delhi-DPCC | 18 | 4 | 12.25 | 16.0 |
| Ghummanhera, Delhi-DPCC | 18 | 4 | 2.5 | 4.333 |
| Govindpuram, Ghaziabad - UPPCB | 18 | 4 | 1.25 | 2.417 |
| IGI Airport (T3), Delhi - IITM | 18 | 4 | 0.75 | 1.167 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 18 | 4 | 1.25 | 1.667 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 18 | 4 | 1.5 | 2.75 |
| IIT Delhi, Delhi - IITM | 18 | 4 | 2.25 | 2.75 |
| IMD Lodhi Road, Delhi - IITM | 18 | 4 | 1.0 | 1.333 |
| ITO, Delhi - CPCB | 18 | 4 | 4.25 | 7.167 |
| Indirapuram, Ghaziabad - UPPCB | 18 | 4 | 4.0 | 5.917 |
| JNU, Delhi - DPCC | 18 | 4 | 1.0 | 1.667 |
| Jahangirpuri, Delhi - DPCC | 18 | 4 | 0.5 | 1.167 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 18 | 4 | 1.0 | 2.5 |
| Jharoda Kalan, Delhi-DPCC | 18 | 4 | 1.25 | 2.25 |
| Karala, Delhi-DPCC | 18 | 4 | 0.25 | 0.417 |
| Knowledge Park - V, Greater Noida - UPPCB | 18 | 4 | 4.5 | 8.333 |
| Knowledge Park-III, Greater Noida - UPPCB | 18 | 4 | 0.5 | 1.0 |
| Lodhi Road, Delhi - IITM | 18 | 4 | 1.0 | 2.083 |
| Loni, Ghaziabad - UPPCB | 18 | 4 | 1.25 | 2.5 |
| Maidan Garhi, Delhi-DPCC | 18 | 4 | 2.0 | 3.583 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 18 | 4 | 3.25 | 6.0 |
| Mandir Marg, Delhi - DPCC | 18 | 4 | 2.25 | 4.833 |
| Mundka, Delhi - DPCC | 18 | 4 | 1.0 | 1.417 |
| NIH Narela, Delhi - DPCC | 18 | 4 | 2.25 | 5.167 |
| NISE Gwal Pahari, Gurugram - IITM | 18 | 4 | 0.5 | 1.083 |
| NSIT Dwarka, Delhi - CPCB | 18 | 4 | 1.75 | 2.75 |
| NSUT Jaffarpur, Delhi - DPCC | 18 | 4 | 2.5 | 5.833 |
| Najafgarh, Delhi - DPCC | 18 | 4 | 2.25 | 3.917 |
| Nangloi, Delhi-DPCC | 18 | 4 | 1.25 | 2.25 |
| Narela, Delhi - DPCC | 18 | 4 | 1.75 | 2.583 |
| Nehru Nagar, Delhi - DPCC | 18 | 4 | 1.0 | 1.583 |
| New Industrial Town, Faridabad - HSPCB | 18 | 4 | 0.75 | 1.667 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 18 | 4 | 1.25 | 2.583 |
| North Campus, DU, Delhi - IITM | 18 | 4 | 4.25 | 5.75 |
| Okhla Phase-2, Delhi - DPCC | 18 | 4 | 2.75 | 5.833 |
| Patparganj, Delhi - DPCC | 18 | 4 | 2.75 | 5.833 |
| Punjabi Bagh, Delhi - DPCC | 18 | 4 | 1.25 | 3.583 |
| Pusa, Delhi - DPCC | 18 | 4 | 1.25 | 2.667 |
| Pusa, Delhi - IITM | 18 | 4 | 4.0 | 5.667 |
| R K Puram, Delhi - DPCC | 18 | 4 | 2.25 | 4.083 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 18 | 4 | 1.25 | 2.583 |
| Sanjay Nagar, Ghaziabad - UPPCB | 18 | 4 | 2.0 | 3.333 |
| Sector 11, Faridabad - HSPCB | 18 | 4 | 1.0 | 1.667 |
| Sector 30, Faridabad - HSPCB | 18 | 4 | 2.75 | 4.5 |
| Sector-1, Noida - UPPCB | 18 | 4 | 1.0 | 2.0 |
| Sector-110, Noida-UPPCB | 18 | 4 | 1.0 | 1.5 |
| Sector-116, Noida - UPPCB | 18 | 4 | 2.75 | 5.0 |
| Sector-125, Noida - UPPCB | 18 | 4 | 0.75 | 1.5 |
| Sector-143, Noida-UPPCB | 18 | 4 | 1.0 | 1.167 |
| Sector-150, Noida-UPPCB | 18 | 4 | 0.5 | 0.5 |
| Sector-39, Noida-UPPCB | 18 | 4 | 2.0 | 3.5 |
| Sector-51, Gurugram - HSPCB | 18 | 4 | 3.75 | 7.833 |
| Sector-62, Noida - IITM | 18 | 4 | 2.0 | 4.083 |
| Shadipur, Delhi - CPCB | 18 | 4 | 1.0 | 1.917 |
| Shiv Nadar University, Greater Noida-UPPCB | 18 | 4 | 0.75 | 1.25 |
| Sirifort, Delhi - CPCB | 18 | 4 | 1.5 | 3.0 |
| Sonia Vihar, Delhi - DPCC | 18 | 4 | 0.5 | 1.0 |
| Sri Aurobindo Marg, Delhi - DPCC | 18 | 4 | 1.5 | 1.167 |
| Talkatora Garden, Delhi - DPCC | 18 | 4 | 1.75 | 3.25 |
| Teri Gram, Gurugram - HSPCB | 18 | 4 | 4.0 | 5.0 |
| Tikri Kalan, Delhi-DPCC | 18 | 4 | 5.0 | 5.583 |
| Uttam Nagar, Delhi-DPCC | 18 | 4 | 0.5 | 0.75 |
| Vasundhara Enclave, Delhi - DPCC | 18 | 4 | 3.0 | 5.75 |
| Vasundhara, Ghaziabad - UPPCB | 18 | 4 | 2.25 | 4.5 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 7 | 2 | 3.5 | 4.667 |
| Vikas Sadan, Gurugram - HSPCB | 18 | 4 | 1.0 | 1.917 |
| Vivek Vihar, Delhi - DPCC | 18 | 4 | 1.5 | 2.917 |
| Wave City, Ghaziabad - UPPCB | 18 | 4 | 6.5 | 10.583 |
| Wazirpur, Delhi - DPCC | 18 | 4 | 0.75 | 2.167 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

