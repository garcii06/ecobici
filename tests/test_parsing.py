from ecobici.ingestion.parsing import parse_station_id


def test_parse_station_id() -> None:
    assert parse_station_id("  42  ") == 42
