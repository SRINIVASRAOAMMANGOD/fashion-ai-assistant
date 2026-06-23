import chromadb

class ChromaStore:

    def __init__(self, db_path="data/chroma_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_collection("fashion_products")
        print(self.client.list_collections())
    def retrieve(self, query_embedding, top_k=10):
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )