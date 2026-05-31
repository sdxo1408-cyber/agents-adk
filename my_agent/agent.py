from google.adk.agents.llm_agent import Agent
from datetime import datetime
import pytz

# City to timezone mapping
CITY_TIMEZONES = {
    "london": "Europe/London",
    "new york": "America/New_York",
    "tokyo": "Asia/Tokyo",
    "dubai": "Asia/Dubai",
    "mumbai": "Asia/Kolkata",
    "kanpur": "Asia/Kolkata",
    "sydney": "Australia/Sydney",
    "paris": "Europe/Paris",
    "singapore": "Asia/Singapore",
}

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    city_lower = city.lower().strip()
    timezone_str = CITY_TIMEZONES.get(city_lower)

    if not timezone_str:
        return {
            "status": "error",
            "message": f"Timezone for '{city}' not found."
        }

    tz = pytz.timezone(timezone_str)
    now = datetime.now(tz)
    formatted_time = now.strftime("%I:%M %p, %A %d %B %Y")

    return {
        "status": "success",
        "city": city,
        "timezone": timezone_str,
        "time": formatted_time
    }

root_agent = Agent(
    model='gemini-flash-latest',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a helpful assistant that tells the current time in cities. Use the 'get_current_time' tool for this purpose.",
    tools=[get_current_time],
)