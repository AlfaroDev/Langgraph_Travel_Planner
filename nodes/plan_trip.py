from pathlib import Path
 
from langchain_ollama import ChatOllama
 
from state import TravelState
 
OLLAMA_MODEL = "llama3"
PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "plan_prompt.txt"
 
 
def plan_trip(state: TravelState) -> dict:
    """
    This node generates the initial day-by-day itinerary using a local Ollama model. It assumes the plan has already been enriched, 
    since destination and weather information are required as inputs to the planning prompt.
    """
    template = PROMPT_PATH.read_text()
 
    prompt = template.format(
        destination=state["destination"],
        days=state["days"],
        preferences=", ".join(state.get("preferences", [])),
        budget=state.get("budget", "medium"),
        destination_info=state.get("destination_info", "No background available."),
        weather_forecast=state.get("weather_forecast", "No forecast available."),
    )
 
    llm = ChatOllama(model=OLLAMA_MODEL, temperature=0.7)
    response = llm.invoke(prompt)
 
    return {"itinerary": response.content}