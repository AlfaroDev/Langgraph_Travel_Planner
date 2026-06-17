from state import TravelState
from tools.wikipedia_tool import fetch_destination_info
from tools.weather_tool import fetch_weather_forecast
 
 
def enrich_plan(state: TravelState) -> dict:
    """
    This node enriches the trip data by fetching destination details from Wikipedia and weather forecasts from Open-Meteo. 
    The retrieved information is later injected into the planning prompt, so it must run before itinerary generation.
    """
    destination = state["destination"]
    days = state["days"]
 
    destination_info = fetch_destination_info(destination)
    weather_forecast = fetch_weather_forecast(destination, days=days)
 
    return {
        "destination_info": destination_info,
        "weather_forecast": weather_forecast,
    }
 