# StyleSense Fashion Outfit Recommendation System 

An end-to-end, context-aware styling assistant that combines **multimodal computer vision**, **semantic vector search**, **rule-based outfit coordination**, and **large language models** to deliver highly personalized fashion recommendations from natural language queries.

---

## System Architecture

The AI Fashion Outfit Recommendation System operates using two primary pipelines:

1. **Offline Embedding Pipeline (Google Colab):** Precomputes and indexes product catalog features.
2. **Online Recommendation Pipeline (Streamlit Production):** Resolves natural language user queries into coordinated, explained outfits at runtime.

### Visual Pipeline
![End-to-End System Architecture](docs/architecture.jpg)
*Figure 1: End-to-End Pipeline of the AI Fashion Outfit Recommendation System*

### Pipeline Workflow Details

#### 1. Offline Embedding Pipeline
```text
  +------------------+     +--------------------+     +-----------------------+
  |   products.csv   |     |   Product Images   |     | Preprocessing (Colab) |
  | (Catalog Config) |     |  (Catalog Assets)  |     | - Image Resizing      |
  +--------+---------+     +---------+----------+     | - Text Formatting     |
           |                         |                +-----------+-----------+
           +------------+------------+                            |
                        |                                         v
                        |                             +-----------------------+
                        |                             |   CLIP Model (GPU)    |
                        |                             |  clip-vit-base-patch32|
                        v                             +-----------+-----------+
            +-----------------------+                             |
            | Combined Embeddings   | <---------------------------+
            | (Image + Text Vector) |
            +-----------+-----------+
                        |
                        v
            +-----------------------+
            |  ChromaDB Indexing    |
            |  (Persisted Database) |
            +-----------------------+
```

#### 2. Online Recommendation Pipeline
```text
      +-----------------------------------------------------------------------+
      |                           User Query (Text)                           |
      +-----------------------------------+-----------------------------------+
                                          |
                                          v
      +-----------------------------------+-----------------------------------+
      |             Intent Extraction (Gemini 2.5 Flash / OpenRouter)         |
      |     Extracts: occasion, style, region, colors, budget & constraints    |
      +-----------------------------------+-----------------------------------+
                                          |
                                          v
      +-----------------------------------+-----------------------------------+
      |                Query Embedding Generation (CLIP Text)                 |
      +-----------------------------------+-----------------------------------+
                                          |
                                          v
      +-----------------------------------+-----------------------------------+
      |                    Vector Search (ChromaDB)                           |
      |                    Retrieves Top-K (K=10) Products                    |
      +-----------------------------------+-----------------------------------+
                                          |
                                          v
      +-----------------------------------+-----------------------------------+
      |               Multi-modal Re-ranking (Metadata Scoring)               |
      |            Scoring: Gender Match (+30) | Occasion Match (+50)         |
      +-----------------------------------+-----------------------------------+
                                          |
                                          v
      +-----------------------------------+-----------------------------------+
      |                  Rule-Based Compatibility Engine                      |
      |           Combines retrieved candidate items into complete outfits    |
      |           Scores outfits based on demographic & style rules          |
      +-----------------------------------+-----------------------------------+
                                          |
                                          v
      +-----------------------------------+-----------------------------------+
      |         LLM Styling Explanation Generation (Gemini 2.5 Flash)         |
      +-----------------------------------+-----------------------------------+
                                          |
                                          v
      +-----------------------------------+-----------------------------------+
      |                            Streamlit UI                               |
      +-----------------------------------------------------------------------+
```

For a deep dive into the math, design decisions, and system performance review, check out the [Technical Documentation](TECHNICAL_DOCUMENTATION.md).

---

## Features

* **Natural Language Intent Extraction:** Uses Gemini 2.5 Flash (via OpenRouter) to extract explicit fashion preferences, including occasion, style, regional style, colors, budget, and additional clothing requirements.
* **Multimodal Product Search:** Blends CLIP text and image embeddings in a shared 512-dimensional vector space to find relevant catalog items using semantic search.
* **Persistent Vector Store:** Powered by ChromaDB for fast, local cosine-similarity retrieval.
* **Context-Aware Re-ranking:** A custom multi-modal retriever that adjusts candidate scores using demographic and category match rules (Gender: `+30`, Occasion: `+50`, Category: `+20`).
* **Rule-Based Compatibility Engine:** Combines individual items into curated, complete outfits (tops, bottoms, layers, footwear, accessories) based on coordination rules and style patterns.
* **LLM Styling Explanations:** Explains the stylist rationale behind the chosen outfit components in natural language.
* **Developer Debug Mode:** Streamlit UI toggle allowing developers to inspect intent parsing, raw ChromaDB retrieval, re-ranking scores, and raw database outputs.

