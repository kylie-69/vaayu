# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 447
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 447 | 2.394 | 3.434 |
| rolling_mean_3 | 447 | 4.348 | 5.79 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 21 | 5 | 3.0 | 4.067 |
| Anand Vihar, Delhi - DPCC | 21 | 5 | 1.6 | 3.533 |
| Ashok Vihar, Delhi - DPCC | 21 | 5 | 2.4 | 4.267 |
| Aya Nagar, Delhi - IITM | 21 | 5 | 3.8 | 5.867 |
| Badarpur, Delhi-DPCC | 21 | 5 | 3.6 | 7.4 |
| Bawana, Delhi - DPCC | 21 | 5 | 1.8 | 2.067 |
| Burari Crossing, Delhi - IITM | 21 | 5 | 2.6 | 2.933 |
| Burari, Delhi-DPCC | 21 | 5 | 0.6 | 1.467 |
| CRRI Mathura Road, Delhi - IITM | 21 | 5 | 4.4 | 9.533 |
| Cantonment Area, Delhi - DPCC | 21 | 5 | 2.6 | 5.467 |
| Chandni Chowk, Delhi - IITM | 21 | 5 | 3.2 | 6.667 |
| Chhawla, Delhi-DPCC | 21 | 5 | 6.8 | 11.667 |
| Commonwealth Sports Complex, Delhi - DPCC | 21 | 5 | 3.0 | 6.067 |
| DTU, Delhi - CPCB | 21 | 5 | 1.6 | 1.8 |
| Dasna Dehat, Ghaziabad-UPPCB | 21 | 5 | 2.0 | 4.2 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 10 | 2 | 4.5 | 8.833 |
| Duhai, Ghaziabad-UPPCB | 21 | 5 | 0.8 | 1.8 |
| Dwarka-Sector 8, Delhi - DPCC | 21 | 5 | 2.6 | 4.267 |
| Gaur Yamuna City, Greater Noida-UPPCB | 21 | 5 | 2.0 | 4.467 |
| Gautam Buddha University, Greater Noida-UPPCB | 21 | 5 | 2.0 | 3.733 |
| Ghodi Bachheda, Greater Noida-UPPCB | 21 | 5 | 2.4 | 3.467 |
| Ghoga, Delhi-DPCC | 21 | 5 | 8.4 | 18.333 |
| Ghummanhera, Delhi-DPCC | 21 | 5 | 3.0 | 4.667 |
| Govindpuram, Ghaziabad - UPPCB | 21 | 5 | 0.8 | 1.8 |
| IGI Airport (T3), Delhi - IITM | 21 | 5 | 1.2 | 2.067 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 21 | 5 | 2.2 | 3.067 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 21 | 5 | 1.2 | 2.6 |
| IIT Delhi, Delhi - IITM | 21 | 5 | 2.2 | 4.133 |
| IMD Lodhi Road, Delhi - IITM | 21 | 5 | 1.0 | 1.267 |
| ITO, Delhi - CPCB | 21 | 5 | 5.0 | 9.333 |
| Indirapuram, Ghaziabad - UPPCB | 21 | 5 | 2.8 | 6.267 |
| JNU, Delhi - DPCC | 21 | 5 | 1.0 | 1.6 |
| Jahangirpuri, Delhi - DPCC | 21 | 5 | 2.0 | 2.533 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 21 | 5 | 3.2 | 5.533 |
| Jharoda Kalan, Delhi-DPCC | 21 | 5 | 1.2 | 2.2 |
| Karala, Delhi-DPCC | 21 | 5 | 0.2 | 0.4 |
| Knowledge Park - V, Greater Noida - UPPCB | 21 | 5 | 3.4 | 7.267 |
| Knowledge Park-III, Greater Noida - UPPCB | 21 | 5 | 0.4 | 0.733 |
| Lodhi Road, Delhi - IITM | 21 | 5 | 1.4 | 2.4 |
| Loni, Ghaziabad - UPPCB | 21 | 5 | 1.4 | 2.733 |
| Maidan Garhi, Delhi-DPCC | 21 | 5 | 2.0 | 3.8 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 21 | 5 | 4.0 | 7.533 |
| Mandir Marg, Delhi - DPCC | 21 | 5 | 3.4 | 6.4 |
| Mundka, Delhi - DPCC | 21 | 5 | 2.0 | 3.667 |
| NIH Narela, Delhi - DPCC | 21 | 5 | 1.4 | 3.267 |
| NISE Gwal Pahari, Gurugram - IITM | 21 | 5 | 1.2 | 1.867 |
| NSIT Dwarka, Delhi - CPCB | 21 | 5 | 1.4 | 3.333 |
| NSUT Jaffarpur, Delhi - DPCC | 21 | 5 | 1.6 | 3.133 |
| Najafgarh, Delhi - DPCC | 21 | 5 | 4.2 | 6.2 |
| Nangloi, Delhi-DPCC | 21 | 5 | 0.8 | 1.8 |
| Narela, Delhi - DPCC | 21 | 5 | 1.8 | 2.333 |
| Nehru Nagar, Delhi - DPCC | 21 | 5 | 3.2 | 5.333 |
| New Industrial Town, Faridabad - HSPCB | 21 | 5 | 0.4 | 0.667 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 21 | 5 | 1.2 | 2.0 |
| North Campus, DU, Delhi - IITM | 21 | 5 | 2.6 | 3.8 |
| Okhla Phase-2, Delhi - DPCC | 21 | 5 | 5.2 | 9.0 |
| Patparganj, Delhi - DPCC | 21 | 5 | 3.4 | 6.533 |
| Punjabi Bagh, Delhi - DPCC | 21 | 5 | 1.4 | 1.933 |
| Pusa, Delhi - DPCC | 21 | 5 | 1.8 | 3.467 |
| Pusa, Delhi - IITM | 21 | 5 | 3.6 | 7.133 |
| R K Puram, Delhi - DPCC | 21 | 5 | 4.0 | 7.2 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 21 | 5 | 3.0 | 4.2 |
| Sanjay Nagar, Ghaziabad - UPPCB | 21 | 5 | 1.4 | 2.867 |
| Sector 11, Faridabad - HSPCB | 21 | 5 | 0.6 | 0.867 |
| Sector 30, Faridabad - HSPCB | 21 | 5 | 3.4 | 6.467 |
| Sector-1, Noida - UPPCB | 21 | 5 | 0.8 | 1.667 |
| Sector-110, Noida-UPPCB | 21 | 5 | 0.6 | 0.667 |
| Sector-116, Noida - UPPCB | 21 | 5 | 2.0 | 4.4 |
| Sector-125, Noida - UPPCB | 21 | 5 | 0.8 | 1.467 |
| Sector-143, Noida-UPPCB | 21 | 5 | 1.8 | 3.333 |
| Sector-150, Noida-UPPCB | 21 | 5 | 0.8 | 1.4 |
| Sector-39, Noida-UPPCB | 21 | 5 | 1.8 | 3.333 |
| Sector-51, Gurugram - HSPCB | 21 | 5 | 3.2 | 6.933 |
| Sector-62, Noida - IITM | 21 | 5 | 3.4 | 5.8 |
| Shadipur, Delhi - CPCB | 21 | 5 | 0.8 | 1.467 |
| Shiv Nadar University, Greater Noida-UPPCB | 21 | 5 | 1.0 | 1.933 |
| Sirifort, Delhi - CPCB | 21 | 5 | 3.6 | 6.133 |
| Sonia Vihar, Delhi - DPCC | 21 | 5 | 3.8 | 5.933 |
| Sri Aurobindo Marg, Delhi - DPCC | 21 | 5 | 3.0 | 4.733 |
| Talkatora Garden, Delhi - DPCC | 21 | 5 | 3.2 | 5.8 |
| Teri Gram, Gurugram - HSPCB | 21 | 5 | 6.4 | 11.6 |
| Tikri Kalan, Delhi-DPCC | 21 | 5 | 3.4 | 5.467 |
| Uttam Nagar, Delhi-DPCC | 21 | 5 | 0.4 | 0.533 |
| Vasundhara Enclave, Delhi - DPCC | 21 | 5 | 1.4 | 3.4 |
| Vasundhara, Ghaziabad - UPPCB | 21 | 5 | 1.4 | 3.067 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 10 | 2 | 3.0 | 6.833 |
| Vikas Sadan, Gurugram - HSPCB | 21 | 5 | 1.8 | 2.667 |
| Vivek Vihar, Delhi - DPCC | 21 | 5 | 3.4 | 5.867 |
| Wave City, Ghaziabad - UPPCB | 21 | 5 | 5.4 | 11.2 |
| Wazirpur, Delhi - DPCC | 21 | 5 | 2.8 | 4.867 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

