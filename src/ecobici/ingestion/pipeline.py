import logging
import os
from collections.abc import Iterator
from typing import Any

import dlt
from dlt.pipeline.exceptions import PipelineStepFailed
from dlt.sources.helpers.rest_client.client import RESTClient

from ecobici.ingestion.config import (
    BASE_URL,
    DATABASE_PATH_ENV_VAR,
    DATASET_NAME,
    DEFAULT_DATABASE_PATH,
    PIPELINE_NAME,
    REQUEST_TIMEOUT_SECONDS,
    SOURCE_NAME,
    STATION_INFORMATION_PATH,
    STATION_STATUS_PATH,
)
from ecobici.ingestion.extract import Station, extract_stations

logger = logging.getLogger(__name__)


def fetch_feed(path: str) -> dict[str, Any]:
    client = RESTClient(base_url=BASE_URL)
    logger.debug("GET %s%s", BASE_URL, path)

    response = client.get(path, timeout=REQUEST_TIMEOUT_SECONDS)
    response.raise_for_status()
    payload: dict[str, Any] = response.json()
    return payload


@dlt.resource(name="station_status", write_disposition="append")
def station_status() -> Iterator[list[Station]]:
    yield extract_stations(fetch_feed(STATION_STATUS_PATH), "station_status")


@dlt.resource(
    name="station_information",
    write_disposition="merge",
    primary_key="station_id",
    columns={"rental_methods": {"data_type": "json"}},
)
def station_information() -> Iterator[list[Station]]:
    yield extract_stations(fetch_feed(STATION_INFORMATION_PATH), "station_information")


@dlt.source(name=SOURCE_NAME)
def ecobici_gbfs_source() -> list[Any]:
    return [station_status(), station_information()]


def run_pipeline(database_path: str | None = None) -> None:
    path = database_path or os.environ.get(DATABASE_PATH_ENV_VAR, DEFAULT_DATABASE_PATH)
    pipeline = dlt.pipeline(
        pipeline_name=PIPELINE_NAME,
        destination=dlt.destinations.duckdb(path),
        dataset_name=DATASET_NAME,
    )
    logger.info("Starting pipeline %s into %s", PIPELINE_NAME, path)

    try:
        load_info = pipeline.run(ecobici_gbfs_source)
    except PipelineStepFailed as step_failed:
        logger.exception(
            "Pipeline %s failed at step %s", PIPELINE_NAME, step_failed.step
        )
        raise

    logger.info("Pipeline %s finished: %s", PIPELINE_NAME, load_info)
