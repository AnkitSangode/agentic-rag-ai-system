from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key= os.getenv("OPENAI_API_KEY"))


def rewrite_query(query: str, history=None):
    """
    Rewrite user query into a clear, retrieval-friendly query
    """

    history_text = ""

    if history:
        history_text = "\n".join(
            [f"{msg['role']}: {msg['content']}" for msg in history[-4:]]
        )

    prompt = f"""
You are a query rewriting assistant.

Your job is to rewrite the user query into a clear, complete, and retrieval-friendly query.

Guidelines:
- Make the query specific and complete
- Expand abbreviations
- Resolve pronouns using context if available
- Keep meaning same (do NOT change intent)

---

Conversation:
{history_text}

---

User Query:
{query}

---

Return ONLY the rewritten query.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    return response.choices[0].message.content.strip()