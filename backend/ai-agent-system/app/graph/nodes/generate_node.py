from app.services.llm_service import stream_generate_answer

def generate_node(state):
    query = state["query"]
    history = state.get("history", [])

    docs = []
    for step in state.get("intermediate_steps", []):
        result = step.get("result")
        if isinstance(result, list):
            docs.extend(result)

    context = "\n".join([
        d["content"] if isinstance(d, dict) else str(d)
        for d in docs
    ])

    print("\n🚀 GENERATE NODE EXECUTED")
    print("Returning STREAM")

    return {
        "stream": stream_generate_answer(query, context, history)
    }