from langgraph.graph import StateGraph, START, END
 
from state import TravelState
from nodes.collect_input import collect_input
from nodes.enrich_plan import enrich_plan
from nodes.plan_trip import plan_trip
from nodes.validate_plan import validate_plan
from nodes.replan import replan
 
 
def should_replan(state: TravelState) -> str:
    """
    After validate_plan, the graph only routes to replan if validation fails and retries are still available. 
    Otherwise, it terminates, ensuring the workflow always finishes and never enters an infinite loop.
    """
    if state.get("is_valid"):
        return "end"
 
    if state.get("replan_count", 0) >= state.get("max_replans", 2):
        return "end"
 
    return "replan"
 
 
def build_graph():
    """
    The workflow collects input, enriches the data, generates a trip plan, and then validates it. If validation fails and retries are available, 
    it replans and revalidates; otherwise, it ends, with enrichment occurring before planning because the planner requires destination and weather information.
    """
    graph = StateGraph(TravelState)
 
    graph.add_node("collect_input", collect_input)
    graph.add_node("enrich_plan", enrich_plan)
    graph.add_node("plan_trip", plan_trip)
    graph.add_node("validate_plan", validate_plan)
    graph.add_node("replan", replan)
 
    graph.add_edge(START, "collect_input")
    graph.add_edge("collect_input", "enrich_plan")
    graph.add_edge("enrich_plan", "plan_trip")
    graph.add_edge("plan_trip", "validate_plan")
 
    graph.add_conditional_edges(
        "validate_plan",
        should_replan,
        {"replan": "replan", "end": END},
    )
 
    graph.add_edge("replan", "validate_plan")
 
    return graph.compile()