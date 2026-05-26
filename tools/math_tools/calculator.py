from google.adk.tools import FunctionTool


def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b


add_tool = FunctionTool(func=add)
subtract_tool = FunctionTool(func=subtract)