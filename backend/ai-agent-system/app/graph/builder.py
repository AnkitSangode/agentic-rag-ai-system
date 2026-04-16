from langgraph.graph import StateGraph, END
from app.graph.state import AgentState

from app.graph.nodes.reason import reason_node
from app.graph.nodes.act_node import act_node
from app.graph.nodes.observe_node import observe_node
from app.graph.nodes.generate_node import generate_node

from app.graph.edges.router import should_continue


def get_graph():
    graph = StateGraph(AgentState)

    # nodes
    graph.add_node("reason", reason_node)
    graph.add_node("act", act_node)
    graph.add_node("observe", observe_node)
    graph.add_node("generate", generate_node)

    # entry
    graph.set_entry_point("reason")

    # conditional routing
    graph.add_conditional_edges(
        "reason",
        should_continue,
        {
            "act": "act",
            "generate": "generate",
        },
    )

    # loop
    graph.add_edge("act", "observe")
    graph.add_edge("observe", "reason")

    # 🔥 THIS IS THE FIX
    graph.add_edge("generate", END)

    return graph.compile()