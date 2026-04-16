import uuid
from app.services.embedding.embedding_service import embed_text
from app.db.chroma import collection

def store_chunks(chunks, metadata):
    documents = []
    embeddings = []
    ids = []
    metadatas = []
    for i, chunk in enumerate(chunks):
        documents.append(chunk)
        embeddings.append(embed_text(chunk))
        ids.append(str(uuid.uuid4()))
        metadatas.append({
                "doc_id": metadata["doc_id"],
                "filename": metadata["filename"],
                "chunk_index": i
            })
        
    collection.add(
    documents=documents,
    embeddings=embeddings,
    ids=ids,
    metadatas=metadatas
    )
        