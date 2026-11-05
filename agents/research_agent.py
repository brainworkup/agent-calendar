"""Research agent — gathers and synthesizes information."""

from .base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    def act(self, task: str) -> str:
        return f"[ResearchAgent] Investigating: {task}"
