import json 
from openai import OpenAI
import os
from dotenv import load_dotenv
from app.services.schemas import AgentAction
from app.tools.tool_registry import get_tool_descriptions

load_dotenv()

client = OpenAI(api_key= os.getenv("OPENAI_API_KEY"))




VALID_TOOLS = {"rag", "search", "generate"}

def safe_parse_and_validate(text):
    try:
        data = json.loads(text)

        tool = data.get("tool")

        if tool not in VALID_TOOLS:
            print(f"⚠️ Invalid tool from LLM: {tool}")
            return None  # force retry

        return data

    except Exception:
        return None

def agent_reasoning(query: str, steps: list):
    tool_descriptions = get_tool_descriptions()

    prompt = f"""
You are an AI agent.

Available tools:
{tool_descriptions}

Instructions:
- Choose the best tool based on the query
- Use rag for internal knowledge
- Use search for latest info
- Use generate when you can answer directly

IMPORTANT RULES:
- You MUST choose ONLY one of: rag, search, generate
- DO NOT use any other tool name
- Use rag ONLY once if needed
- Do NOT call tools repeatedly
- If information is sufficient → choose "generate"

Return ONLY valid JSON:

{{
  "tool": "rag" | "search" | "generate",
  "input": {{
    "query": "string"
  }}
}}

Query: {query}
Steps: {steps}
"""


    for _ in range(3):
        response = client.chat.completions.create(
            model= "gpt-4o-mini",
            messages= [
                {"role": "system", "content": "You are a strict JSON generator."},
                {"role": "user", "content": prompt}
            ]
        )

        text = response.choices[0].message.content

        parsed = safe_parse_and_validate(text)

        if parsed:
            return parsed
        
    return {
        "tool": "generate",
        "input": {"query": query}
    }



def stream_generate_answer(query, context, history):

    prompt = f"""
Context:
{context}

Question:
{query}

History:
{history}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        stream=True
    )

    for chunk in response:
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content



def generate_answer(query, context, history):
    messages = []

    # 🔥 Add history
    for msg in history:
        messages.append(msg)

    # 🔥 Add system instruction
    messages.append({
        "role": "system",
        "content": "Answer using provided context only."
    })

    # 🔥 Add current query
    messages.append({
        "role": "user",
        "content": f"""
Context:
{context}

Question:
{query}
"""
    })

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.2,
    )

    return response.choices[0].message.content