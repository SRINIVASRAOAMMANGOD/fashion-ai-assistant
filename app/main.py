from app.retrieval.chroma_store import ChromaStore
from app.embeddings.clip_embedder import FashionEmbedder
from app.recommendation.user_filter import UserFilter
from app.llm.assistant import FashionAssistant
from app.recommendation.ranker import OutfitRanker
from app.recommendation.compatibility_engine import CompatibilityEngine
query = "formal office outfit"

embedder = FashionEmbedder()
query_embedding = embedder.embed_text(query)

query_embedding = query_embedding.squeeze().tolist()

store = ChromaStore()

results = store.retrieve(
    query_embedding=query_embedding,
    top_k=5
)

# print("\nRetrieved Products:\n")

# for item in results["metadatas"][0]:
#     print(item)

engine = CompatibilityEngine()

items = engine.get_compatible_items(
    "myntra_30308778"
)

# print(items)


user_filter = UserFilter()

filtered_products = user_filter.filter_products(
    product_ids=items,
    gender="women",
occasion="casual"
)

# print("\nFiltered Products:\n")

# for product in filtered_products:
#     print(product)


# assistant = FashionAssistant()

# intent = assistant.extract_intent(
#     "I need a casual outfit for a beach vacation"
# )

# print(intent)
# explanation = assistant.generate_explanation(
#     """
#     Women Lace-Up Fastening Sneakers
#     Women Solid Bright Blue Bonnet Midi Skirt
#     """
# )

# print(explanation)

ranker = OutfitRanker()

ranked = ranker.rank(
    filtered_products,
    retrieval_score=10
)

print("\nRanked Products:\n")

for item in ranked:
    print(item)