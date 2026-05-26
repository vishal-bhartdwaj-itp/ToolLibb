from google.adk.agents import Agent
from ToolLib.tools.registry import ALL_TOOLS

root_agent = Agent(
    name="tool_library_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a helpful AI assistant.
    Use tools whenever required.
    """,
    tools=ALL_TOOLS,
)