---

## Repository Structure

```text
fashion-ai-assistant/
│
├── app/
│   ├── embeddings/
│   │   └── clip_embedder.py         # Generates query text embeddings using CLIP
│   ├── llm/
│   │   └── assistant.py             # Interfaces with Gemini 2.5 Flash for NLU & explanations
│   ├── recommendation/
│   │   ├── compatibility_engine.py  # Coordinates and ranks cohesive multi-item outfits
│   │   └── multimodal_retriever.py  # Re-ranks items using category & profile rules
│   ├── retrieval/
│   │   └── chroma_store.py          # Queries persistent ChromaDB vector store
│   └── utils/
│       └── config.py                # Environment configuration loading
│
├── data/
│   ├── chroma_db/                   # Persisted ChromaDB vector indexing files
│   ├── images/                      # Catalog image assets partitioned by source
│   ├── outfits.csv                  # Stylist-curated outfit compatibility mapping
│   └── products.csv                 # Product catalog inventory & metadata
│
├── docs/
│   ├── architecture.jpg             # High-level pipeline architecture diagram
│   └── *.md                         # Component notes & development documentation
│
├── scripts/
│   ├── dataset_analysis.py          # Script to analyze products & outfits distributions
│   └── generate_embeddings.py       # Precomputes CLIP embeddings offline
│
├── .env.example                     # Reference file for environment keys
├── .gitignore                       # Standard git ignore definitions
├── implementation_plan.md           # Documentation for project planning
├── README.md                        # Project landing page & quick start guide
├── requirements.txt                 # Project python dependency manifest
├── runtime.txt                      # Runtime configuration target for deployment
├── streamlit_app.py                 # Main Streamlit frontend application
└── TECHNICAL_DOCUMENTATION.md       # Comprehensive system design documentation
```

---

## Quick Start Guide

### 1. Clone the Repository
```bash
git clone <repository-url>
cd fashion-ai-assistant
```

### 2. Set Up Virtual Environment & Dependencies
We recommend using Python 3.11. Build and activate a virtual environment, then install requirements:
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your OpenRouter credentials:
```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=google/gemini-2.5-flash
```

### 4. Initialize the Vector Store (Optional)
If you need to regenerate the ChromaDB vector database locally from the raw catalog:
```bash
python -m scripts.generate_embeddings
```
*(Note: To keep the production app lightweight, embeddings were precomputed offline using a GPU-accelerated Google Colab environment to save RAM).*

### 5. Launch the Streamlit App
Run the local Streamlit development server:
```bash
streamlit run streamlit_app.py
```
The application will open automatically at `http://localhost:8501`.

---

## Example Queries to Try

* **Formal Office:** *"Need a formal office outfit for a 35 year old woman"*
* **Smart Casual:** *"Suggest a professional office look for a 28 year old man"*
* **Beach Vacation:** *"Recommend a stylish vacation outfit for a young woman"*
* **Activewear:** *"Suggest a workout outfit for a 25 year old male"*
* **Ethnic Festive:** *"Suggest a traditional ethnic wedding outfit for a woman"*

---

## Technical Implementation Highlights

* **Precomputed Vectors:** To bypass the RAM limitations of free cloud hosting platforms, product image and metadata embeddings are precomputed offline and persisted into ChromaDB.
* **Blended Embeddings:** Fuses visual and text embeddings into a single representation.
* **Explicit-Preference Matching:** The compatibility engine will not present an outfit as a match when its catalogue data conflicts with an explicit gender, occasion, style, regional, color, clothing, or total-outfit budget requirement.
* **Inspiration-Only Fallback:** When no catalogue outfit satisfies the explicit requirements, the Streamlit app asks the LLM for a generic inspiration idea. It is labeled as generated inspiration, not a catalogue product, price, or availability claim.

For a full explanation of design tradeoffs, system constraints, deployment setups, and optimization strategies, please refer to [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md).

---

## Future Roadmap

1. **Fashion Graph recommendations:** Model brand compatibility, color theory rules, and sizing categories using Graph Neural Networks (GNNs).
2. **Hybrid Keyword + Vector Search:** Integrate BM25 search with dense CLIP embeddings to boost exact keyword match performance.
3. **Deep Similarity Networks:** Train Siamese or Contrastive neural networks directly on user outfits to learn compatibility weights instead of relying on rigid rules.
4. **User Profile Personalization:** Store sizing history, brand affinity, and past feedback to tailor recommendations.
