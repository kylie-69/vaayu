# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 359
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 359 | 2.474 | 3.576 |
| rolling_mean_3 | 359 | 4.392 | 5.908 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 20 | 4 | 2.5 | 2.667 |
| Anand Vihar, Delhi - DPCC | 20 | 4 | 1.75 | 3.75 |
| Ashok Vihar, Delhi - DPCC | 20 | 4 | 2.5 | 3.583 |
| Aya Nagar, Delhi - IITM | 20 | 4 | 3.75 | 5.25 |
| Badarpur, Delhi-DPCC | 20 | 4 | 4.0 | 8.167 |
| Bawana, Delhi - DPCC | 20 | 4 | 1.0 | 1.083 |
| Burari Crossing, Delhi - IITM | 20 | 4 | 2.25 | 2.333 |
| Burari, Delhi-DPCC | 20 | 4 | 0.75 | 1.75 |
| CRRI Mathura Road, Delhi - IITM | 20 | 4 | 5.25 | 10.833 |
| Cantonment Area, Delhi - DPCC | 20 | 4 | 2.75 | 5.583 |
| Chandni Chowk, Delhi - IITM | 20 | 4 | 3.75 | 8.167 |
| Chhawla, Delhi-DPCC | 20 | 4 | 8.0 | 13.667 |
| Commonwealth Sports Complex, Delhi - DPCC | 20 | 4 | 3.5 | 6.667 |
| DTU, Delhi - CPCB | 20 | 4 | 1.75 | 1.75 |
| Dasna Dehat, Ghaziabad-UPPCB | 20 | 4 | 2.25 | 4.75 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 9 | 2 | 4.0 | 9.0 |
| Duhai, Ghaziabad-UPPCB | 20 | 4 | 1.0 | 2.083 |
| Dwarka-Sector 8, Delhi - DPCC | 20 | 4 | 2.75 | 4.0 |
| Gaur Yamuna City, Greater Noida-UPPCB | 20 | 4 | 2.5 | 5.5 |
| Gautam Buddha University, Greater Noida-UPPCB | 20 | 4 | 2.25 | 4.0 |
| Ghodi Bachheda, Greater Noida-UPPCB | 20 | 4 | 1.0 | 2.25 |
| Ghoga, Delhi-DPCC | 20 | 4 | 10.5 | 21.417 |
| Ghummanhera, Delhi-DPCC | 20 | 4 | 3.0 | 4.667 |
| Govindpuram, Ghaziabad - UPPCB | 20 | 4 | 1.0 | 2.083 |
| IGI Airport (T3), Delhi - IITM | 20 | 4 | 1.25 | 2.0 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 20 | 4 | 2.25 | 2.667 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 20 | 4 | 1.25 | 2.75 |
| IIT Delhi, Delhi - IITM | 20 | 4 | 2.25 | 4.167 |
| IMD Lodhi Road, Delhi - IITM | 20 | 4 | 0.75 | 1.25 |
| ITO, Delhi - CPCB | 20 | 4 | 5.0 | 9.417 |
| Indirapuram, Ghaziabad - UPPCB | 20 | 4 | 3.5 | 7.5 |
| JNU, Delhi - DPCC | 20 | 4 | 0.75 | 1.417 |
| Jahangirpuri, Delhi - DPCC | 20 | 4 | 1.75 | 1.75 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 20 | 4 | 3.25 | 4.917 |
| Jharoda Kalan, Delhi-DPCC | 20 | 4 | 1.25 | 2.167 |
| Karala, Delhi-DPCC | 20 | 4 | 0.25 | 0.5 |
| Knowledge Park - V, Greater Noida - UPPCB | 20 | 4 | 3.75 | 7.917 |
| Knowledge Park-III, Greater Noida - UPPCB | 20 | 4 | 0.5 | 0.833 |
| Lodhi Road, Delhi - IITM | 20 | 4 | 1.25 | 2.25 |
| Loni, Ghaziabad - UPPCB | 20 | 4 | 1.25 | 2.5 |
| Maidan Garhi, Delhi-DPCC | 20 | 4 | 2.0 | 4.0 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 20 | 4 | 4.0 | 7.583 |
| Mandir Marg, Delhi - DPCC | 20 | 4 | 3.5 | 6.083 |
| Mundka, Delhi - DPCC | 20 | 4 | 2.0 | 3.333 |
| NIH Narela, Delhi - DPCC | 20 | 4 | 1.5 | 3.417 |
| NISE Gwal Pahari, Gurugram - IITM | 20 | 4 | 1.25 | 1.75 |
| NSIT Dwarka, Delhi - CPCB | 20 | 4 | 1.75 | 3.667 |
| NSUT Jaffarpur, Delhi - DPCC | 20 | 4 | 1.5 | 3.167 |
| Najafgarh, Delhi - DPCC | 20 | 4 | 3.75 | 5.167 |
| Nangloi, Delhi-DPCC | 20 | 4 | 1.0 | 2.083 |
| Narela, Delhi - DPCC | 20 | 4 | 2.0 | 2.083 |
| Nehru Nagar, Delhi - DPCC | 20 | 4 | 2.75 | 4.083 |
| New Industrial Town, Faridabad - HSPCB | 20 | 4 | 0.5 | 0.75 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 20 | 4 | 1.25 | 2.0 |
| North Campus, DU, Delhi - IITM | 20 | 4 | 2.5 | 3.917 |
| Okhla Phase-2, Delhi - DPCC | 20 | 4 | 4.5 | 7.75 |
| Patparganj, Delhi - DPCC | 20 | 4 | 3.25 | 6.167 |
| Punjabi Bagh, Delhi - DPCC | 20 | 4 | 1.5 | 1.917 |
| Pusa, Delhi - DPCC | 20 | 4 | 2.0 | 3.417 |
| Pusa, Delhi - IITM | 20 | 4 | 4.25 | 8.417 |
| R K Puram, Delhi - DPCC | 20 | 4 | 3.75 | 6.5 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 20 | 4 | 2.75 | 3.0 |
| Sanjay Nagar, Ghaziabad - UPPCB | 20 | 4 | 1.5 | 3.167 |
| Sector 11, Faridabad - HSPCB | 20 | 4 | 0.5 | 0.833 |
| Sector 30, Faridabad - HSPCB | 20 | 4 | 3.75 | 7.0 |
| Sector-1, Noida - UPPCB | 20 | 4 | 0.75 | 1.75 |
| Sector-110, Noida-UPPCB | 20 | 4 | 0.75 | 0.75 |
| Sector-116, Noida - UPPCB | 20 | 4 | 2.5 | 5.083 |
| Sector-125, Noida - UPPCB | 20 | 4 | 0.75 | 1.5 |
| Sector-143, Noida-UPPCB | 20 | 4 | 2.0 | 3.5 |
| Sector-150, Noida-UPPCB | 20 | 4 | 0.75 | 1.417 |
| Sector-39, Noida-UPPCB | 20 | 4 | 1.75 | 3.75 |
| Sector-51, Gurugram - HSPCB | 20 | 4 | 3.75 | 7.333 |
| Sector-62, Noida - IITM | 20 | 4 | 3.25 | 5.583 |
| Shadipur, Delhi - CPCB | 20 | 4 | 0.75 | 1.583 |
| Shiv Nadar University, Greater Noida-UPPCB | 20 | 4 | 1.0 | 1.917 |
| Sirifort, Delhi - CPCB | 20 | 4 | 3.0 | 5.0 |
| Sonia Vihar, Delhi - DPCC | 20 | 4 | 3.25 | 4.417 |
| Sri Aurobindo Marg, Delhi - DPCC | 20 | 4 | 2.75 | 4.083 |
| Talkatora Garden, Delhi - DPCC | 20 | 4 | 3.5 | 5.75 |
| Teri Gram, Gurugram - HSPCB | 20 | 4 | 6.75 | 11.583 |
| Tikri Kalan, Delhi-DPCC | 20 | 4 | 4.0 | 6.667 |
| Uttam Nagar, Delhi-DPCC | 20 | 4 | 0.5 | 0.5 |
| Vasundhara Enclave, Delhi - DPCC | 20 | 4 | 1.75 | 4.25 |
| Vasundhara, Ghaziabad - UPPCB | 20 | 4 | 1.5 | 3.417 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 9 | 2 | 3.5 | 7.667 |
| Vikas Sadan, Gurugram - HSPCB | 20 | 4 | 1.75 | 2.417 |
| Vivek Vihar, Delhi - DPCC | 20 | 4 | 3.25 | 5.25 |
| Wave City, Ghaziabad - UPPCB | 20 | 4 | 6.25 | 12.75 |
| Wazirpur, Delhi - DPCC | 20 | 4 | 2.75 | 4.0 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

