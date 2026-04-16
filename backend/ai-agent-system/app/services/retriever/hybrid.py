from app.services.retriever.retriever import retrieve_documents
from app.services.retriever.keyword_retriever import keyword_search


def hybrid_retrieve(query: str, k: int = 5):
    # 🔹 semantic search (already dict format)
    semantic_docs = retrieve_documents(query, k)

    # 🔹 keyword search (ensure dict format)
    keyword_docs = keyword_search(query, k)

    # 🔥 Step 1: Normalize (defensive)
    def normalize(docs):
        normalized = []
        for doc in docs:
            if isinstance(doc, dict):
                normalized.append(doc)
            else:
                normalized.append({"content": doc})
        return normalized

    semantic_docs = normalize(semantic_docs)
    keyword_docs = normalize(keyword_docs)

    # 🔥 Step 2: Combine (NO structure breaking)
    combined = semantic_docs + keyword_docs

    # 🔥 Step 3: Deduplicate (by content)
    seen = set()
    unique_docs = []

    for doc in combined:
        content = doc["content"]

        if content not in seen:
            seen.add(content)
            unique_docs.append(doc)

    # 🔹 Step 4: Return top-k
    return unique_docs[:k]