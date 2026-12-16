"""Orchestrator agent: routes only. FINISH when done."""

FINISH = "FINISH"

from orchestration.supervisor import decide

__all__ = ["decide", "FINISH"]
