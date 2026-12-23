import logging
from pathlib import Path


def setup_logger(duration=None):

    # Define log directory
    log_dir = Path(__file__).resolve().parents[1] / "logs"

    # Create directory if it does not exist
    log_dir.mkdir(parents=True, exist_ok=True)

    # Define log filename based on duration
    if duration is None:
        prefix = "config"

    elif duration == 0:
        prefix = "full"

    else:
        prefix = f"{duration}_s"

    # Define log file path
    log_file = log_dir / f"{prefix}_log.txt"

    # Configure logging
    logging.basicConfig(
        level=logging.DEBUG,

        format="%(asctime)s | %(levelname)-8s | %(message)s",

        datefmt="%Y-%m-%d %H:%M:%S",

        handlers=[
            logging.FileHandler(
                log_file,
                mode="a",
                encoding="utf-8"
            ),
            logging.StreamHandler()
        ],

        force=True
    )

    # Configure third-party logging levels
    logging.getLogger("matplotlib").setLevel(logging.WARNING)
    logging.getLogger("PIL").setLevel(logging.WARNING)

    logger = logging.getLogger()

    logger.info("Logger initialized")
    logger.info("Log file: %s", log_file)

    return logger