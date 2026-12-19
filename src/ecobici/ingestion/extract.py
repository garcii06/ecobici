import logging
from typing import Any

logger = logging.getLogger(__name__)

Station = dict[str, Any]


class FeedFormatError(ValueError):
    """Raised when a feed response does not have the expected structure."""


def extract_stations(payload: dict[str, Any], feed_name: str) -> list[Station]:
    """Return the stations of a GBFS feed, tagged with the feed's last_updated."""
    data = payload.get("data")
    stations = data.get("stations") if isinstance(data, dict) else None

    if not isinstance(stations, list) or "last_updated" not in payload:
        logger.error(
            "%s: unexpected payload structure; top-level keys=%s, data type=%s",
            feed_name,
            sorted(payload),
            type(data).__name__,
        )
        raise FeedFormatError(f"{feed_name}: unexpected payload structure")

    if not stations:
        logger.warning("%s: stations list is empty", feed_name)

    last_updated = payload["last_updated"]
    result = [{**station, "feed_last_updated": last_updated} for station in stations]
    logger.info("%s: extracted %d stations", feed_name, len(result))
    return result
