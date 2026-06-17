import requests
 
GEOCODING_API = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_API   = "https://api.open-meteo.com/v1/forecast"
 
 
def _get_coordinates(destination: str) -> tuple[float, float, str] | None:
    """
    Resolves a destination name to (latitude, longitude, resolved_name).
    Returns None if the location cannot be found.
    """
    try:
        response = requests.get(
            GEOCODING_API,
            params={"name": destination, "count": 1, "language": "en", "format": "json"},
            timeout=10,
        )
        response.raise_for_status()
        results = response.json().get("results")
        if not results:
            return None
        top = results[0]
        return top["latitude"], top["longitude"], top["name"]
 
    except requests.exceptions.RequestException:
        return None
 
 
def fetch_weather_forecast(destination: str, days: int = 7) -> str:
    """
    Fetches a plain-text weather forecast for the destination.
    Returns a short summary suitable for injecting into a prompt.
    """
    coords = _get_coordinates(destination)
    if not coords:
        return f"Could not find location data for '{destination}'."
 
    lat, lon, resolved_name = coords
    days = max(1, min(days, 16))   # Open-Meteo supports 1–16 days
 
    try:
        response = requests.get(
            WEATHER_API,
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weathercode",
                "forecast_days": days,
                "timezone": "auto",
            },
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        daily = data.get("daily", {})
 
        dates     = daily.get("time", [])
        max_temps = daily.get("temperature_2m_max", [])
        min_temps = daily.get("temperature_2m_min", [])
        precip    = daily.get("precipitation_sum", [])
 
        lines = [f"Weather forecast for {resolved_name} ({days} days):"]
        for i, date in enumerate(dates):
            lines.append(
                f"  {date}: {min_temps[i]}°C – {max_temps[i]}°C, "
                f"precipitation {precip[i]}mm"
            )
        return "\n".join(lines)
 
    except requests.exceptions.RequestException as e:
        return f"Network error fetching weather for '{destination}': {e}"