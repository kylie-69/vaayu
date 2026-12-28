# Candidate Data Sources

This note records candidate providers and current integration status. Provider coverage, licensing, update cadence, units, and metadata must be checked before scientific use.

## 1. Air quality — current prototype integration

### OAQ public mirror (CPCB / Airnet / Aurassure)

- API reference: https://oaq.pages.dev/docs/api/
- JSON snapshot: https://oaq.pages.dev/index.json
- Data-source notes: https://oaq.pages.dev/docs/data-sources/
- **Access:** public read-only JSON; no API key required.
- **Coverage:** the mirror reports roughly 650 stations across India and refreshes its snapshot hourly.
- **Current VAAYU use:** the FastAPI endpoint and CSV downloader read the station snapshot and filter Delhi NCR locations.
- **Important limitation:** this is an unofficial mirror, not the original monitoring authority. Its snapshot is hourly and may omit stations or pollutants. VAAYU preserves source snapshot time and station timestamps; users should cross-check important results against original provider records.

### CPCB / data.gov.in — alternative official API

- Catalogue: https://data.gov.in/catalog/real-time-air-quality-index
- Resource page: https://data.gov.in/resource/real-time-air-quality-index-various-locations
- The resource API uses a data.gov.in API key.
- **Potential use:** direct official resource access and independent cross-checking once credentials are available.
- **Status:** not required by the current prototype integration.

### OpenAQ — supplementary source

- API documentation: https://docs.openaq.org/
- **Potential use:** additional measurements and station metadata where coverage is available.
- **Caution:** confirm current API access requirements, Delhi/NCR coverage, units, and provider history before depending on it.

## 2. Meteorology

### Open-Meteo Forecast API — current prototype integration

- API documentation: https://open-meteo.com/en/docs
- **Access:** public forecast endpoint; no API key required for the free endpoint.
- **Current VAAYU use:** the FastAPI weather endpoint requests 72 hourly forecast values for a coordinate, defaulting to central Delhi.
- **Variables:** 2 m temperature, relative humidity, dew point, 10 m wind speed/direction, surface pressure, precipitation, cloud cover, boundary-layer height, and shortwave radiation.
- **Important limitation:** these are numerical weather-model fields, not station observations. The returned model grid-cell coordinates and units are preserved. Boundary-layer height is not the same thing as measured inversion strength. Review Open-Meteo attribution and usage terms before deployment.

### Copernicus ERA5 — historical weather and atmospheric context

- Single-level guide: https://confluence.ecmwf.int/pages/viewpage.action?pageId=638829720
- Pressure-level guide: https://confluence.ecmwf.int/pages/viewpage.action?pageId=638820326
- ERA5 provides hourly single-level atmospheric data on a 0.25° grid; pressure-level time series are available at 6-hour intervals on a 0.25° grid.
- **Potential use:** historical weather features and vertical atmospheric context for exploratory analysis and model development.
- **Caution:** ERA5 is reanalysis, not a live observation feed or future forecast. It is also not street-level. Forecast operations need a forecast source with documented access and licensing.

Potential variables include 2 m temperature, dew point, surface pressure, 10 m wind components, precipitation, and pressure-level temperature/wind profiles. Verify PBL-height availability and temporal consistency for the chosen product.

## 3. Fire / stubble-burning activity

### NASA FIRMS — active-fire detections

- Overview: https://firms.modaps.eosdis.nasa.gov/
- API tutorial: https://firms.modaps.eosdis.nasa.gov/content/academy/data_api/firms_api_use.html
- FIRMS distributes near-real-time MODIS and VIIRS active-fire detections; API access requires a MAP_KEY.
- **Potential use:** regional fire-activity indicators and investigation of potential upwind source activity.
- **Caution:** a satellite fire detection is not a direct measurement of smoke concentration or proof that a plume reached Delhi. Plume transport requires wind fields, timing, source context, and uncertainty-aware analysis.

## 4. Ingestion and data-quality rules

- Preserve provider, station ID, coordinates, observation timestamp, source snapshot timestamp, pollutant parameter, unit, and retrieval time wherever supplied.
- Normalize timestamps to UTC internally while retaining original timestamps and timezone metadata.
- Do not silently interpolate long gaps or merge different averaging periods.
- Keep AQI, pollutant concentrations, reanalysis, forecast products, fire detections, and VAAYU-derived indicators distinct.
- Record retrieval time separately from observation/valid time.
- Do not treat missing pollutant values as zero.
- Verify provider terms, API limits, and attribution requirements before production use.

## References

- OAQ API: https://oaq.pages.dev/docs/api/
- OAQ data sources and refresh process: https://oaq.pages.dev/docs/data-sources/
- CPCB / data.gov.in: https://data.gov.in/catalog/real-time-air-quality-index
- OpenAQ: https://docs.openaq.org/
- Copernicus ERA5: https://confluence.ecmwf.int/pages/viewpage.action?pageId=638829720
- NASA FIRMS: https://firms.modaps.eosdis.nasa.gov/
