from app.graph.builder import get_graph
from app.evaluation.dataset import EVAL_DATASET
from app.services.context_builder import build_context
from app.services.retriever.cross_encoder import rerank_with_cross_encoder


def run_evaluation():
    """
    Runs evaluation on dataset and returns detailed results
    """

    graph = get_graph()

    results = []

    for item in EVAL_DATASET:
        query = item["question"]
        expected = item["expected"]

        # 🔹 Initial state
        state = {
            "query": query,
            "intermediate_steps": [],
            "iteration_count": 0,
            "max_iterations": 3,
            "history": []
        }

        # 🔹 Run agent
        output = graph.invoke(state)

        # 🔹 Extract intermediate docs (same as generate_node)
        docs = []
        for step in output.get("intermediate_steps", []):
            result = step.get("result")

            if isinstance(result, list):
                docs.extend(result)

        # 🔥 Rerank docs (important for correct context)
        docs = rerank_with_cross_encoder(query, docs, top_k=5)

        # 🔥 Build context (VERY IMPORTANT for evaluation)
        context = build_context(docs)

        # 🔹 Store result
        results.append({
            "question": query,
            "expected": expected,
            "actual": output.get("final_answer", ""),
            "context": context,
            "steps": output.get("intermediate_steps", []),
            "iterations": output.get("iteration_count", 0)
        })

    return results