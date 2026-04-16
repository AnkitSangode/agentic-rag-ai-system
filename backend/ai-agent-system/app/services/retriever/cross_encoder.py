from sentence_transformers import CrossEncoder

# 🔥 Load model once (VERY IMPORTANT)
model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def rerank_with_cross_encoder(query, docs, top_k=5):
    """
    Rerank documents using cross-encoder
    """

    if not docs:
        return []

    # 🔹 Prepare pairs (query, doc)
    pairs = [(query, doc["content"]) for doc in docs]

    # 🔹 Get scores
    scores = model.predict(pairs)

    # 🔹 Attach scores to docs
    scored_docs = list(zip(scores, docs))

    # 🔹 Sort by score (descending)
    scored_docs.sort(key=lambda x: x[0], reverse=True)

    # 🔹 Take top_k
    reranked_docs = [doc for _, doc in scored_docs[:top_k]]

    return reranked_docs