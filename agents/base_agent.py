"""Base agent class for all agentic workflows."""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any


@dataclass
class BaseAgent:
    name: str
    role: str
    tools: list[str] = field(default_factory=list)
    memory: dict[str, Any] = field(default_factory=dict)

    def act(self, task: str) -> str:
        raise NotImplementedError("Subclasses must implement act()")

    def observe(self, observation: str) -> None:
        self.memory.setdefault("observations", []).append(observation)
