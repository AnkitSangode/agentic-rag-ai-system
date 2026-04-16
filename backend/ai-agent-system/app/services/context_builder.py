def build_context(docs, max_docs=5):
    """
    Clean and format retrieved documents for LLM
    """

    # ✅ Step 1: remove empty docs
    docs = [d for d in docs if d.get("content")]

    # ✅ Step 2: limit number of docs
    docs = docs[:max_docs]

    # ✅ Step 3: format nicely
    context_parts = []

    for i, doc in enumerate(docs):
        content = doc["content"]
        source = doc.get("metadata", {}).get("filename", "unknown")

        context_parts.append(
            f"[Source {i+1} | {source}]\n{content}"
        )

    # ✅ Step 4: join
    context = "\n\n".join(context_parts)

    return context