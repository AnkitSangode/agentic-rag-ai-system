from app.tools.search_tool import run_search


def search_node(state):
    query = state["query"]

    results = run_search(query)

    return {"search_results": results}