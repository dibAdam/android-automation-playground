from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict, Optional

from .helpers import ensure_directory, load_yaml

_LOGGER_CACHE: Dict[str, logging.Logger] = {}


def _resolve_settings(settings: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    if settings:
        return settings
    return load_yaml("config/settings.yaml").get("logging", {})


def get_logger(name: str = "auto-android", settings: Optional[Dict[str, Any]] = None) -> logging.Logger:
    """Return a configured logger. Reuses the same instance per name."""
    if name in _LOGGER_CACHE:
        return _LOGGER_CACHE[name]

    log_settings = _resolve_settings(settings)
    log_level = log_settings.get("level", "INFO").upper()
    log_file = log_settings.get("file", "./logs/automation.log")

    ensure_directory(Path(log_file).parent)

    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level, logging.INFO))
    logger.propagate = False

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    _LOGGER_CACHE[name] = logger
    return logger
