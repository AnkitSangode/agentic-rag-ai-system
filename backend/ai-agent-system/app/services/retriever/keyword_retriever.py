from rank_bm25 import BM25Okapi

bm25 = None
corpus = []


def initialize_bm25(chunks):
    global bm25, corpus

    corpus = [chunk for chunk in chunks]

    tokenized_docs = [doc.split() for doc in corpus]

    bm25 = BM25Okapi(tokenized_docs)


def keyword_search(query, k=5):
    global bm25, corpus

    if bm25 is None:
        print("⚠️ BM25 not initialized")
        return []

    if not corpus:
        print("⚠️ Empty corpus")
        return []

    tokenized_query = query.split()

    scores = bm25.get_scores(tokenized_query)

    ranked = sorted(
        list(zip(corpus, scores)),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        {
            "content": doc,
            "score": float(score),
            "source": "bm25"
        }
        for doc, score in ranked[:k]
    ]