import datetime, os, requests
from zoneinfo import ZoneInfo
from google.adk.agents import Agent
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

def get_weather(city: str) -> dict:
    """Retrieves the current weather report for any brazilian city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    url = 'https://api.hgbrasil.com/weather'
    city_normalized = city.lower().replace(" ", "")

    params = { 
        'city_name': city_normalized,
        'key': WEATHER_API_KEY
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return {
            "status": "error",
            "error_message": (
                f"Sorry, I couldn't find weather information for {city}."
            ),
        }


def get_current_time() -> dict:
    """Returns the current time in Brazil.

    Returns:
        dict: status and result or error msg.
    """

    tz = ZoneInfo("America/Sao_Paulo")
    now = datetime.datetime.now(tz)
    report = (
        f'The current time in Brazil is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'
    )
    return {"status": "success", "report": report}


root_agent = Agent(
    name="weather_time_agent",
    model="gemini-flash-latest",
    description=(
        "Agent to answer questions about the time and weather in a city."
    ),
    instruction=(
        "You are a helpful agent who can answer user questions about the time and weather in a city."
    ),
    tools=[get_weather, get_current_time],
)