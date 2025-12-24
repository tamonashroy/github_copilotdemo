"""Configure application logging."""
from __future__ import annotations

import logging
import sys

from src.app.core.config import settings


def configure_logging() -> None:
    """Configure root logger for the application.

    This sets a simple info-level formatter. Do not log secrets here.
    """
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    handler = logging.StreamHandler(stream=sys.stdout)
    handler.setFormatter(
        logging.Formatter('%(asctime)s %(levelname)s [%(name)s] %(message)s')
    )
    root = logging.getLogger()
    root.setLevel(level)
    if not root.handlers:
        root.addHandler(handler)
