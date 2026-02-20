from langgraph.graph import StateGraph, START, END
from agents.state import AgentState
from agents.planner import planner_node
from agents.retriever import retriever_node
from agents.analyzer import analyzer_node
from agents.formatter import formatter_node

def create_workflow():
    """
    Creates and compiles the LangGraph workflow for the multi-agent system.
    """
    workflow = StateGraph(AgentState)
    
    # Add Nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("retriever", retriever_node)
    workflow.add_node("analyzer", analyzer_node)
    workflow.add_node("formatter", formatter_node)
    
    # Add Edges (Linear flow for simplicity, logic handled inside nodes)
    # Start -> Planner
    workflow.add_edge(START, "planner")
    
    # Planner decision point could separate flows, but for now we pass state through
    workflow.add_edge("planner", "retriever")
    workflow.add_edge("retriever", "analyzer")
    workflow.add_edge("analyzer", "formatter")
    
    # Formatter -> End
    workflow.add_edge("formatter", END)
    
    # Compile
    app = workflow.compile()
    return app
