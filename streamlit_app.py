import streamlit as st
import json
from app.llm.assistant import FashionAssistant
from app.embeddings.clip_embedder import FashionEmbedder
from app.retrieval.chroma_store import ChromaStore
from app.recommendation.compatibility_engine import CompatibilityEngine
from app.recommendation.user_filter import UserFilter
from app.recommendation.ranker import OutfitRanker

st.set_page_config(page_title="Fashion Assistant")

st.title("AI Fashion Outfit Recommendation System")

query = st.text_input(
    "Enter your fashion query",
    placeholder="I need a casual outfit for vacation"
)

if st.button("Recommend"):

    try:
        assistant = FashionAssistant()

        st.write("### Intent")

        intent = assistant.extract_intent(query)

        

        st.write(intent)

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

        st.write("### Retrieved Products")

        for item in results["metadatas"][0]:
            st.write(item)

        engine = CompatibilityEngine()

        # NEW

        compatible_ids = []

        for product_id in results["ids"][0]:

            compatible_ids.extend(
                engine.get_compatible_items(
                    product_id
                )
            )

        compatible_ids = list(set(compatible_ids))

        st.write("### Compatible Items")

        st.write(compatible_ids)

        user_filter = UserFilter()

        filtered_products = user_filter.filter_products(
            product_ids=compatible_ids,
            gender=intent.get("gender", ""),
            occasion=intent.get("occasion", "")
        )

        st.write("### Filtered Products")

        st.write(filtered_products)

        ranker = OutfitRanker()

        ranked_products = ranker.rank(
            filtered_products,
            retrieval_score=10
        )

        st.write("### Recommended Outfit")

        for product in ranked_products:
            st.write(product)

        explanation = assistant.generate_explanation(
    f"""
    User Query: {query}

    Intent: {intent}

    Recommended Products:
    {ranked_products}
    """
)

        st.write("### Explanation")

        st.write(explanation)

    except Exception as e:
        st.error(str(e))