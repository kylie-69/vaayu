# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 449
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 449 | 2.405 | 3.225 |
| rolling_mean_3 | 449 | 4.476 | 5.736 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 23 | 5 | 4.4 | 7.133 |
| Anand Vihar, Delhi - DPCC | 23 | 5 | 1.6 | 3.067 |
| Ashok Vihar, Delhi - DPCC | 23 | 5 | 3.8 | 6.867 |
| Aya Nagar, Delhi - IITM | 23 | 5 | 3.8 | 6.0 |
| Badarpur, Delhi-DPCC | 23 | 5 | 2.0 | 4.667 |
| Bawana, Delhi - DPCC | 23 | 5 | 2.4 | 2.733 |
| Burari Crossing, Delhi - IITM | 23 | 5 | 2.2 | 3.6 |
| Burari, Delhi-DPCC | 23 | 5 | 0.2 | 0.533 |
| CRRI Mathura Road, Delhi - IITM | 23 | 5 | 3.2 | 6.933 |
| Cantonment Area, Delhi - DPCC | 23 | 5 | 2.6 | 5.333 |
| Chandni Chowk, Delhi - IITM | 23 | 5 | 1.4 | 3.133 |
| Chhawla, Delhi-DPCC | 23 | 5 | 2.2 | 7.533 |
| Commonwealth Sports Complex, Delhi - DPCC | 23 | 5 | 2.2 | 4.8 |
| DTU, Delhi - CPCB | 23 | 5 | 1.0 | 2.2 |
| Dasna Dehat, Ghaziabad-UPPCB | 23 | 5 | 2.2 | 3.933 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 12 | 3 | 6.333 | 10.778 |
| Duhai, Ghaziabad-UPPCB | 23 | 5 | 1.0 | 1.667 |
| Dwarka-Sector 8, Delhi - DPCC | 23 | 5 | 3.4 | 6.133 |
| Gaur Yamuna City, Greater Noida-UPPCB | 23 | 5 | 0.8 | 2.267 |
| Gautam Buddha University, Greater Noida-UPPCB | 23 | 5 | 1.6 | 3.333 |
| Ghodi Bachheda, Greater Noida-UPPCB | 23 | 5 | 4.2 | 4.867 |
| Ghoga, Delhi-DPCC | 23 | 5 | 5.2 | 12.533 |
| Ghummanhera, Delhi-DPCC | 23 | 5 | 2.4 | 4.067 |
| Govindpuram, Ghaziabad - UPPCB | 23 | 5 | 0.4 | 0.933 |
| IGI Airport (T3), Delhi - IITM | 23 | 5 | 0.6 | 1.8 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 23 | 5 | 2.0 | 3.8 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 23 | 5 | 1.0 | 2.2 |
| IIT Delhi, Delhi - IITM | 23 | 5 | 2.0 | 3.667 |
| IMD Lodhi Road, Delhi - IITM | 23 | 5 | 1.2 | 1.0 |
| ITO, Delhi - CPCB | 23 | 5 | 3.8 | 8.4 |
| Indirapuram, Ghaziabad - UPPCB | 23 | 5 | 2.0 | 4.533 |
| JNU, Delhi - DPCC | 23 | 5 | 3.0 | 4.133 |
| Jahangirpuri, Delhi - DPCC | 23 | 5 | 2.0 | 3.733 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 23 | 5 | 4.6 | 8.067 |
| Jharoda Kalan, Delhi-DPCC | 23 | 5 | 1.6 | 2.533 |
| Karala, Delhi-DPCC | 23 | 5 | 0.0 | 0.067 |
| Knowledge Park - V, Greater Noida - UPPCB | 23 | 5 | 3.0 | 5.867 |
| Knowledge Park-III, Greater Noida - UPPCB | 23 | 5 | 0.4 | 0.533 |
| Lodhi Road, Delhi - IITM | 23 | 5 | 1.2 | 2.333 |
| Loni, Ghaziabad - UPPCB | 23 | 5 | 3.2 | 5.133 |
| Maidan Garhi, Delhi-DPCC | 23 | 5 | 1.6 | 3.2 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 23 | 5 | 3.2 | 7.2 |
| Mandir Marg, Delhi - DPCC | 23 | 5 | 3.8 | 7.6 |
| Mundka, Delhi - DPCC | 23 | 5 | 3.8 | 6.6 |
| NIH Narela, Delhi - DPCC | 23 | 5 | 1.4 | 2.667 |
| NISE Gwal Pahari, Gurugram - IITM | 23 | 5 | 1.6 | 2.533 |
| NSIT Dwarka, Delhi - CPCB | 23 | 5 | 1.0 | 2.533 |
| NSUT Jaffarpur, Delhi - DPCC | 23 | 5 | 1.8 | 2.733 |
| Najafgarh, Delhi - DPCC | 23 | 5 | 4.2 | 7.333 |
| Nangloi, Delhi-DPCC | 23 | 5 | 0.6 | 1.4 |
| Narela, Delhi - DPCC | 23 | 5 | 1.8 | 2.533 |
| Nehru Nagar, Delhi - DPCC | 23 | 5 | 5.6 | 9.467 |
| New Industrial Town, Faridabad - HSPCB | 23 | 5 | 0.2 | 0.2 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 23 | 5 | 1.4 | 1.933 |
| North Campus, DU, Delhi - IITM | 23 | 5 | 3.4 | 5.733 |
| Okhla Phase-2, Delhi - DPCC | 23 | 5 | 6.8 | 12.667 |
| Patparganj, Delhi - DPCC | 23 | 5 | 3.8 | 7.467 |
| Punjabi Bagh, Delhi - DPCC | 23 | 5 | 1.2 | 2.067 |
| Pusa, Delhi - DPCC | 23 | 5 | 2.2 | 4.133 |
| Pusa, Delhi - IITM | 23 | 5 | 1.8 | 4.467 |
| R K Puram, Delhi - DPCC | 23 | 5 | 5.2 | 10.133 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 23 | 5 | 3.4 | 6.133 |
| Sanjay Nagar, Ghaziabad - UPPCB | 23 | 5 | 1.4 | 2.667 |
| Sector 11, Faridabad - HSPCB | 23 | 5 | 0.2 | 0.667 |
| Sector 30, Faridabad - HSPCB | 23 | 5 | 2.2 | 4.8 |
| Sector-1, Noida - UPPCB | 23 | 5 | 0.6 | 1.4 |
| Sector-110, Noida-UPPCB | 23 | 5 | 0.4 | 0.467 |
| Sector-116, Noida - UPPCB | 23 | 5 | 0.8 | 2.4 |
| Sector-125, Noida - UPPCB | 23 | 5 | 0.8 | 1.467 |
| Sector-143, Noida-UPPCB | 23 | 5 | 3.0 | 4.933 |
| Sector-150, Noida-UPPCB | 23 | 5 | 0.8 | 1.6 |
| Sector-39, Noida-UPPCB | 23 | 5 | 1.0 | 2.0 |
| Sector-51, Gurugram - HSPCB | 23 | 5 | 2.6 | 4.867 |
| Sector-62, Noida - IITM | 23 | 5 | 2.6 | 6.0 |
| Shadipur, Delhi - CPCB | 23 | 5 | 0.4 | 0.933 |
| Shiv Nadar University, Greater Noida-UPPCB | 23 | 5 | 1.2 | 2.333 |
| Sirifort, Delhi - CPCB | 23 | 5 | 5.0 | 9.133 |
| Sonia Vihar, Delhi - DPCC | 23 | 5 | 4.8 | 8.867 |
| Sri Aurobindo Marg, Delhi - DPCC | 23 | 5 | 3.8 | 7.2 |
| Talkatora Garden, Delhi - DPCC | 23 | 5 | 2.8 | 5.733 |
| Teri Gram, Gurugram - HSPCB | 23 | 5 | 8.4 | 15.6 |
| Tikri Kalan, Delhi-DPCC | 23 | 5 | 3.6 | 4.867 |
| Uttam Nagar, Delhi-DPCC | 23 | 5 | 0.6 | 0.867 |
| Vasundhara Enclave, Delhi - DPCC | 23 | 5 | 0.0 | 0.467 |
| Vasundhara, Ghaziabad - UPPCB | 23 | 5 | 1.8 | 2.4 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 12 | 3 | 3.667 | 6.556 |
| Vikas Sadan, Gurugram - HSPCB | 23 | 5 | 4.0 | 4.2 |
| Vivek Vihar, Delhi - DPCC | 23 | 5 | 3.8 | 7.6 |
| Wave City, Ghaziabad - UPPCB | 23 | 5 | 3.4 | 7.467 |
| Wazirpur, Delhi - DPCC | 23 | 5 | 4.2 | 7.533 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

