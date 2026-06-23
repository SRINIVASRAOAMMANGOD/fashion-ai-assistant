import streamlit as st

from app.llm.assistant import FashionAssistant
from app.embeddings.clip_embedder import FashionEmbedder
from app.retrieval.chroma_store import ChromaStore
from app.recommendation.compatibility_engine import CompatibilityEngine

st.set_page_config(page_title="Fashion Assistant")

st.title("AI Fashion Outfit Recommendation System")

query = st.text_input(
    "Enter your fashion query",
    placeholder="I need a casual outfit for vacation"
)

if st.button("Recommend"):

    try:

        assistant = FashionAssistant()

        intent = assistant.extract_intent(query)

        st.write("### Intent")
        st.write(intent)

        embedder = FashionEmbedder()

        query_embedding = (
            embedder
            .embed_text(query)
            .tolist()
        )

        store = ChromaStore()

        results = store.retrieve(
            query_embedding=query_embedding,
            top_k=10
        )

        retrieved_ids = []

        user_occasion = intent.get("occasion")

        for idx, item in enumerate(results["metadatas"][0]):

            if (
                user_occasion
                and item.get("occasion")
                and item["occasion"].lower()
                == user_occasion.lower()
            ):
                retrieved_ids.append(
                    results["ids"][0][idx]
                )

        if not retrieved_ids:
            retrieved_ids = results["ids"][0]

        engine = CompatibilityEngine()

        outfit = None

        for product_id in retrieved_ids:

            outfit = engine.get_outfit(
                product_id
            )

            if outfit:
                break

        st.write("### Recommended Outfit")

        if outfit:

            st.write("**Topwear**")
            st.write(outfit["hero"])

            if str(outfit["second"]) != "nan":
                st.write("**Bottomwear**")
                st.write(outfit["second"])

            if str(outfit["footwear"]) != "nan":
                st.write("**Footwear**")
                st.write(outfit["footwear"])

            if str(outfit["accessory_1"]) != "nan":
                st.write("**Accessory**")
                st.write(outfit["accessory_1"])

            if str(outfit["accessory_2"]) != "nan":
                st.write("**Accessory**")
                st.write(outfit["accessory_2"])

            explanation = assistant.generate_explanation(
                str(outfit)
            )

            st.write("### Explanation")
            st.write(explanation)

        else:

            st.warning(
                "No suitable outfit found."
            )

    except Exception as e:
        st.error(str(e))