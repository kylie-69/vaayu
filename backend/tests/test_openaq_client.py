from app.services.openaq_client import _latest_by_parameter, _utc_timestamp


def test_latest_by_parameter_normalizes_pollutant_values():
    records = [
        {
            "parameter": {"name": "pm25", "units": "µg/m³"},
            "value": 18.5,
            "datetime": {"utc": "2026-12-29T08:00:00Z"},
        },
        {
            "parameter": {"name": "no2", "units": "µg/m³"},
            "value": 7,
            "datetime": {"utc": "2026-12-29T08:10:00Z"},
        },
    ]

    pollutants, observed_at = _latest_by_parameter(records)

    assert pollutants["pm25"] == {"value": 18.5, "unit": "µg/m³"}
    assert pollutants["no2"] == {"value": 7, "unit": "µg/m³"}
    assert observed_at == "2026-12-29T08:10:00Z"


def test_latest_by_parameter_ignores_incomplete_records():
    pollutants, observed_at = _latest_by_parameter([{"value": 10}, {"parameter": {"name": "pm25"}}])

    assert pollutants == {}
    assert observed_at is None


def test_utc_timestamp_accepts_open_aq_datetime_object():
    assert _utc_timestamp({"utc": "2026-12-29T08:00:00Z"}) == "2026-12-29T08:00:00Z"
