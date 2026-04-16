from app.services.llm_service import decide_mode


def decision_node(state):
    query = state["query"]

    decision = decide_mode(query)

    return {"decision": decision}