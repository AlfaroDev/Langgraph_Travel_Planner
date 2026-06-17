from state import TravelState
 
DAY_LABEL = "Day"
 
 
def validate_plan(state: TravelState) -> dict:
    """
    This node performs a basic validation by checking whether the itinerary contains the expected number of days. 
    The validation result determines whether the workflow ends with a valid plan or routes to replanning, up to the maximum retry limit.
    """
    itinerary = state.get("itinerary", "")
    expected_days = state["days"]
 
    day_count = itinerary.count(DAY_LABEL)
 
    if day_count < expected_days:
        return {
            "is_valid": False,
            "validation_notes": (
                f"Itinerary only contains {day_count} day entries, "
                f"but {expected_days} were requested."
            ),
        }
 
    return {"is_valid": True, "validation_notes": None}