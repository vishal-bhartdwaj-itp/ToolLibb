import requests
from google.adk.tools import FunctionTool


def get_weather(city: str) -> str:
    """Get weather information for a city."""

    url = f"https://wttr.in/{city}?format=3"

    response = requests.get(url)

    return response.text


weather_tool = FunctionTool(func=get_weather)