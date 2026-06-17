from graph import build_graph
 
 
def run_travel_planner():
    app = build_graph()
 
    print("=== LangGraph Travel Planner (MVP) ===\n")
    destination = input("Destination: ").strip()
    days_raw = input("Number of days: ").strip()
    preferences_raw = input("Preferences (comma-separated, optional): ").strip()
    budget_raw = input("Budget — low / medium / high (optional): ").strip()
 
    try:
        days = int(days_raw)
    except ValueError:
        print(f"\n'{days_raw}' is not a valid number of days. Exiting.")
        return
 
    initial_state = {
        "destination": destination,
        "days": days,
        "preferences": (
            [p.strip() for p in preferences_raw.split(",") if p.strip()]
            or None
        ),
        "budget": budget_raw or None,
    }
 
    print("\nPlanning your trip — this may take a minute on a local model...\n")
 
    final_state = app.invoke(initial_state)
 
    print("=== Final Itinerary ===\n")
    print(final_state.get("itinerary", "No itinerary was generated."))
 
    if not final_state.get("is_valid"):
        print(
            "\n[Note] The plan did not fully pass validation after "
            f"{final_state.get('replan_count', 0)} replan attempt(s)."
        )
        print(f"Reason: {final_state.get('validation_notes')}")
 
 
if __name__ == "__main__":
    run_travel_planner()