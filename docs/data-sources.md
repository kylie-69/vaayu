# Candidate Data Sources

This is a source evaluation note, not a claim that ingestion is already implemented. Before using any source in a model, verify its coverage, terms, update cadence, units, station metadata, and historical availability.

## 1. Ground-level air quality

### CPCB / Open Government Data Platform India — primary candidate

- Catalogue: https://data.gov.in/catalog/real-time-air-quality-index
- Resource page: https://data.gov.in/resource/real-time-air-quality-index-various-locations
- The catalogue describes hourly station-level National AQI data and pollutant coverage including PM2.5, PM10, NO2, SO2, CO, and O3.
- The resource notes that automatically collected real-time readings may contain abnormal values or instrument errors.
- **Use:** identify Delhi NCR monitoring stations, collect station metadata and pollutant observations, and retain quality checks.
- **Caution:** AQI values are not interchangeable with raw pollutant concentrations. For pollutant modelling, use concentration measurements with units and averaging periods wherever available.

### OpenAQ — supplementary source / cross-check

- API documentation: https://docs.openaq.org/
- OpenAQ API v3 provides public air-quality measurements and metadata, including PM2.5, PM10, NO2, O3 and other parameters where contributed by providers.
- **Use:** discover additional station/sensor coverage and compare observations.
- **Caution:** OpenAQ explicitly does not represent every monitoring source worldwide. Confirm Delhi/NCR coverage and sensor history before depending on it. Use API v3; older v1/v2 endpoints are retired.

## 2. Meteorology

### Copernicus ERA5 — historical weather and atmospheric context

- Single-level guide: https://confluence.ecmwf.int/pages/viewpage.action?pageId=638829720
- Pressure-level guide: https://confluence.ecmwf.int/pages/viewpage.action?pageId=638820326
- ERA5 provides hourly single-level atmospheric data on a 0.25° grid; pressure-level time series are available at 6-hour intervals on a 0.25° grid.
- **Use:** historical weather features and vertical atmospheric context for exploratory analysis and model development.
- **Caution:** ERA5 is a reanalysis product, not a live observation feed or a future forecast. Its grid is not street-level. Forecast operations will need a forecast source with documented access and licensing.

Potential variables to evaluate include 2 m temperature, dew point, surface pressure, 10 m wind components, precipitation, and pressure-level temperature / wind profiles. PBL height availability and temporal consistency must be checked for the selected product.

## 3. Fire / stubble-burning activity

### NASA FIRMS — active-fire detections

- Overview: https://firms.modaps.eosdis.nasa.gov/
- API tutorial: https://firms.modaps.eosdis.nasa.gov/content/academy/data_api/firms_api_use.html
- FIRMS distributes near-real-time MODIS and VIIRS active-fire detections; an API MAP_KEY is required for API access.
- **Use:** derive regional fire-activity indicators and investigate potential upwind source activity.
- **Caution:** a satellite fire detection is not a direct measurement of smoke concentration or proof that a plume reached Delhi. Plume transport requires wind fields, timing, source context, and uncertainty-aware analysis.

## 4. Initial source priority

| Data need | First candidate | Role |
|---|---|---|
| Delhi NCR air quality | CPCB / data.gov.in | Primary station observations |
| Additional air-quality coverage | OpenAQ v3 | Supplement and cross-check |
| Historical meteorology | Copernicus ERA5 | Weather features and atmospheric context |
| Regional fire activity | NASA FIRMS | Potential source-activity indicators |

## 5. Ingestion rules

- Store raw source responses unchanged where licensing and storage terms permit.
- Record provider, station/sensor ID, coordinates, timestamp, timezone, parameter, unit, averaging period, and quality flags.
- Normalize timestamps to UTC internally; retain original local-time metadata.
- Do not silently interpolate long gaps or merge different averaging periods.
- Keep AQI, pollutant concentrations, reanalysis, forecast products, fire detections, and VAAYU-derived indicators in distinct fields/tables.
- Record retrieval time separately from observation/valid time.
- Verify source terms, API limits, credentials, and historical availability before production use.

## References

- CPCB / data.gov.in: https://data.gov.in/catalog/real-time-air-quality-index
- OpenAQ: https://docs.openaq.org/about/about
- Copernicus ERA5 single levels: https://confluence.ecmwf.int/pages/viewpage.action?pageId=638829720
- Copernicus ERA5 pressure levels: https://confluence.ecmwf.int/pages/viewpage.action?pageId=638820326
- NASA FIRMS: https://firms.modaps.eosdis.nasa.gov/
