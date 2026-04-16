from openai import OpenAI

client = OpenAI()


def detect_hallucination_llm(query, context, answer):
    """
    Uses LLM to check if answer is grounded in context
    Returns:
        {
            "hallucination": bool,
            "score": float,
            "reason": str
        }
    """

    prompt = f"""
You are an evaluator.

Determine if the answer is fully supported by the given context.

---

Query:
{query}

---

Context:
{context}

---

Answer:
{answer}

---

Instructions:
- If the answer includes information NOT present in context → hallucination
- If fully grounded → NOT hallucination

Return JSON:
{{
  "hallucination": true/false,
  "score": 0 to 1 (1 = fully grounded),
  "reason": "short explanation"
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    text = response.choices[0].message.content

    try:
        import json
        return json.loads(text)
    except:
        return {
            "hallucination": True,
            "score": 0.0,
            "reason": "Parsing failed"
        }