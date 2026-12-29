from app.services.normalizer import normalize_stations


def test_normalize_station_preserves_source_and_measurements():
    station = {
        "id": "cpcb-1420",
        "provider": "cpcb",
        "name": "Anand Vihar",
        "city": "Delhi",
        "state": "Delhi",
        "lat": 28.65,
        "lon": 77.30,
        "aqi": 240,
        "band": "poor",
        "ts": "2026-12-28T10:00:00Z",
        "pollutants": {"pm25": 90, "pm10": 150},
    }

    result = normalize_stations([station], "2026-12-28T10:05:00Z")

    assert len(result) == 1
    assert result[0]["station_id"] == "cpcb-1420"
    assert result[0]["source_snapshot_time"] == "2026-12-28T10:05:00Z"
    assert result[0]["source"] == "OAQ Data Broker mirror"
    assert result[0]["aqi"] == 240
    assert result[0]["pollutants"] == {"pm25": 90, "pm10": 150}
    assert result[0]["retrieved_at_utc"]


def test_normalize_station_handles_missing_pollutants():
    result = normalize_stations([{"id": "station-1"}], None)

    assert result[0]["pollutants"] == {}
    assert result[0]["station_id"] == "station-1"



def test_normalize_station_uses_selected_fallback_source():
    result = normalize_stations(
        [{"id": "station-1"}],
        "2026-12-29T12:30:00Z",
        "CPCB monitoring stations via India API (data.gov.in)",
    )

    assert result[0]["source"] == "CPCB monitoring stations via India API (data.gov.in)"
