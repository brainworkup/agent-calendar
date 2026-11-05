"""Tool registry and definitions."""

TOOLS = {}


def register_tool(name: str, fn):
    TOOLS[name] = fn
