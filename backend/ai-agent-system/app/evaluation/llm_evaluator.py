from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def evaluate_with_llm(question, expected, actual):
    prompt = f"""
Evaluate the answer.

Question: {question}

Expected Answer: {expected}

Actual Answer: {actual}

Score from 0 to 1 based on correctness.
Return only number.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    return float(response.choices[0].message.content.strip())