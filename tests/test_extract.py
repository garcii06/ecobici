import copy
import logging
from typing import Any

import pytest

from ecobici.ingestion.extract import FeedFormatError, extract_stations

FEED_NAME = "station_status"


@pytest.fixture
def status_payload() -> dict[str, Any]:
    return {
        "last_updated": 1797209567,
        "ttl": 10,
        "data": {
            "stations": [
                {
                    "station_id": "1",
                    "num_bikes_available": 0,
                    "num_bikes_disabled": 4,
                    "num_docks_available": 35,
                    "num_docks_disabled": 0,
                    "is_installed": 1,
                    "is_renting": 1,
                    "is_returning": 1,
                    "last_reported": 1797209364,
                    "eightd_has_available_keys": False,
                    "is_charging": False,
                },
                {
                    "station_id": "5",
                    "num_bikes_available": 7,
                    "num_bikes_disabled": 1,
                    "num_docks_available": 11,
                    "num_docks_disabled": 0,
                    "is_installed": 1,
                    "is_renting": 1,
                    "is_returning": 1,
                    "last_reported": 1797202691,
                    "eightd_has_available_keys": False,
                    "is_charging": False,
                },
            ]
        },
    }


def test_adds_feed_last_updated_to_every_station(
    status_payload: dict[str, Any],
) -> None:
    result = extract_stations(status_payload, FEED_NAME)

    assert len(result) == 2
    assert all(row["feed_last_updated"] == 1797209567 for row in result)
    assert result[0]["station_id"] == "1"
    assert result[1]["num_bikes_available"] == 7


def test_does_not_modify_the_input(status_payload: dict[str, Any]) -> None:
    original = copy.deepcopy(status_payload)

    extract_stations(status_payload, FEED_NAME)

    assert status_payload == original


def test_empty_station_list_returns_empty_and_warns(
    status_payload: dict[str, Any], caplog: pytest.LogCaptureFixture
) -> None:
    status_payload["data"]["stations"] = []

    with caplog.at_level(logging.WARNING):
        result = extract_stations(status_payload, FEED_NAME)

    assert result == []
    assert any(record.levelno == logging.WARNING for record in caplog.records)


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"last_updated": 1797209567},
        {"last_updated": 1797209567, "data": None},
        {"last_updated": 1797209567, "data": {}},
        {"last_updated": 1797209567, "data": {"stations": "not a list"}},
        {"data": {"stations": []}},
    ],
    ids=[
        "empty",
        "no_data",
        "data_is_none",
        "no_stations",
        "stations_not_a_list",
        "no_last_updated",
    ],
)
def test_bad_structure_raises_and_logs_error(
    payload: dict[str, Any], caplog: pytest.LogCaptureFixture
) -> None:
    with (
        caplog.at_level(logging.ERROR),
        pytest.raises(FeedFormatError, match=FEED_NAME),
    ):
        extract_stations(payload, FEED_NAME)

    assert any(record.levelno == logging.ERROR for record in caplog.records)
