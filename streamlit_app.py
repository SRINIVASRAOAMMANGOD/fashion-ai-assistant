import streamlit as st
import pandas as pd
import os

from app.llm.assistant import FashionAssistant
from app.embeddings.clip_embedder import FashionEmbedder
from app.retrieval.chroma_store import ChromaStore
from app.recommendation.compatibility_engine import CompatibilityEngine
from app.recommendation.multimodal_retriever import MultiModalRetriever

retriever = MultiModalRetriever()

st.set_page_config(
    page_title="Fashion Assistant",
    layout="wide"
)

with st.sidebar:
    st.title("Developer Tools")
    debug_mode = st.toggle(
        "Developer Mode",
        value=False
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


st.title("StyleSense Fashion Outfit Recommendation System")

query = st.text_input(
    "Enter your fashion query",
    placeholder="Suggest a smart casual outfit for a 22 year old male dinner date"
)

if st.button("Recommend"):

    try:

        assistant = FashionAssistant()

        intent = assistant.extract_intent(query)

        embedder = FashionEmbedder()

        parts = []

        for field in ("gender", "occasion", "style", "region_style"):
            if intent.get(field):
                parts.append(str(intent[field]))

        for field in ("colors", "style_preferences"):
            values = intent.get(field) or []
            if isinstance(values, str):
                values = [values]
            parts.extend(str(value) for value in values if value)

        if intent.get("max_budget_inr") is not None:
            parts.append(f"under INR {intent['max_budget_inr']}")

        search_text = " ".join(parts)

        if not search_text:
            search_text = query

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

        scored_products = []

        for idx, metadata in enumerate(
            results["metadatas"][0]
        ):

            score = 0

            if intent.get("gender"):

                gender = metadata.get(
                    "gender",
                    ""
                ).lower()

                if (
                    intent["gender"] == "male"
                    and gender == "men"
                ):
                    score += 30

                elif (
                    intent["gender"] == "female"
                    and gender == "women"
                ):
                    score += 30

            # Occasion Match
            if (
                intent.get("occasion")
                and metadata.get("occasion")
            ):

                if (
                    metadata["occasion"].lower()
                    ==
                    intent["occasion"].lower()
                ):
                    score += 50

            # Category Bonus
            category = str(
                metadata.get("category", "")
            ).lower()

            if (
                intent.get("occasion")
                == "office"
                and "formal" in category
            ):
                score += 20

            scored_products.append(
                (
                    score,
                    results["ids"][0][idx]
                )
            )

            scored_products.sort(
                reverse=True
            )

            retrieved_ids = [
                product_id
                for score, product_id
                in scored_products
            ]

        engine = CompatibilityEngine()

        outfit, candidates = engine.get_ranked_outfits(
            retrieved_ids=retrieved_ids,
            intent=intent,
            query=query
        )

        if debug_mode:
            tab1, tab2, tab3, tab4 = st.tabs([
                "Intent",
                "Retrieval",
                "Ranking",
                "Raw Output"
            ])

            with tab1:
                st.json({
                    "gender": intent.get("gender"),
                    "age": intent.get("age"),
                    "occasion": intent.get("occasion"),
                    "style": intent.get("style"),
                    "region_style": intent.get("region_style"),
                    "colors": intent.get("colors"),
                    "max_budget_inr": intent.get("max_budget_inr"),
                    "style_preferences": intent.get("style_preferences")
                })

            with tab2:
                st.subheader("Retrieved IDs")
                st.write(results["ids"][0])
                st.subheader("Retrieved Metadata")
                st.write(results["metadatas"][0])

            with tab3:
                st.subheader("Multi-modal Ranked IDs")
                st.write(retrieved_ids)
                st.subheader("Ranking Dataframe")
                if candidates:
                    debug_data = []
                    for cand in candidates:
                        debug_data.append({
                            "selected product_id": cand["product_id"],
                            "candidate outfit theme": cand["theme"],
                            "candidate outfit occasion": cand["occasion"],
                            "candidate outfit gender": cand["gender"],
                            "candidate outfit score": cand["score"],
                            "unmet preferences": ", ".join(
                                cand["unmet_preferences"]
                            )
                        })
                    st.dataframe(pd.DataFrame(debug_data), use_container_width=True)
                else:
                    st.write("No candidate outfits evaluated.")

            with tab4:
                st.json(outfit)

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
                "No catalogue outfit meets all the explicit requirements."
            )
            st.caption(
                "The suggestion below is AI-generated inspiration only, "
                "not a catalogue product or availability claim."
            )
            st.write(
                assistant.generate_inspiration(
                    query=query,
                    intent=intent
                )
            )

    except Exception as e:
        st.error(str(e))