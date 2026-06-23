"""
AI Fashion Outfit Recommendation System - Streamlit Web Application.

A high-fidelity interface displaying personalized, multimodal outfit recommendations
with explanation generation.
"""

import streamlit as st
from PIL import Image
import os

# Set page configuration with custom title and layout
st.set_page_config(
    page_title="AI Fashion Outfit Recommendation System",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject modern, premium CSS stylesheet (Glassmorphism & Neon accents)
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;800&display=swap');

    /* Global fonts and background defaults */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        font-family: 'Outfit', sans-serif;
        background-color: #090a0f !important;
        color: #f1f2f6 !important;
    }

    /* Custom sidebar style */
    [data-testid="stSidebar"] {
        background-color: #0f111a !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }

    /* Glassmorphism Header */
    .fashion-header {
        background: linear-gradient(135deg, #6c5ce7 0%, #fd79a8 100%);
        padding: 40px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(108, 92, 231, 0.2);
    }
    
    .fashion-header h1 {
        color: #ffffff !important;
        font-size: 3.2rem !important;
        font-weight: 800;
        margin: 0;
        letter-spacing: -1px;
    }

    .fashion-header p {
        color: #fce4ec !important;
        font-size: 1.25rem !important;
        margin-top: 10px;
        font-weight: 300;
    }

    /* Modern interactive card */
    .fashion-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }

    .fashion-card:hover {
        transform: translateY(-5px);
        border-color: rgba(253, 121, 168, 0.5);
        background: rgba(255, 255, 255, 0.04);
        box-shadow: 0 10px 25px rgba(108, 92, 231, 0.15);
    }

    .product-title {
        font-weight: 600;
        font-size: 1.15rem;
        color: #ffffff;
        margin: 12px 0 6px 0;
    }

    .product-category {
        color: #a29bfe;
        font-size: 0.85rem;
        text-transform: uppercase;
        font-weight: 500;
        letter-spacing: 1px;
    }

    .product-price {
        font-size: 1.05rem;
        color: #fd79a8;
        font-weight: 600;
    }

    /* Custom badge */
    .compat-badge {
        background: rgba(108, 92, 231, 0.2);
        color: #a29bfe;
        padding: 4px 12px;
        border-radius: 30px;
        font-size: 0.85rem;
        display: inline-block;
        margin-top: 10px;
        font-weight: 600;
        border: 1px solid rgba(108, 92, 231, 0.4);
    }

    /* Explanation quote */
    .explanation-container {
        background: rgba(108, 92, 231, 0.04);
        border-left: 4px solid #6c5ce7;
        padding: 25px;
        border-radius: 0 16px 16px 0;
        margin-top: 25px;
        font-size: 1.05rem;
        line-height: 1.6;
    }
    
    .explanation-heading {
        color: #a29bfe;
        font-weight: 600;
        margin-bottom: 8px;
        text-transform: uppercase;
        font-size: 0.9rem;
        letter-spacing: 1px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# App Hero Banner
st.markdown(
    """
    <div class="fashion-header">
        <h1>AI Fashion Outfit Recommendation System</h1>
        <p>Curating perfect aesthetics using Multimodal Retrieval, Graph Analysis, and LLM Stylists</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Sidebar settings and configurations
st.sidebar.markdown("### 🛠️ Configuration & Preferences")
api_key = st.sidebar.text_input("Gemini API Key", type="password", placeholder="Enter Google AI API Key")
model_selection = st.sidebar.selectbox(
    "Visual Embedder", ["CLIP (ViT-B/32)", "CLIP (ViT-L/14)", "ResNet-50 + ViT"]
)
st.sidebar.markdown("---")

st.sidebar.markdown("### 🎨 Outfit Customization")
style_category = st.sidebar.selectbox(
    "Preferred Occasion/Style",
    ["Chic & Elegant", "Streetwear & Casual", "Business Formal", "Bohemian & Festival", "Athleisure"],
)
budget = st.sidebar.slider("Maximum Outfit Budget ($)", 50, 1000, 300)
ref_image = st.sidebar.file_uploader("Upload Reference Style Image", type=["jpg", "png", "jpeg"])

# Main Application Layout
col_query, col_details = st.columns([2, 1])

with col_query:
    st.markdown("### ✍️ Describe Your Style Desires")
    user_query = st.text_area(
        "Describe what you're looking for, who you are styling for, or the specific aesthetic you want:",
        placeholder="e.g., I want an elegant, semi-formal summer wedding outfit in pastel colors that feels light and fits a warm evening outdoor ceremony.",
        height=120,
    )

with col_details:
    st.markdown("### 🏷️ Filter Categories")
    selected_season = st.selectbox("Season Context", ["Summer", "Autumn", "Winter", "Spring"])
    selected_gender = st.selectbox("Fit Preference", ["Unisex", "Women", "Men"])

# Recommendation Trigger Action
if st.button("✨ Curate Outfit Recommendation", use_container_width=True):
    if not user_query and not ref_image:
        st.warning("Please specify a description or upload a reference image to get started!")
    else:
        st.success("Curating your perfect outfit combinations using Graph & Vector search...")

        # -------------------------------------------------------------
        # PLACEHOLDER RESULTS DISPLAY
        # -------------------------------------------------------------
        st.markdown("### 🌟 Curated Recommendation: *Sunset Elegance*")
        
        # Grid layout for 4 items comprising the recommended outfit
        p_col1, p_col2, p_col3, p_col4 = st.columns(4)
        
        items = [
            {"name": "Pastel Linen Blazer", "cat": "Outerwear", "price": "$120", "id": "1"},
            {"name": "Silk Slip Camisole", "cat": "Tops", "price": "$45", "id": "2"},
            {"name": "Cropped Crepe Trousers", "cat": "Bottoms", "price": "$80", "id": "3"},
            {"name": "Strappy Heeled Sandals", "cat": "Shoes", "price": "$65", "id": "4"},
        ]
        
        cols = [p_col1, p_col2, p_col3, p_col4]
        for col, item in zip(cols, items):
            with col:
                st.markdown(
                    f"""
                    <div class="fashion-card">
                        <div class="product-category">{item['cat']}</div>
                        <div style="height: 180px; background-color: #1a1d29; margin: 15px 0; border-radius: 12px; display: flex; align-items: center; justify-content: center; border: 1px dashed rgba(255,255,255,0.1);">
                            <span style="color: #6b7280; font-size: 0.9rem;">Product Photo Placeholder</span>
                        </div>
                        <div class="product-title">{item['name']}</div>
                        <div class="product-price">{item['price']}</div>
                        <div class="compat-badge">ID: {item['id']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        # Style explanation box generated from LLM explainer
        st.markdown(
            """
            <div class="explanation-container">
                <div class="explanation-heading">Stylist's Aesthetic Notes</div>
                <p>This outfit coordinates soft pastel linen layers with structured crepe fabrics to capture the breezy, semi-formal nature of an outdoor summer wedding. The silk slip camisole injects a touch of sheen and class beneath the light blazer. The strappy sandals maintain styling simplicity while lengthening the leg lines. According to the styling compatibility engine, the structural lines of the trousers tie seamlessly with the light drape of the blazer, yielding a cohesion score of <b>94%</b>.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
else:
    # Initial landing guide state
    st.info("💡 Adjust the parameters in the sidebar or enter a prompt above, then click 'Curate Outfit Recommendation' to generate styling options.")
