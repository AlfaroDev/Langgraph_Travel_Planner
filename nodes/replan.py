from pathlib import Path
 
from langchain_ollama import ChatOllama
 
from state import TravelState
 
OLLAMA_MODEL = "llama3"
PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "replan_prompt.txt"
 
 
def replan(state: TravelState) -> dict:
    """
    This node updates the itinerary by using the previous plan and its validation failure reason to fix specific issues rather than creating 
    a completely new itinerary. It also increments the retry counter, allowing the workflow to enforce a maximum number of replanning attempts and prevent infinite loops.
    """
    template = PROMPT_PATH.read_text()
 
    prompt = template.format(
        destination=state["destination"],
        days=state["days"],
        preferences=", ".join(state.get("preferences", [])),
        budget=state.get("budget", "medium"),
        itinerary=state.get("itinerary", ""),
        validation_notes=state.get("validation_notes", "Unknown issue."),
        destination_info=state.get("destination_info", "No background available."),
        weather_forecast=state.get("weather_forecast", "No forecast available."),
    )
 
    llm = ChatOllama(model=OLLAMA_MODEL, temperature=0.7)
    response = llm.invoke(prompt)
 
    return {
        "itinerary": response.content,
        "replan_count": state.get("replan_count", 0) + 1,
    }