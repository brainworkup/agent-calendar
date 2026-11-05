"""Code agent — writes, reviews, and refactors code."""

from .base_agent import BaseAgent


class CodeAgent(BaseAgent):
    def act(self, task: str) -> str:
        return f"[CodeAgent] Working on: {task}"
