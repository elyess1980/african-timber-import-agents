"""Tool registry and sandbox."""

from __future__ import annotations

import ast
import sys
from dataclasses import dataclass
from typing import Any, Callable


class ToolError(Exception):
    """Typed tool error."""


@dataclass
class ToolSpec:
    name: str
    handler: Callable[..., Any]
    read_only: bool = True


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}

    def register(self, spec: ToolSpec) -> None:
        if spec.name in self._tools:
            raise ToolError(f"duplicate tool: {spec.name}")
        self._tools[spec.name] = spec

    def get(self, name: str) -> ToolSpec:
        if name not in self._tools:
            raise ToolError(f"unknown tool: {name}")
        return self._tools[name]

    def call(self, name: str, **kwargs: Any) -> Any:
        spec = self.get(name)
        try:
            return spec.handler(**kwargs)
        except Exception as exc:  # noqa: BLE001
            raise ToolError(f"{name} failed: {exc}") from exc

    def list_names(self) -> list[str]:
        return sorted(self._tools)


def ast_sandbox_ok(code: str) -> bool:
    """Refuse to execute arbitrary code on Windows; allow parse-only check elsewhere."""
    if sys.platform == "win32":
        return False
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False


REGISTRY = ToolRegistry()
