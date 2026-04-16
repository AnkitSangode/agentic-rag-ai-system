from fastapi.responses import StreamingResponse
from app.graph.builder import get_graph
from fastapi import UploadFile, File, APIRouter
from app.services.ingestion.loader import load_pdf
from app.services.ingestion.pipeline import ingest_document
from app.memory.chat_memory import save_conversation
from pydantic import BaseModel
import json

router = APIRouter()

class ChatRequest(BaseModel):
    query: str


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        # ✅ Step 1: Validate file
        if not file.filename.endswith(".pdf"):
            return {"error": "Only PDF files are supported"}

        # ✅ Step 2: Extract text
        text = load_pdf(file)

        # ✅ Step 3: Run ingestion pipeline
        result = ingest_document(text, file.filename)

        # ✅ Step 4: Return response
        return {
            "message": "Document uploaded successfully",
            "details": result
        }

    except Exception as e:
        return {
            "error": str(e)
        }

@router.post("/chat")
def chat(request: ChatRequest):
    query = request.query
    graph = get_graph()
    user_id = "user_123"

    state = {
        "query": query,
        "user_id": user_id,
        "intermediate_steps": [],
        "iteration_count": 0,
        "max_iterations": 1,
        "history": []
    }

    result = graph.invoke(state)

    print("GRAPH RESULT:", result)

    stream = result.get("stream")

    if stream is None:
        raise ValueError("❌ Stream is None — generate_node not returning stream")

    def extract_sources(result):
        sources = []

        for step in result.get("intermediate_steps", []):
            res = step.get("result", [])

            if isinstance(res, list):
                for r in res:
                    if isinstance(r, dict):
                        meta = r.get("metadata", {})
                        if meta:
                            sources.append(meta)

        return sources

    sources = extract_sources(result)

    # 🔥 streaming response
    def wrapped_stream():
        full_answer = ""

        for chunk in stream:
            full_answer += chunk
            yield chunk

        # 🔥 save memory after completion
        save_conversation(user_id, query, full_answer)

        # 🔥 send sources at the end
        yield f"\n__SOURCES__:{json.dumps(sources)}"

    return StreamingResponse(wrapped_stream(), media_type="text/plain")