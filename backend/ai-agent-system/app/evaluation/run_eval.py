from app.evaluation.evaluator import run_evaluation
from app.evaluation.hallucination import detect_hallucination_llm
from app.services.context_builder import build_context


def evaluate_hallucination():
    results = run_evaluation()

    for r in results:
        query = r["question"]
        answer = r["actual"]

        # ⚠️ You must store context during evaluation
        context = r.get("context", "")

        hallucination_result = detect_hallucination_llm(
            query,
            context,
            answer
        )

        print("\n---")
        print("Q:", query)
        print("Answer:", answer)
        print("Hallucination:", hallucination_result["hallucination"])
        print("Score:", hallucination_result["score"])
        print("Reason:", hallucination_result["reason"])