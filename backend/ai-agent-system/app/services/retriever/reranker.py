import numpy as np
from services.embedding.embedding_service import embed_text


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def rerank_documents(query, docs, top_k=5):
    """
    Rerank documents based on similarity to query
    """

    query_embedding = embed_text(query)

    scored_docs = []

    for doc in docs:
        content = doc["content"]

        doc_embedding = embed_text(content)

        score = cosine_similarity(query_embedding, doc_embedding)

        scored_docs.append((score, doc))

    # ✅ sort by score (descending)
    scored_docs.sort(key=lambda x: x[0], reverse=True)

    # ✅ take top_k
    reranked = [doc for _, doc in scored_docs[:top_k]]

    return reranked