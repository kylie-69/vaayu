# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 449
**Test horizon (minutes):** 60.0 / 60.0 / 120.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 449 | 2.33 | 3.273 |
| rolling_mean_3 | 449 | 4.427 | 5.813 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 22 | 5 | 3.8 | 5.533 |
| Anand Vihar, Delhi - DPCC | 22 | 5 | 1.4 | 3.133 |
| Ashok Vihar, Delhi - DPCC | 22 | 5 | 3.4 | 5.733 |
| Aya Nagar, Delhi - IITM | 22 | 5 | 3.8 | 6.0 |
| Badarpur, Delhi-DPCC | 22 | 5 | 2.2 | 5.867 |
| Bawana, Delhi - DPCC | 22 | 5 | 1.8 | 2.933 |
| Burari Crossing, Delhi - IITM | 22 | 5 | 2.2 | 2.667 |
| Burari, Delhi-DPCC | 22 | 5 | 0.2 | 0.867 |
| CRRI Mathura Road, Delhi - IITM | 22 | 5 | 3.4 | 8.0 |
| Cantonment Area, Delhi - DPCC | 22 | 5 | 2.8 | 5.467 |
| Chandni Chowk, Delhi - IITM | 22 | 5 | 2.0 | 4.867 |
| Chhawla, Delhi-DPCC | 22 | 5 | 6.8 | 12.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 22 | 5 | 2.4 | 5.467 |
| DTU, Delhi - CPCB | 22 | 5 | 1.4 | 2.2 |
| Dasna Dehat, Ghaziabad-UPPCB | 22 | 5 | 1.6 | 3.667 |
| Dr. Karni Singh Shooting Range, Delhi - DPCC | 11 | 3 | 4.333 | 8.889 |
| Duhai, Ghaziabad-UPPCB | 22 | 5 | 0.6 | 1.467 |
| Dwarka-Sector 8, Delhi - DPCC | 22 | 5 | 3.0 | 5.067 |
| Gaur Yamuna City, Greater Noida-UPPCB | 22 | 5 | 1.2 | 3.333 |
| Gautam Buddha University, Greater Noida-UPPCB | 22 | 5 | 1.6 | 3.533 |
| Ghodi Bachheda, Greater Noida-UPPCB | 22 | 5 | 3.0 | 4.933 |
| Ghoga, Delhi-DPCC | 22 | 5 | 6.8 | 16.0 |
| Ghummanhera, Delhi-DPCC | 22 | 5 | 2.2 | 4.267 |
| Govindpuram, Ghaziabad - UPPCB | 22 | 5 | 0.4 | 1.267 |
| IGI Airport (T3), Delhi - IITM | 22 | 5 | 1.2 | 2.333 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 22 | 5 | 2.0 | 3.267 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 22 | 5 | 1.2 | 2.467 |
| IIT Delhi, Delhi - IITM | 22 | 5 | 1.4 | 3.6 |
| IMD Lodhi Road, Delhi - IITM | 22 | 5 | 1.0 | 1.0 |
| ITO, Delhi - CPCB | 22 | 5 | 4.4 | 9.2 |
| Indirapuram, Ghaziabad - UPPCB | 22 | 5 | 2.4 | 5.4 |
| JNU, Delhi - DPCC | 22 | 5 | 1.6 | 2.267 |
| Jahangirpuri, Delhi - DPCC | 22 | 5 | 2.2 | 3.333 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 22 | 5 | 3.6 | 6.6 |
| Jharoda Kalan, Delhi-DPCC | 22 | 5 | 1.0 | 2.067 |
| Karala, Delhi-DPCC | 22 | 5 | 0.0 | 0.2 |
| Knowledge Park - V, Greater Noida - UPPCB | 22 | 5 | 2.6 | 6.133 |
| Knowledge Park-III, Greater Noida - UPPCB | 22 | 5 | 0.2 | 0.467 |
| Lodhi Road, Delhi - IITM | 22 | 5 | 1.0 | 2.267 |
| Loni, Ghaziabad - UPPCB | 22 | 5 | 2.2 | 3.6 |
| Maidan Garhi, Delhi-DPCC | 22 | 5 | 1.4 | 3.333 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 22 | 5 | 4.0 | 7.867 |
| Mandir Marg, Delhi - DPCC | 22 | 5 | 4.0 | 7.333 |
| Mundka, Delhi - DPCC | 22 | 5 | 3.2 | 5.133 |
| NIH Narela, Delhi - DPCC | 22 | 5 | 1.2 | 2.733 |
| NISE Gwal Pahari, Gurugram - IITM | 22 | 5 | 1.2 | 2.067 |
| NSIT Dwarka, Delhi - CPCB | 22 | 5 | 1.6 | 3.2 |
| NSUT Jaffarpur, Delhi - DPCC | 22 | 5 | 1.2 | 2.467 |
| Najafgarh, Delhi - DPCC | 22 | 5 | 3.6 | 6.4 |
| Nangloi, Delhi-DPCC | 22 | 5 | 0.8 | 1.667 |
| Narela, Delhi - DPCC | 22 | 5 | 2.0 | 2.4 |
| Nehru Nagar, Delhi - DPCC | 22 | 5 | 4.2 | 7.2 |
| New Industrial Town, Faridabad - HSPCB | 22 | 5 | 0.4 | 0.467 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 22 | 5 | 1.2 | 1.933 |
| North Campus, DU, Delhi - IITM | 22 | 5 | 3.0 | 4.533 |
| Okhla Phase-2, Delhi - DPCC | 22 | 5 | 6.2 | 11.0 |
| Patparganj, Delhi - DPCC | 22 | 5 | 3.8 | 7.133 |
| Punjabi Bagh, Delhi - DPCC | 22 | 5 | 1.8 | 2.4 |
| Pusa, Delhi - DPCC | 22 | 5 | 2.0 | 3.8 |
| Pusa, Delhi - IITM | 22 | 5 | 3.4 | 6.467 |
| R K Puram, Delhi - DPCC | 22 | 5 | 5.4 | 9.2 |
| Rauni, Greater Noida-UPPCB | 11 | 3 | 0.333 | 0.444 |
| Rohini, Delhi - DPCC | 22 | 5 | 3.8 | 5.667 |
| Sanjay Nagar, Ghaziabad - UPPCB | 22 | 5 | 1.2 | 2.6 |
| Sector 11, Faridabad - HSPCB | 22 | 5 | 0.4 | 0.933 |
| Sector 30, Faridabad - HSPCB | 22 | 5 | 2.2 | 5.533 |
| Sector-1, Noida - UPPCB | 22 | 5 | 0.8 | 1.6 |
| Sector-110, Noida-UPPCB | 22 | 5 | 0.4 | 0.267 |
| Sector-116, Noida - UPPCB | 22 | 5 | 1.4 | 3.533 |
| Sector-125, Noida - UPPCB | 22 | 5 | 0.6 | 1.333 |
| Sector-143, Noida-UPPCB | 22 | 5 | 2.0 | 3.733 |
| Sector-150, Noida-UPPCB | 22 | 5 | 0.8 | 1.533 |
| Sector-39, Noida-UPPCB | 22 | 5 | 1.4 | 3.0 |
| Sector-51, Gurugram - HSPCB | 22 | 5 | 2.6 | 5.6 |
| Sector-62, Noida - IITM | 22 | 5 | 3.4 | 6.533 |
| Shadipur, Delhi - CPCB | 22 | 5 | 0.4 | 1.133 |
| Shiv Nadar University, Greater Noida-UPPCB | 22 | 5 | 1.2 | 2.2 |
| Sirifort, Delhi - CPCB | 22 | 5 | 4.4 | 7.733 |
| Sonia Vihar, Delhi - DPCC | 22 | 5 | 4.2 | 7.6 |
| Sri Aurobindo Marg, Delhi - DPCC | 22 | 5 | 3.8 | 6.133 |
| Talkatora Garden, Delhi - DPCC | 22 | 5 | 2.8 | 5.867 |
| Teri Gram, Gurugram - HSPCB | 22 | 5 | 7.6 | 13.733 |
| Tikri Kalan, Delhi-DPCC | 22 | 5 | 3.8 | 4.933 |
| Uttam Nagar, Delhi-DPCC | 22 | 5 | 0.2 | 0.533 |
| Vasundhara Enclave, Delhi - DPCC | 22 | 5 | 0.0 | 1.533 |
| Vasundhara, Ghaziabad - UPPCB | 22 | 5 | 0.8 | 2.267 |
| Ved Vihar-Loni, Ghaziabad - UPPCB | 11 | 3 | 2.667 | 6.222 |
| Vikas Sadan, Gurugram - HSPCB | 22 | 5 | 2.0 | 3.067 |
| Vivek Vihar, Delhi - DPCC | 22 | 5 | 4.0 | 7.2 |
| Wave City, Ghaziabad - UPPCB | 22 | 5 | 3.4 | 8.933 |
| Wazirpur, Delhi - DPCC | 22 | 5 | 3.6 | 6.267 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

