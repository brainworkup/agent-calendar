# Agent-Calendar

schedules all visitts onthe calendar

Agentic coding project scaffolded on 2026-11-05.

## Structure

```
cool-agent-1/
├── config/          # YAML configuration
├── data/            # Datasets, memory (long/short term), tool data
├── agents/          # Agent definitions and roles
├── skills/          # LLM Prompts, Instructions, and Personas
├── tools/           # Tool definitions and API integrations
├── workflows/       # Orchestration and task planning
├── observability/   # Logging, tracing, metrics
├── guardrails/      # Safety checks and ethics policy
└── tests/           # Test suites
```

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
cd cool-agent-1
uv sync
```

## Running

```bash
# Run a script
uv run python agents/base_agent.py

# Run tests
uv run pytest
```
![alt text](assets/SCR-20261104-ubro.jpeg)
