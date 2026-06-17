import requests
 
WIKIPEDIA_API = "https://en.wikipedia.org/api/rest_v1/page/summary"
 
 
def fetch_destination_info(destination: str) -> str:
    """
    Fetches a plain-text summary of a destination from Wikipedia.
    Returns a short paragraph suitable for injecting into a prompt.
    """
    try:
        response = requests.get(
            f"{WIKIPEDIA_API}/{destination.replace(' ', '_')}",
            headers={"User-Agent": "langgraph-travel-planner/1.0"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        return data.get("extract", "No information found.")
 
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            return f"No Wikipedia article found for '{destination}'."
        return f"HTTP error fetching info for '{destination}': {e}"
 
    except requests.exceptions.RequestException as e:
        return f"Network error fetching info for '{destination}': {e}"