from typing import Optional
from langgraph.graph import MessagesState
 
 
class TravelState(MessagesState):
    # --- User inputs ---
    destination: Optional[str] = None
    days: Optional[int] = None
    preferences: Optional[list[str]] = None   
    budget: Optional[str] = None              
 
    # --- Enrichment data ---
    destination_info: Optional[str] = None    
    weather_forecast: Optional[str] = None   
 
    # --- Plan ---
    itinerary: Optional[str] = None          
    is_valid: Optional[bool] = None           
    validation_notes: Optional[str] = None    
 
    # --- Control ---
    replan_count: int = 0                    
    max_replans: int = 2                      