from langgraph.graph import StateGraph, END
from state import AgentState
from agents.analyzer import analyzer_node
from agents.writer import writer_node
from agents.critic import critic_node, route_after_critic

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("analyzer", analyzer_node)
    graph.add_node("writer", writer_node)
    graph.add_node("critic", critic_node)

    graph.set_entry_point("analyzer")
    graph.add_edge("analyzer", "writer")
    graph.add_edge("writer", "critic")

    graph.add_conditional_edges(
        "critic",
        route_after_critic,
        {
            "revise": "writer",   # loop back!
            "end": END
        }
    )

    return graph.compile()