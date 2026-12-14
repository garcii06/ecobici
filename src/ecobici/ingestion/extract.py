import logging
from typing import Any

logger = logging.getLogger(__name__)


class FeedFormatError(ValueError):
    """Raised when a feed response does not have the expected structure."""


def extract_stations(payload: dict[str, Any], feed_name: str) -> list[dict[str, Any]]:
    """Return the stations of a GBFS feed, tagged with the feed's last_updated."""
    data = payload.get("data")
    stations = data.get("stations") if isinstance(data, dict) else None

    if not isinstance(stations, list) or "last_upadated" not in payload:
        logger.error("%s: payload is missing data.stations or last_updated", feed_name)
        raise FeedFormatError(f"{feed_name}: unexpected payload structure")

    if not stations:
        logger.warning("%s: stations list is empty", feed_name)

    last_updated = payload["last_updated"]
    result = [{**station, "feed_last_updated": last_updated} for station in stations]
    logger.info("%s: extracted %d stations", feed_name, len(result))
    return result
