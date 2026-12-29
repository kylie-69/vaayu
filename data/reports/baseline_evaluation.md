# VAAYU baseline AQI evaluation

**Input:** `/home/runner/work/vaayu/vaayu/backend/scripts/../../data/history/pollution_weather_history.csv`
**Task:** next_available_observation_AQI
**Test pairs:** 89
**Test horizon (minutes):** 60.0 / 60.0 / 60.0 (min / median / max)

## Aggregate test metrics

| Baseline | Samples | MAE | RMSE |
|---|---:|---:|---:|
| persistence | 89 | 0.944 | 1.649 |
| rolling_mean_3 | 89 | 1.337 | 2.231 |

## Station metrics

| Station | Available pairs | Test pairs | Persistence MAE | Rolling mean MAE |
|---|---:|---:|---:|---:|
| Alipur, Delhi - DPCC | 2 | 1 | 1.0 | 0.5 |
| Anand Vihar, Delhi - DPCC | 2 | 1 | 1.0 | 1.5 |
| Ashok Vihar, Delhi - DPCC | 2 | 1 | 0.0 | 0.0 |
| Aya Nagar, Delhi - IITM | 2 | 1 | 3.0 | 3.0 |
| Badarpur, Delhi-DPCC | 2 | 1 | 0.0 | 0.0 |
| Bawana, Delhi - DPCC | 2 | 1 | 2.0 | 1.5 |
| Burari Crossing, Delhi - IITM | 2 | 1 | 0.0 | 1.0 |
| Burari, Delhi-DPCC | 2 | 1 | 1.0 | 1.5 |
| CRRI Mathura Road, Delhi - IITM | 2 | 1 | 0.0 | 0.5 |
| Cantonment Area, Delhi - DPCC | 2 | 1 | 0.0 | 0.0 |
| Chandni Chowk, Delhi - IITM | 2 | 1 | 1.0 | 1.0 |
| Chhawla, Delhi-DPCC | 2 | 1 | 0.0 | 0.0 |
| Commonwealth Sports Complex, Delhi - DPCC | 2 | 1 | 0.0 | 0.5 |
| DTU, Delhi - CPCB | 2 | 1 | 2.0 | 1.5 |
| Dasna Dehat, Ghaziabad-UPPCB | 2 | 1 | 0.0 | 0.0 |
| Duhai, Ghaziabad-UPPCB | 2 | 1 | 0.0 | 0.5 |
| Dwarka-Sector 8, Delhi - DPCC | 2 | 1 | 1.0 | 1.5 |
| Gaur Yamuna City, Greater Noida-UPPCB | 2 | 1 | 0.0 | 0.5 |
| Gautam Buddha University, Greater Noida-UPPCB | 2 | 1 | 0.0 | 2.0 |
| Ghodi Bachheda, Greater Noida-UPPCB | 2 | 1 | 3.0 | 5.5 |
| Ghoga, Delhi-DPCC | 2 | 1 | 1.0 | 0.5 |
| Ghummanhera, Delhi-DPCC | 2 | 1 | 1.0 | 1.0 |
| Govindpuram, Ghaziabad - UPPCB | 2 | 1 | 0.0 | 1.0 |
| IGI Airport (T3), Delhi - IITM | 2 | 1 | 1.0 | 0.5 |
| IGNOU_Maidan Garhi, Delhi - DPCC | 2 | 1 | 0.0 | 0.0 |
| IHBAS, Dilshad Garden, Delhi - CPCB | 2 | 1 | 0.0 | 0.0 |
| IIT Delhi, Delhi - IITM | 2 | 1 | 0.0 | 0.0 |
| IMD Lodhi Road, Delhi - IITM | 2 | 1 | 0.0 | 0.5 |
| ITO, Delhi - CPCB | 2 | 1 | 0.0 | 0.0 |
| Indirapuram, Ghaziabad - UPPCB | 2 | 1 | 3.0 | 4.5 |
| JNU, Delhi - DPCC | 2 | 1 | 0.0 | 0.5 |
| Jahangirpuri, Delhi - DPCC | 2 | 1 | 0.0 | 0.5 |
| Jawaharlal Nehru Stadium, Delhi - DPCC | 2 | 1 | 1.0 | 1.0 |
| Jharoda Kalan, Delhi-DPCC | 2 | 1 | 1.0 | 1.5 |
| Karala, Delhi-DPCC | 2 | 1 | 0.0 | 0.0 |
| Knowledge Park - V, Greater Noida - UPPCB | 2 | 1 | 3.0 | 4.5 |
| Knowledge Park-III, Greater Noida - UPPCB | 2 | 1 | 0.0 | 0.5 |
| Lodhi Road, Delhi - IITM | 2 | 1 | 0.0 | 0.0 |
| Loni, Ghaziabad - UPPCB | 2 | 1 | 2.0 | 3.0 |
| Maidan Garhi, Delhi-DPCC | 2 | 1 | 0.0 | 0.5 |
| Major Dhyan Chand National Stadium, Delhi - DPCC | 2 | 1 | 1.0 | 1.5 |
| Mandir Marg, Delhi - DPCC | 2 | 1 | 0.0 | 0.0 |
| Mundka, Delhi - DPCC | 2 | 1 | 4.0 | 3.0 |
| NIH Narela, Delhi - DPCC | 2 | 1 | 0.0 | 0.0 |
| NISE Gwal Pahari, Gurugram - IITM | 2 | 1 | 0.0 | 0.0 |
| NSIT Dwarka, Delhi - CPCB | 2 | 1 | 0.0 | 0.0 |
| NSUT Jaffarpur, Delhi - DPCC | 2 | 1 | 0.0 | 0.0 |
| Najafgarh, Delhi - DPCC | 2 | 1 | 1.0 | 0.0 |
| Nangloi, Delhi-DPCC | 2 | 1 | 0.0 | 0.0 |
| Narela, Delhi - DPCC | 2 | 1 | 1.0 | 2.0 |
| Nehru Nagar, Delhi - DPCC | 2 | 1 | 5.0 | 9.5 |
| New Industrial Town, Faridabad - HSPCB | 2 | 1 | 0.0 | 0.0 |
| New Tehsil-Loni, Ghaziabad-UPPCB | 2 | 1 | 6.0 | 4.5 |
| North Campus, DU, Delhi - IITM | 2 | 1 | 0.0 | 0.5 |
| Okhla Phase-2, Delhi - DPCC | 2 | 1 | 1.0 | 1.0 |
| Patparganj, Delhi - DPCC | 2 | 1 | 2.0 | 2.5 |
| Punjabi Bagh, Delhi - DPCC | 2 | 1 | 1.0 | 0.0 |
| Pusa, Delhi - DPCC | 2 | 1 | 0.0 | 0.0 |
| Pusa, Delhi - IITM | 2 | 1 | 0.0 | 0.0 |
| R K Puram, Delhi - DPCC | 2 | 1 | 1.0 | 1.5 |
| Rauni, Greater Noida-UPPCB | 2 | 1 | 1.0 | 1.5 |
| Rohini, Delhi - DPCC | 2 | 1 | 0.0 | 1.0 |
| Sanjay Nagar, Ghaziabad - UPPCB | 2 | 1 | 0.0 | 0.0 |
| Sector 11, Faridabad - HSPCB | 2 | 1 | 0.0 | 0.5 |
| Sector 30, Faridabad - HSPCB | 2 | 1 | 1.0 | 1.5 |
| Sector-1, Noida - UPPCB | 2 | 1 | 1.0 | 1.0 |
| Sector-110, Noida-UPPCB | 2 | 1 | 0.0 | 0.5 |
| Sector-116, Noida - UPPCB | 2 | 1 | 1.0 | 1.0 |
| Sector-125, Noida - UPPCB | 2 | 1 | 0.0 | 0.5 |
| Sector-143, Noida-UPPCB | 2 | 1 | 2.0 | 2.0 |
| Sector-150, Noida-UPPCB | 2 | 1 | 2.0 | 2.5 |
| Sector-39, Noida-UPPCB | 2 | 1 | 0.0 | 0.5 |
| Sector-51, Gurugram - HSPCB | 2 | 1 | 3.0 | 4.5 |
| Sector-62, Noida - IITM | 2 | 1 | 2.0 | 1.5 |
| Shadipur, Delhi - CPCB | 2 | 1 | 0.0 | 0.5 |
| Shiv Nadar University, Greater Noida-UPPCB | 2 | 1 | 0.0 | 1.0 |
| Sirifort, Delhi - CPCB | 2 | 1 | 0.0 | 0.5 |
| Sonia Vihar, Delhi - DPCC | 2 | 1 | 2.0 | 4.0 |
| Sri Aurobindo Marg, Delhi - DPCC | 2 | 1 | 0.0 | 0.5 |
| Talkatora Garden, Delhi - DPCC | 2 | 1 | 1.0 | 1.0 |
| Teri Gram, Gurugram - HSPCB | 2 | 1 | 0.0 | 0.0 |
| Tikri Kalan, Delhi-DPCC | 2 | 1 | 2.0 | 3.0 |
| Uttam Nagar, Delhi-DPCC | 2 | 1 | 1.0 | 1.0 |
| Vasundhara Enclave, Delhi - DPCC | 2 | 1 | 0.0 | 2.0 |
| Vasundhara, Ghaziabad - UPPCB | 2 | 1 | 2.0 | 2.0 |
| Vikas Sadan, Gurugram - HSPCB | 2 | 1 | 7.0 | 10.0 |
| Vivek Vihar, Delhi - DPCC | 2 | 1 | 2.0 | 3.0 |
| Wave City, Ghaziabad - UPPCB | 2 | 1 | 1.0 | 1.5 |
| Wazirpur, Delhi - DPCC | 2 | 1 | 2.0 | 2.0 |

## Method and limitations

- Chronological split is performed independently per station; the final 20% of pairs form each station's test segment.
- Persistence predicts the next AQI as the current AQI. Rolling mean predicts it using up to the latest three AQI observations available at prediction time.
- Target is the next available observation, not a fixed one-hour forecast. Actual elapsed minutes are reported above.
- No weather fields or future observations are used by these baselines.
- Very small datasets may produce no test pairs; collect more history before interpreting performance.

