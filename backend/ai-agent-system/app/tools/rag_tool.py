from app.services.retriever.hybrid import hybrid_retrieve
from app.services.retriever.query_rewriter import rewrite_query


class RAGTool:
    name = "rag"
    description = "Use this when answering questions from internal documents or knowledge base"

    def run(self, input_data):
        query = input_data["query"]

        print("Original Query:", query)

        rewritten_query = rewrite_query(query)
        
        print("Rewritten Query:", rewritten_query)

        docs = hybrid_retrieve(rewritten_query)
        
        return docs