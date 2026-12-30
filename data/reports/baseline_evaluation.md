# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 359
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 359 | 1.852 | 2.696 |
| rolling_mean_3 | 359 | 3.393 | 4.369 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 17 | 4 | 1.5 | 3.75 |
| Anand Vihar, Delhi - DPCC | 17 | 4 | 2.25 | 4.75 |
| Ashok Vihar, Delhi - DPCC | 17 | 4 | 1.0 | 2.667 |
| Aya Nagar, Delhi - IITM | 17 | 4 | 4.0 | 7.417 |
| Badarpur, Delhi-DPCC | 17 | 4 | 3.5 | 5.667 |
| Bawana, Delhi - DPCC | 17 | 4 | 1.25 | 2.25 |
| Burari Crossing, Delhi - IITM | 17 | 4 | 2.25 | 2.917 |
| Burari, Delhi-DPCC | 17 | 4 | 1.25 | 2.25 |
| CRRI Mathura Road, Delhi - IITM | 17 | 4 | 4.25 | 7.667 |
| Cantonment Area, Delhi - DPCC | 17 | 4 | 2.5 | 5.5 |
| Chandni Chowk, Delhi - IITM | 17 | 4 | 3.5 | 5.5 |
| Chhawla, Delhi-DPCC | 17 | 4 | 1.0 | 1.667 |
| Commonwealth Sports Complex, Delhi - DPCC | 17 | 4 | 2.5 | 4.583 |
| DTU, Delhi - CPCB | 17 | 4 | 2.5 | 4.417 |
| Dasna Dehat, Ghaziabad-UPPCB | 17 | 4 | 2.0 | 3.25 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 6 | 2 | 4.5 | 7.5 |
| Duhai, Ghaziabad-UPPCB | 17 | 4 | 1.25 | 2.25 |
| Dwarka-Sector 8, Delhi - DPCC | 17 | 4 | 0.5 | 1.0 |
| Gaur Yamuna City, Greater Noida-UPPCB | 17 | 4 | 2.5 | 3.417 |
| Gautam Buddha University, Greater Noida-UPPCB | 17 | 4 | 1.0 | 1.583 |
| Ghodi Bachheda, Greater Noida-UPPCB | 17 | 4 | 1.0 | 1.917 |
| Ghoga, Delhi-DPCC | 17 | 4 | 10.25 | 10.583 |
| Ghummanhera, Delhi-DPCC | 17 | 4 | 2.25 | 3.25 |
| Govindpuram, Ghaziabad - UPPCB | 17 | 4 | 1.25 | 2.25 |
| IGI Airport (T3), Delhi - IITM | 17 | 4 | 0.5 | 0.583 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 17 | 4 | 1.75 | 3.417 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 17 | 4 | 1.25 | 2.417 |
| IIT Delhi, Delhi - IITM | 17 | 4 | 2.5 | 2.833 |
| IMD Lodhi Road, Delhi - IITM | 17 | 4 | 0.75 | 1.333 |
| ITO, Delhi - CPCB | 17 | 4 | 3.25 | 5.5 |
| Indirapuram, Ghaziabad - UPPCB | 17 | 4 | 2.5 | 3.75 |
| JNU, Delhi - DPCC | 17 | 4 | 1.25 | 2.417 |
| Jahangirpuri, Delhi - DPCC | 17 | 4 | 0.75 | 2.583 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 17 | 4 | 1.25 | 3.583 |
| Jharoda Kalan, Delhi-DPCC | 17 | 4 | 1.25 | 1.667 |
| Karala, Delhi-DPCC | 17 | 4 | 0.25 | 0.25 |
| Knowledge Park - V, Greater Noida - UPPCB | 17 | 4 | 4.0 | 7.583 |
| Knowledge Park-III, Greater Noida - UPPCB | 17 | 4 | 0.5 | 1.0 |
| Lodhi Road, Delhi - IITM | 17 | 4 | 1.25 | 2.083 |
| Loni, Ghaziabad - UPPCB | 17 | 4 | 1.25 | 2.417 |
| Maidan Garhi, Delhi-DPCC | 17 | 4 | 1.75 | 3.0 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 17 | 4 | 2.5 | 5.917 |
| Mandir Marg, Delhi - DPCC | 17 | 4 | 2.25 | 5.667 |
| Mundka, Delhi - DPCC | 17 | 4 | 0.5 | 1.083 |
| NIH Narela, Delhi - DPCC | 17 | 4 | 3.0 | 5.75 |
| NISE Gwal Pahari, Gurugram - IITM | 17 | 4 | 0.5 | 1.5 |
| NSIT Dwarka, Delhi - CPCB | 17 | 4 | 1.0 | 1.833 |
| NSUT Jaffarpur, Delhi - DPCC | 17 | 4 | 3.5 | 6.333 |
| Najafgarh, Delhi - DPCC | 17 | 4 | 2.5 | 4.167 |
| Nangloi, Delhi-DPCC | 17 | 4 | 1.0 | 2.0 |
| Narela, Delhi - DPCC | 17 | 4 | 1.0 | 2.667 |
| Nehru Nagar, Delhi - DPCC | 17 | 4 | 1.5 | 2.333 |
| New Industrial Town, Faridabad - HSPCB | 17 | 4 | 0.75 | 1.917 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 17 | 4 | 1.5 | 3.417 |
| North Campus, DU, Delhi - IITM | 17 | 4 | 3.25 | 5.583 |
| Okhla Phase-2, Delhi - DPCC | 17 | 4 | 2.75 | 6.833 |
| Patparganj, Delhi - DPCC | 17 | 4 | 2.75 | 6.583 |
| Punjabi Bagh, Delhi - DPCC | 17 | 4 | 2.25 | 5.333 |
| Pusa, Delhi - DPCC | 17 | 4 | 1.0 | 3.417 |
| Pusa, Delhi - IITM | 17 | 4 | 1.75 | 3.083 |
| R K Puram, Delhi - DPCC | 17 | 4 | 1.5 | 4.167 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 17 | 4 | 1.25 | 3.5 |
| Sanjay Nagar, Ghaziabad - UPPCB | 17 | 4 | 1.5 | 2.417 |
| Sector 11, Faridabad - HSPCB | 17 | 4 | 1.0 | 1.75 |
| Sector 30, Faridabad - HSPCB | 17 | 4 | 2.25 | 2.917 |
| Sector-1, Noida - UPPCB | 17 | 4 | 1.0 | 2.0 |
| Sector-110, Noida-UPPCB | 17 | 4 | 1.0 | 2.0 |
| Sector-116, Noida - UPPCB | 17 | 4 | 2.5 | 4.25 |
| Sector-125, Noida - UPPCB | 17 | 4 | 0.75 | 1.583 |
| Sector-143, Noida-UPPCB | 17 | 4 | 0.25 | 0.333 |
| Sector-150, Noida-UPPCB | 17 | 4 | 0.0 | 0.083 |
| Sector-39, Noida-UPPCB | 17 | 4 | 1.75 | 2.833 |
| Sector-51, Gurugram - HSPCB | 17 | 4 | 4.0 | 8.333 |
| Sector-62, Noida - IITM | 17 | 4 | 2.0 | 4.5 |
| Shadipur, Delhi - CPCB | 17 | 4 | 1.0 | 1.917 |
| Shiv Nadar University, Greater Noida-UPPCB | 17 | 4 | 0.5 | 1.0 |
| Sirifort, Delhi - CPCB | 17 | 4 | 1.25 | 3.333 |
| Sonia Vihar, Delhi - DPCC | 17 | 4 | 0.5 | 1.333 |
| Sri Aurobindo Marg, Delhi - DPCC | 17 | 4 | 1.5 | 1.667 |
| Talkatora Garden, Delhi - DPCC | 17 | 4 | 1.5 | 3.25 |
| Teri Gram, Gurugram - HSPCB | 17 | 4 | 1.0 | 2.0 |
| Tikri Kalan, Delhi-DPCC | 17 | 4 | 3.5 | 6.833 |
| Uttam Nagar, Delhi-DPCC | 17 | 4 | 0.75 | 1.167 |
| Vasundhara Enclave, Delhi - DPCC | 17 | 4 | 3.25 | 4.833 |
| Vasundhara, Ghaziabad - UPPCB | 17 | 4 | 2.5 | 4.083 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 6 | 2 | 1.5 | 1.667 |
| Vikas Sadan, Gurugram - HSPCB | 17 | 4 | 1.0 | 1.667 |
| Vivek Vihar, Delhi - DPCC | 17 | 4 | 1.25 | 3.25 |
| Wave City, Ghaziabad - UPPCB | 17 | 4 | 5.0 | 7.0 |
| Wazirpur, Delhi - DPCC | 17 | 4 | 1.25 | 3.25 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

