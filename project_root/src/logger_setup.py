import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def _get_log_file_path() -> Path:
    # project_root/src/ -> project_root
    return Path(__file__).resolve().parents[1] / "bot.log"


def get_logger(name: str = "bot") -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    log_file = _get_log_file_path()
    log_file.parent.mkdir(parents=True, exist_ok=True)

    fh = RotatingFileHandler(str(log_file), maxBytes=1_000_000, backupCount=3)
    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    logger.addHandler(sh)

    return logger
