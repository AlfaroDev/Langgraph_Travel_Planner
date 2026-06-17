from state import TravelState
 
REQUIRED_FIELDS = ["destination", "days"]
 
 
def collect_input(state: TravelState) -> dict:
    """
    This node validates and standardizes user input before the workflow begins. 
    It fails fast by raising an error when required fields are missing, preventing issues from surfacing later during itinerary generation.
    """
    missing = [f for f in REQUIRED_FIELDS if not state.get(f)]
    if missing:
        raise ValueError(f"Missing required input(s): {', '.join(missing)}")
 
    preferences = state.get("preferences") or ["general sightseeing"]
    budget = state.get("budget") or "medium"
 
    return {
        "preferences": preferences,
        "budget": budget,
        "replan_count": 0,
    }