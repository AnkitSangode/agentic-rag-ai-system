from app.services.vectorstore.chorma_store import collection
from app.services.embedding.embedding_service import embed_text


def retrieve_documents(query: str, k: int = 5):
    """
    Retrieve top-k relevant documents for a query
    """

    # ✅ Step 1: Embed query
    query_embedding = embed_text(query)

    # ✅ Step 2: Query vector DB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    # ✅ Step 3: Extract documents + metadata
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    # ✅ Step 4: Format output
    formatted_docs = []

    for doc, meta in zip(documents, metadatas):
        formatted_docs.append({
            "content": doc,
            "metadata": meta
        })

    return formatted_docs