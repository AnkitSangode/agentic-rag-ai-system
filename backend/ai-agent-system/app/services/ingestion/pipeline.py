from app.services.ingestion.chunking import create_chunks
from app.services.vectorstore.chorma_store import store_chunks
from app.services.retriever.keyword_retriever import initialize_bm25


def ingest_document(text: str, filename: str):
    """
    Full ingestion pipeline:
    text → chunk → embed+store (handled inside store_chunks)
    """

    # ✅ Step 1: Chunking
    chunks = create_chunks(text)

    initialize_bm25(chunks)

    if not chunks:
        raise ValueError("No chunks generated from document")

    # ✅ Step 2: Prepare metadata
    metadata = {
        "doc_id": filename,   # you can replace with UUID later
        "filename": filename
    }

    # ✅ Step 3: Store (embedding + DB handled inside)
    store_chunks(chunks, metadata)

    return {
        "status": "success",
        "chunks_stored": len(chunks),
        "filename": filename
    }