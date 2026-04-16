from app.tools.rag_tool import run_rag
from app.tools.search_tool import run_search


def hybrid_node(state):
    query = state["query"]

    rag_docs = run_rag(query)
    search_results = run_search(query)

    combined = []

    # extract content safely
    if rag_docs:
        combined.extend([d["content"] for d in rag_docs])

    if search_results:
        combined.extend(search_results)

    return {
        "documents": rag_docs,
        "search_results": search_results,
        "combined_context": combined,
    }