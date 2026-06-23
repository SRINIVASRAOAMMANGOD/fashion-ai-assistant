import streamlit as st
import pandas as pd
import os

from app.llm.assistant import FashionAssistant
from app.embeddings.clip_embedder import FashionEmbedder
from app.retrieval.chroma_store import ChromaStore
from app.recommendation.compatibility_engine import CompatibilityEngine

st.set_page_config(
    page_title="Fashion Assistant",
    layout="wide"
)

products_df = pd.read_csv(
    "data/products.csv"
)


def get_image_path(product_id):

    if str(product_id) == "nan":
        return None

    row = products_df[
        products_df["id"] == product_id
    ]

    if row.empty:
        return None

    image_path = row.iloc[0]["image"]

    return os.path.join(
        "data",
        image_path
    )


st.title("AI Fashion Outfit Recommendation System")

query = st.text_input(
    "Enter your fashion query",
    placeholder="Suggest a smart casual outfit for a 22 year old male dinner date"
)

if st.button("Recommend"):

    try:

        assistant = FashionAssistant()

        intent = assistant.extract_intent(query)

        st.subheader("Detected Intent")

        st.json({
            "gender": intent.get("gender"),
            "age": intent.get("age"),
            "occasion": intent.get("occasion"),
            "style": intent.get("style")
        })

        embedder = FashionEmbedder()

        parts = []

        if intent.get("gender"):
            parts.append(intent["gender"])

        if intent.get("occasion"):
            parts.append(intent["occasion"])

        if intent.get("style"):
            parts.append(intent["style"])

        search_text = " ".join(parts)

        if not search_text:
            search_text = query

        st.write(
            f"Search Query: {search_text}"
        )

        query_embedding = (
            embedder
            .embed_text(search_text)
            .tolist()
        )

        store = ChromaStore()

        results = store.retrieve(
            query_embedding=query_embedding,
            top_k=10
        )

        st.write("Retrieved IDs")
        st.write(results["ids"][0])

        st.write("Retrieved Metadata")
        st.write(results["metadatas"][0])

        retrieved_ids = results["ids"][0]

        engine = CompatibilityEngine()

        outfit, candidates = engine.get_ranked_outfits(
            retrieved_ids=retrieved_ids,
            intent=intent,
            query=query
        )

        st.subheader("Outfit Selection Debugging")

        if candidates:
            debug_data = []
            for cand in candidates:
                debug_data.append({
                    "selected product_id": cand["product_id"],
                    "candidate outfit theme": cand["theme"],
                    "candidate outfit occasion": cand["occasion"],
                    "candidate outfit gender": cand["gender"],
                    "candidate outfit score": cand["score"]
                })
            st.dataframe(pd.DataFrame(debug_data), use_container_width=True)
        else:
            st.write("No candidate outfits evaluated.")

        st.subheader("Recommended Outfit")

        if outfit:

            st.write(
                f"**Theme:** {outfit.get('theme', 'N/A')}"
            )

            st.write(
                f"**Occasion:** {outfit.get('occasion', 'N/A')}"
            )

            st.markdown("---")

            st.subheader("Outfit Preview")

            cols = st.columns(4)

            image_items = [
                ("Topwear", outfit.get("hero_id")),
                ("Bottomwear", outfit.get("second_id")),
                ("Footwear", outfit.get("footwear_id")),
                ("Accessory", outfit.get("accessory_1_id"))
            ]

            for idx, (label, product_id) in enumerate(image_items):

                image_path = get_image_path(
                    product_id
                )

                if (
                    image_path
                    and os.path.exists(image_path)
                ):

                    with cols[idx]:
                        st.image(
                            image_path,
                            caption=label,
                            use_container_width=True
                        )

            st.markdown("---")

            st.write("### Topwear")
            st.write(outfit["hero"])

            if str(outfit["second"]) != "nan":
                st.write("### Bottomwear")
                st.write(outfit["second"])

            if str(outfit["footwear"]) != "nan":
                st.write("### Footwear")
                st.write(outfit["footwear"])

            if str(outfit["accessory_1"]) != "nan":
                st.write("### Accessory")
                st.write(outfit["accessory_1"])

            if str(outfit["accessory_2"]) != "nan":
                st.write("### Accessory")
                st.write(outfit["accessory_2"])

            st.markdown("---")

            explanation = assistant.generate_explanation(
                outfit=str(outfit),
                intent=intent
            )

            st.subheader("Explanation")
            st.write(explanation)

        else:

            st.warning(
                "No suitable outfit found."
            )

    except Exception as e:
        st.error(str(e))