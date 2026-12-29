from app.services.oaq_client import (
    _cpcb_city_queries,
    _cpcb_timestamp,
    filter_stations,
    normalize_cpcb_station,
)


def test_filter_stations_keeps_delhi_ncr_cities():
    stations = [
        {"id": "1", "city": "Delhi"},
        {"id": "2", "city": "Gurugram"},
        {"id": "3", "city": "Bengaluru"},
        {"id": "4", "city": None},
    ]

    result = filter_stations(stations)

    assert [station["id"] for station in result] == ["1", "2"]


def test_filter_stations_matches_city_case_insensitively():
    stations = [
        {"id": "1", "city": "New Delhi"},
        {"id": "2", "city": "Delhi"},
        {"id": "3", "city": "Noida"},
    ]

    result = filter_stations(stations, "delhi")

    assert [station["id"] for station in result] == ["1", "2"]


def test_filter_stations_returns_empty_for_unknown_city():
    assert filter_stations([{"city": "Delhi"}], "Chennai") == []


def test_cpcb_timestamp_preserves_india_timezone():
    assert _cpcb_timestamp("2026-12-29 18:00") == "2026-12-29T18:00:00+05:30"


def test_cpcb_timestamp_keeps_aware_timestamp():
    assert _cpcb_timestamp("2026-12-29T12:30:00Z") == "2026-12-29T12:30:00+00:00"


def test_cpcb_ncr_queries_cover_major_city_groups():
    assert _cpcb_city_queries("Delhi NCR") == (
        "Delhi", "Gurugram", "Faridabad", "Ghaziabad", "Noida", "Greater Noida"
    )
    assert _cpcb_city_queries("Gurgaon") == ("Gurugram",)


def test_normalize_cpcb_station_maps_station_and_pollutant_fields():
    station = normalize_cpcb_station({
        "station": "Anand Vihar, Delhi - DPCC",
        "city": "Delhi",
        "state": "Delhi",
        "latitude": 28.6476,
        "longitude": 77.3158,
        "updated": "2026-12-29 18:00",
        "aqi": 287,
        "category": "Poor",
        "main_pollutant": "PM2.5",
        "pollutants": {
            "PM2.5": {"min": 150, "max": 310, "avg": 280},
            "PM10": {"min": 100, "max": 220, "avg": 180},
            "NO2": {"min": 20, "max": 70, "avg": 55},
            "SO2": {"min": None, "max": None, "avg": None},
        },
    })

    assert station["id"] == "Anand Vihar, Delhi - DPCC"
    assert station["provider"] == "CPCB"
    assert station["aqi"] == 287
    assert station["band"] == "Poor"
    assert station["ts"] == "2026-12-29T18:00:00+05:30"
    assert station["pollutants"]["pm25"] == {"value": 280}
    assert station["pollutants"]["pm10"] == {"value": 180}
    assert station["pollutants"]["no2"] == {"value": 55}
    assert station["pollutants"]["so2"] == {}
