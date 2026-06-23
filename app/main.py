from app.retrieval.chroma_store import ChromaStore
from app.embeddings.clip_embedder import FashionEmbedder

query = "formal office outfit"

embedder = FashionEmbedder()

# Generate embedding
query_embedding = embedder.embed_text(query)

# Convert (1,512) -> (512,) -> list
query_embedding = query_embedding.squeeze().tolist()

print("Type:", type(query_embedding))
print("Length:", len(query_embedding))
print("First 5 values:", query_embedding[:5])

store = ChromaStore()

results = store.retrieve(
    query_embedding=query_embedding,
    top_k=5
)

print("\nRetrieved Products:\n")

# for item in results["metadatas"][0]:
#     print(item)
print("Collection Count:", store.collection.count())
print(results)