"""Supervisor prompt wrapper. ROUTE_SCHEMA re-export."""

from orchestration.router import ROUTE_SCHEMA

PROMPT = open(__import__("pathlib").Path(__file__).with_name("supervisor.txt")).read() if False else ""

__all__ = ["ROUTE_SCHEMA"]
