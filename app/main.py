from app.retrieval.chroma_store import ChromaStore
from app.embeddings.clip_embedder import FashionEmbedder

query = "formal office outfit"

embedder = FashionEmbedder()
query_embedding = embedder.embed_text(query)

query_embedding = query_embedding.squeeze().tolist()

store = ChromaStore()

results = store.retrieve(
    query_embedding=query_embedding,
    top_k=5
)

print("\nRetrieved Products:\n")

for item in results["metadatas"][0]:
    print(item)