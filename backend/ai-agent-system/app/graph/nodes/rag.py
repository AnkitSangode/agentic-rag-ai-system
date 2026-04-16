from app.tools.rag_tool import run_rag

def rag_node(state):
    query = state["query"]

    docs = run_rag(query)

    return {"documents": docs}
