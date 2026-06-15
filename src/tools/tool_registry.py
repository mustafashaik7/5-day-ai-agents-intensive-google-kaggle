"""Placeholder tool registry for agent tools."""

TOOLS = {}


def register_tool(name: str, function):
    """Register a callable tool by name."""
    TOOLS[name] = function
