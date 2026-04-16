from app.db.chroma import memory_collection
import uuid
from app.services.embedding.embedding_service import embed_text



def store_memory(user_id: str, text: str):
    embedding = embed_text(text)

    print("\n🧠 Storing Memory:")
    print(text)

    memory_collection.add(
        documents=[text],
        embeddings=[embedding],
        ids=[str(uuid.uuid4())],
        metadatas=[{"user_id": user_id}]
    )


def retrieve_memory(user_id: str, query: str, k: int = 3):
    query_embedding = embed_text(query)

    results = memory_collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        where={"user_id": user_id}
    )

    docs = results.get("documents", [[]])[0]

    print("\n🧠 Retrieved Memory:")
    for d in docs:
        print("-", d)

    return docs