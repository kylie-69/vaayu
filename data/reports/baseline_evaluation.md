# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 357
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 357 | 1.731 | 2.308 |
| rolling_mean_3 | 357 | 3.735 | 5.017 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 16 | 4 | 2.25 | 5.0 |
| Anand Vihar, Delhi - DPCC | 16 | 4 | 2.5 | 5.5 |
| Ashok Vihar, Delhi - DPCC | 16 | 4 | 1.5 | 3.833 |
| Aya Nagar, Delhi - IITM | 16 | 4 | 3.5 | 5.917 |
| Badarpur, Delhi-DPCC | 16 | 4 | 2.25 | 4.5 |
| Bawana, Delhi - DPCC | 16 | 4 | 1.25 | 3.25 |
| Burari Crossing, Delhi - IITM | 16 | 4 | 2.0 | 2.5 |
| Burari, Delhi-DPCC | 16 | 4 | 1.0 | 2.167 |
| CRRI Mathura Road, Delhi - IITM | 16 | 4 | 3.5 | 7.0 |
| Cantonment Area, Delhi - DPCC | 16 | 4 | 3.0 | 6.333 |
| Chandni Chowk, Delhi - IITM | 16 | 4 | 2.25 | 3.667 |
| Chhawla, Delhi-DPCC | 16 | 4 | 1.0 | 2.417 |
| Commonwealth Sports Complex, Delhi - DPCC | 16 | 4 | 2.0 | 4.75 |
| DTU, Delhi - CPCB | 16 | 4 | 2.75 | 6.25 |
| Dasna Dehat, Ghaziabad-UPPCB | 16 | 4 | 1.25 | 2.75 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 5 | 1 | 4.0 | 6.667 |
| Duhai, Ghaziabad-UPPCB | 16 | 4 | 1.0 | 2.167 |
| Dwarka-Sector 8, Delhi - DPCC | 16 | 4 | 1.25 | 2.583 |
| Gaur Yamuna City, Greater Noida-UPPCB | 16 | 4 | 1.0 | 1.833 |
| Gautam Buddha University, Greater Noida-UPPCB | 16 | 4 | 0.5 | 1.417 |
| Ghodi Bachheda, Greater Noida-UPPCB | 16 | 4 | 1.0 | 1.75 |
| Ghoga, Delhi-DPCC | 16 | 4 | 6.75 | 5.917 |
| Ghummanhera, Delhi-DPCC | 16 | 4 | 1.0 | 1.667 |
| Govindpuram, Ghaziabad - UPPCB | 16 | 4 | 1.0 | 2.083 |
| IGI Airport (T3), Delhi - IITM | 16 | 4 | 0.75 | 1.417 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 16 | 4 | 2.25 | 4.75 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 16 | 4 | 1.25 | 2.333 |
| IIT Delhi, Delhi - IITM | 16 | 4 | 2.0 | 3.333 |
| IMD Lodhi Road, Delhi - IITM | 16 | 4 | 1.0 | 2.0 |
| ITO, Delhi - CPCB | 16 | 4 | 2.25 | 13.5 |
| Indirapuram, Ghaziabad - UPPCB | 16 | 4 | 1.75 | 2.583 |
| JNU, Delhi - DPCC | 16 | 4 | 1.5 | 3.917 |
| Jahangirpuri, Delhi - DPCC | 16 | 4 | 1.5 | 4.667 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 16 | 4 | 2.0 | 5.5 |
| Jharoda Kalan, Delhi-DPCC | 16 | 4 | 1.0 | 1.333 |
| Karala, Delhi-DPCC | 16 | 4 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 16 | 4 | 3.5 | 8.0 |
| Knowledge Park-III, Greater Noida - UPPCB | 16 | 4 | 0.5 | 1.0 |
| Lodhi Road, Delhi - IITM | 16 | 4 | 0.75 | 1.75 |
| Loni, Ghaziabad - UPPCB | 16 | 4 | 1.25 | 2.333 |
| Maidan Garhi, Delhi-DPCC | 16 | 4 | 1.25 | 2.75 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 16 | 4 | 3.25 | 7.583 |
| Mandir Marg, Delhi - DPCC | 16 | 4 | 3.25 | 7.417 |
| Mundka, Delhi - DPCC | 16 | 4 | 0.75 | 1.0 |
| NIH Narela, Delhi - DPCC | 16 | 4 | 2.75 | 5.833 |
| NISE Gwal Pahari, Gurugram - IITM | 16 | 4 | 0.75 | 2.75 |
| NSIT Dwarka, Delhi - CPCB | 16 | 4 | 1.0 | 1.583 |
| NSUT Jaffarpur, Delhi - DPCC | 16 | 4 | 3.0 | 5.25 |
| Najafgarh, Delhi - DPCC | 16 | 4 | 1.5 | 2.667 |
| Nangloi, Delhi-DPCC | 16 | 4 | 1.0 | 2.083 |
| Narela, Delhi - DPCC | 16 | 4 | 1.5 | 4.167 |
| Nehru Nagar, Delhi - DPCC | 16 | 4 | 1.75 | 3.417 |
| New Industrial Town, Faridabad - HSPCB | 16 | 4 | 1.25 | 2.333 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 16 | 4 | 2.0 | 5.25 |
| North Campus, DU, Delhi - IITM | 16 | 4 | 3.5 | 7.0 |
| Okhla Phase-2, Delhi - DPCC | 16 | 4 | 3.75 | 9.0 |
| Patparganj, Delhi - DPCC | 16 | 4 | 3.75 | 8.25 |
| Punjabi Bagh, Delhi - DPCC | 16 | 4 | 2.5 | 7.333 |
| Pusa, Delhi - DPCC | 16 | 4 | 2.25 | 5.667 |
| Pusa, Delhi - IITM | 16 | 4 | 1.5 | 2.667 |
| R K Puram, Delhi - DPCC | 16 | 4 | 2.5 | 6.167 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 16 | 4 | 2.0 | 5.167 |
| Sanjay Nagar, Ghaziabad - UPPCB | 16 | 4 | 1.0 | 1.75 |
| Sector 11, Faridabad - HSPCB | 16 | 4 | 1.0 | 2.417 |
| Sector 30, Faridabad - HSPCB | 16 | 4 | 0.75 | 1.583 |
| Sector-1, Noida - UPPCB | 16 | 4 | 1.0 | 2.083 |
| Sector-110, Noida-UPPCB | 16 | 4 | 1.0 | 2.083 |
| Sector-116, Noida - UPPCB | 16 | 4 | 1.75 | 3.583 |
| Sector-125, Noida - UPPCB | 16 | 4 | 0.75 | 1.75 |
| Sector-143, Noida-UPPCB | 16 | 4 | 0.0 | 0.333 |
| Sector-150, Noida-UPPCB | 16 | 4 | 0.0 | 0.167 |
| Sector-39, Noida-UPPCB | 16 | 4 | 1.0 | 2.333 |
| Sector-51, Gurugram - HSPCB | 16 | 4 | 4.25 | 9.083 |
| Sector-62, Noida - IITM | 16 | 4 | 2.25 | 5.917 |
| Shadipur, Delhi - CPCB | 16 | 4 | 0.75 | 2.083 |
| Shiv Nadar University, Greater Noida-UPPCB | 16 | 4 | 0.5 | 1.167 |
| Sirifort, Delhi - CPCB | 16 | 4 | 2.0 | 4.833 |
| Sonia Vihar, Delhi - DPCC | 16 | 4 | 0.5 | 2.333 |
| Sri Aurobindo Marg, Delhi - DPCC | 16 | 4 | 1.5 | 2.417 |
| Talkatora Garden, Delhi - DPCC | 16 | 4 | 1.5 | 4.333 |
| Teri Gram, Gurugram - HSPCB | 16 | 4 | 1.0 | 2.083 |
| Tikri Kalan, Delhi-DPCC | 16 | 4 | 4.25 | 8.0 |
| Uttam Nagar, Delhi-DPCC | 16 | 4 | 0.75 | 1.667 |
| Vasundhara Enclave, Delhi - DPCC | 16 | 4 | 1.75 | 2.75 |
| Vasundhara, Ghaziabad - UPPCB | 16 | 4 | 1.75 | 3.167 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 5 | 1 | 1.0 | 0.667 |
| Vikas Sadan, Gurugram - HSPCB | 16 | 4 | 0.75 | 1.0 |
| Vivek Vihar, Delhi - DPCC | 16 | 4 | 1.75 | 4.833 |
| Wave City, Ghaziabad - UPPCB | 16 | 4 | 2.25 | 3.833 |
| Wazirpur, Delhi - DPCC | 16 | 4 | 1.75 | 4.583 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

