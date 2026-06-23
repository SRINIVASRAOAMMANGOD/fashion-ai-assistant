from app.retrieval.chroma_store import ChromaStore
from app.embeddings.clip_embedder import FashionEmbedder
from app.recommendation.compatibility_engine import CompatibilityEngine
from app.recommendation.user_filter import UserFilter
from app.recommendation.ranker import OutfitRanker
from app.llm.assistant import FashionAssistant
from app.embeddings.clip_embedder import FashionEmbedder

embedder = FashionEmbedder()

embedding = embedder.embed_text(
    "beach casual outfit"
)

print(embedding.shape)
query = "I need a casual outfit for women"

# Step 1 - Intent Extraction
assistant = FashionAssistant()

intent = assistant.extract_intent(query)

print("\nIntent:\n")
print(intent)

# Step 2 - Retrieval
embedder = FashionEmbedder()

query_embedding = (
    embedder
    .embed_text(query)
    .squeeze()
    .tolist()
)

store = ChromaStore()

results = store.retrieve(
    query_embedding=query_embedding,
    top_k=5
)

print("\nRetrieved:\n")
print(results["metadatas"][0])

# Step 3 - Compatibility
engine = CompatibilityEngine()

first_product_id = results["ids"][0][0]

items = engine.get_compatible_items(
    first_product_id
)

print("\nCompatible Items:\n")
print(items)

# Step 4 - User Filter
user_filter = UserFilter()

filtered_products = user_filter.filter_products(
    product_ids=items,
    gender="women",
    occasion="casual"
)

# Step 5 - Ranking
ranker = OutfitRanker()

ranked = ranker.rank(
    filtered_products,
    retrieval_score=10
)

print("\nRanked Products:\n")

for item in ranked:
    print(item)

# Step 6 - Explanation
explanation = assistant.generate_explanation(
    str(ranked)
)

print("\nExplanation:\n")
print(explanation)