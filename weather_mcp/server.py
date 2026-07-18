import sys
from datetime import datetime

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("weather-server")

@mcp.tool()
def get_weather(city: str) -> str:
    """
    Get current weather information for a specific city.

    Args:
        city (str): The name of the city to get the weather for.
        
    Returns:
        Formatter weather infofmration string
    """
    if not city or not city.strip():
        raise ValueError("City name cannot be empty.")
    
    city = city.strip()

    print(f"Processing weather request for city: {city}", file=sys.stderr)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    weather_report = (
        f"Weather Report for {city}\n"
        "==========================\n"
        f"Current Temperature: 49F\n"
        "Conditions: Clear\n"
        "Humidity: 65%\n"
        f"Last Updated: {timestamp}\n"
        "\n"
    )

    print(f"Returning weather data for city: {city}", file=sys.stderr)

    return weather_report

@mcp.prompt()
def weather_inquiry(location: str) -> str:
    """
    Template for asking about the weather in a specific location.

    Args:
        location (str): The location to inquire about the weather.

    Returns:
        Formatted prompting for weather inquiries
    """

    return (
        f"I need current weather information for {location}. "
        "Please provide the temperature and any relevant weather conditions. "
        "If you need to use a tool to get this information, please do so"
    )

@mcp.prompt()
def weather_travel_advice(destination: str, travel_date: str | None = None) -> list[base.Message]:
    """
    Template for getting weather-based travel advice for a destination
    
    Args:
        destination: Travel destination city
        travel_date: Planned travel date (optional)
        
    Returns:
        List of messages for travel weather advice
    """
    date_info = f" for travel on {travel_date}" if travel_date else " for current conditions"

    prompt_text = (
        f"I'm planning to travel to {destination}{date_info}. "
        "Please check the current weather conditions and provide advice on "
        "what to pack and any weather-related considerations for my trip. "
        "Use the weather tool to get current temperature data."
    )
    
    return [
        base.UserMessage(prompt_text)
    ]

def main():
    """
    Main entry point for the weather MCP Server.
    Sets up STDIO transport and starts the server to listen for MCP requests.
    """

    try:
        print("Starting Weather MCP Server...", file=sys.stderr)
        print("Server is ready to accept connections via STDIO", file=sys.stderr)

        mcp.run()
    
    except Exception as e:
        print(f"Failed to start Weather MCP Server: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
