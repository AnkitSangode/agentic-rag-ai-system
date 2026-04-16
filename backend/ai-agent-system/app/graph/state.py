from typing import TypedDict, List, Dict, Any, Optional


class AgentState(TypedDict, total=False):
    # input
    query: str

    # agent decision
    agent_action: Dict[str, Any]

    # tool outputs
    documents: List[Dict[str, Any]]
    search_results: List[str]
    combined_context: List[str]
    last_result: Any

    # reasoning loop
    intermediate_steps: List[Dict[str, Any]]
    iteration_count: int
    max_iterations: int

    # output
    final_answer: str

    # chat history
    history: list

    # logs
    logs: List[str]

    stream: Optional[Any]