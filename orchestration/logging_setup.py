"""Structured logging setup (JSON, hashed ids, no PII)."""

from __future__ import annotations

import hashlib
import logging

import structlog


def hash_id(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()[:12]


def configure_logging(level: str = "INFO") -> None:
    logging.basicConfig(level=level)
    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.getLevelName(level)),
        cache_logger_on_first_use=True,
    )
