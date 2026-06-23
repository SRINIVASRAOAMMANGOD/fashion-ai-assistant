# AI Fashion Outfit Recommendation System

A multimodal fashion recommendation system that combines image embeddings, vector search, compatibility scoring, and LLM-powered explanations to generate personalized outfit recommendations.

## Project Structure

```text
AI-Fashion-Outfit-Recommendation-System/

├── app/
│   ├── main.py
│   │
│   ├── embeddings/
│   │   └── clip_embedder.py
│   │
│   ├── retrieval/
│   │   └── chroma_store.py
│   │
│   ├── recommendation/
│   │   ├── compatibility_engine.py
│   │   └── fashion_graph.py
│   │
│   ├── llm/
│   │   └── assistant.py
│   │
│   └── utils/
│       └── config.py
│
├── data/
│   ├── products.csv
│   ├── outfits.csv
│   └── images/
│
├── scripts/
│   ├── dataset_analysis.py
│   └── generate_embeddings.py
│
├── streamlit_app.py
├── requirements.txt
├── .env.example
├── README.md
└── .gitignore
```
