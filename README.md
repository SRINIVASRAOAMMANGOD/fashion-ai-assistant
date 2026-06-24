# AI Fashion Outfit Recommendation System

A multimodal fashion recommendation system that combines CLIP embeddings, semantic vector search, multi-modal retrieval, outfit compatibility scoring, and LLM-powered explanations to generate personalized outfit recommendations.

---

## Features

* Multi-modal fashion retrieval using CLIP embeddings
* Semantic product search with ChromaDB
* User-aware recommendations based on:

  * Gender
  * Age
  * Occasion
  * Style Preference
* Outfit compatibility scoring and ranking
* LLM-powered intent extraction
* LLM-generated outfit explanations
* Interactive Streamlit UI
* Developer Mode for retrieval and ranking inspection

---

## Project Structure

```text
fashion-ai-assistant/

├── app/
│
│   ├── embeddings/
│   │   └── clip_embedder.py
│   │      # Generates CLIP image and text embeddings
│   │      # Converts fashion products and queries into vector representations
│   │
│   ├── llm/
│   │   └── assistant.py
│   │      # Gemini/OpenRouter integration
│   │      # Extracts user intent and generates outfit explanations
│   │
│   ├── recommendation/
│   │   ├── compatibility_engine.py
│   │   │  # Evaluates outfit compatibility
│   │   │  # Scores and selects the best outfit candidates
│   │   │
│   │   └── multimodal_retriever.py
│   │      # Multi-modal re-ranking layer
│   │      # Combines semantic similarity with metadata matching
│   │      # (gender, occasion, category)
│   │
│   ├── retrieval/
│   │   └── chroma_store.py
│   │      # ChromaDB vector database operations
│   │      # Product indexing and semantic retrieval
│   │
│   └── utils/
│       └── config.py
│          # Centralized configuration and environment variables
│
├── data/
│   │
│   ├── chroma_db/
│   │   # Persistent ChromaDB vector storage
│   │
│   ├── images/
│   │   # Product catalog images
│   │
│   ├── outfits.csv
│   │   # Outfit themes, product combinations,
│   │   # occasion labels and compatibility data
│   │
│   └── products.csv
│       # Fashion product catalog
│       # Metadata, descriptions, categories and image paths
│
├── scripts/
│   │
│   ├── dataset_analysis.py
│   │   # Dataset exploration and statistics
│   │   # Used for understanding product and outfit distributions
│   │
│   └── generate_embeddings.py
│       # Generates CLIP embeddings
│       # Stores products into ChromaDB
│
├── streamlit_app.py
│   # Main Streamlit frontend
│   # User interface, retrieval workflow,
│   # recommendation display and Developer Mode
│
├── requirements.txt
│   # Project dependencies
│
├── .env.example
│   # Example environment configuration
│
├── README.md
│   # Project documentation
│
└── .gitignore
    # Git ignored files and directories
```

```

---

# System Architecture

```text
User Query
      │
      ▼
Intent Extraction (Gemini/OpenRouter)
      │
      ▼
CLIP Text Embedding
      │
      ▼
ChromaDB Semantic Retrieval
      │
      ▼
Multi-modal Re-ranking
  • Visual Similarity
  • Gender Matching
  • Occasion Matching
  • Category Matching
      │
      ▼
Compatibility Engine
      │
      ▼
Outfit Ranking
      │
      ▼
LLM Explanation Generation
      │
      ▼
Streamlit User Interface
```

---

# Technologies Used

| Component             | Technology                          |
| --------------------- | ----------------------------------- |
| Frontend              | Streamlit                           |
| Computer Vision       | CLIP (ViT-B/32)                     |
| Vector Database       | ChromaDB                            |
| Embeddings            | CLIP Image & Text Embeddings        |
| Retrieval             | Semantic Vector Search              |
| Recommendation Engine | Hybrid Content-Based Recommendation |
| Multi-modal Retrieval | Metadata + Embedding Re-ranking     |
| LLM                   | Gemini via OpenRouter               |
| Data Processing       | Pandas                              |

---

# Recommendation Pipeline

### 1. Intent Extraction

The user's natural language query is analyzed using Gemini/OpenRouter to extract:

* Gender
* Age
* Occasion
* Style Preference

Example:

```json
{
  "gender": "female",
  "age": 35,
  "occasion": "office",
  "style": "formal"
}
```

---

### 2. Semantic Retrieval

The extracted query is converted into a CLIP text embedding and searched against product embeddings stored in ChromaDB.

Returns:

* Top-K semantically relevant products
* Associated metadata

---

### 3. Multi-modal Re-ranking

Retrieved products are re-ranked using:

* Gender match
* Occasion match
* Product category relevance
* Metadata similarity

This improves recommendation accuracy beyond pure vector similarity.

---

### 4. Outfit Compatibility Scoring

Candidate outfits are evaluated using:

* Occasion compatibility
* Gender compatibility
* Theme relevance
* Product relationships

The highest-scoring outfit is selected.

---

### 5. Explanation Generation

The final outfit is passed to Gemini/OpenRouter to generate a concise explanation describing:

* Why the outfit matches the occasion
* Why it fits the user's preferences
* Why it is appropriate for the user

---

# Setup Instructions

## Clone Repository

```bash
git clone <repository-url>
cd fashion-ai-assistant
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure Environment

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key
OPENROUTER_MODEL=google/gemini-2.5-flash
```

## Generate Embeddings

```bash
python -m scripts.generate_embeddings
```

## Run Application

```bash
streamlit run streamlit_app.py
```

---

# Example Queries

```text
Need a formal office outfit for a 35 year old woman
```

```text
Suggest a professional office look for a 28 year old man
```

```text
Recommend a stylish vacation outfit for a young woman
```

```text
Suggest a workout outfit for a 25 year old male
```

---

# Future Improvements

* Fashion Graph-Based Recommendations
* Visual Similarity Search from Uploaded Images
* Personalized User Profiles
* Learning-Based Outfit Ranking
* Feedback-Driven Recommendations
* Advanced Hybrid Search

```
```
