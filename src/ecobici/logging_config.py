import logging
import os
import sys

LOG_LEVEL_ENV_VAR = "ECOBICI_LOG_LEVEL"
DEFAULT_LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"


def configure_logging(level: str | None = None) -> None:
    requested = level or os.environ.get(LOG_LEVEL_ENV_VAR) or DEFAULT_LOG_LEVEL
    level_name = requested.upper()
    known_levels = logging.getLevelNamesMapping()
    numeric_level = known_levels.get(level_name, logging.INFO)

    logging.basicConfig(level=numeric_level, format=LOG_FORMAT, stream=sys.stdout)
    logging.getLogger("urllib3").setLevel(logging.WARNING)

    if level_name not in known_levels:
        logging.getLogger(__name__).warning(
            "Unknown log level %r, using INFO", level_name
        )
