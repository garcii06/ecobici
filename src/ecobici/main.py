import logging

from dotenv import find_dotenv, load_dotenv

from ecobici.logging_config import configure_logging

logger = logging.getLogger(__name__)


def main() -> None:
    load_dotenv(find_dotenv(usecwd=True))
    configure_logging()
    logger.info("Logging is configured")
    logger.debug("Debug logging is on")


if __name__ == "__main__":
    main()
