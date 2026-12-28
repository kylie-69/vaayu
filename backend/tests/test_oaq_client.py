from app.services.oaq_client import filter_stations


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
