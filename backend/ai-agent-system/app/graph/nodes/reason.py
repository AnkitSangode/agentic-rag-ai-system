from app.services.llm_service import agent_reasoning


def reason_node(state):
    query = state["query"]
    steps = state.get("intermediate_steps", [])

    action = agent_reasoning(query, steps)

    return {"agent_action": action}