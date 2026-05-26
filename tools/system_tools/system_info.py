import psutil
from google.adk.tools import FunctionTool


def get_cpu_usage() -> str:
    """Get current CPU usage."""
    cpu = psutil.cpu_percent(interval=1)
    return f"CPU Usage: {cpu}%"


system_tool = FunctionTool(func=get_cpu_usage)