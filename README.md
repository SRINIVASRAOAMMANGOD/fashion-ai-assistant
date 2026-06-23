# AI Fashion Outfit Recommendation System (Internship Edition)

This is a simplified, production-ready implementation skeleton designed for a 2-day AI internship assignment. It sets up a clean architecture for fashion retrieval, aesthetic compatibility matching, and LLM orchestration.

---

## Folder Structure

```text
├── app/
│   ├── main.py                             # Orchestration entrypoint
│   ├── embeddings/
│   │   └── embedder.py                     # Multimodal CLIP embeddings service
│   ├── retrieval/
│   │   └── chroma_store.py                 # ChromaDB Vector Store operations
│   ├── recommendation/
│   │   ├── compatibility_engine.py         # Aesthetic compatibility matching logic
│   │   └── fashion_graph.py                # Graph modeling using NetworkX
│   ├── llm/
│   │   └── assistant.py                    # Gemini query intent and explanation generator
│   └── utils/
│       └── config.py                       # Configuration setting registry
│
├── data/
│   ├── products.csv                        # Product metadata (headers only)
│   ├── outfits.csv                         # Outfit composition linkages (headers only)
│   └── images/                             # Catalog images placeholder folder
│
├── scripts/
│   ├── dataset_analysis.py                 # Exploratory data script
│   └── generate_embeddings.py              # Catalog batch embedding script
│
├── streamlit_app.py                        # Web dashboard user interface
├── requirements.txt                        # Core package dependencies
├── .env                                    # Configuration parameters
└── .gitignore                              # Git exclusion rules
```

---

## Setup Instructions

### 1. Requirements
Ensure you have Python 3.10+ installed.

### 2. Configuration Setup
Modify the local `.env` configuration file parameters:
```env
GEMINI_API_KEY=your_gemini_api_key
```

### 3. Installation
Install all package dependencies:
```bash
pip install -r requirements.txt
```

### 4. Running Data Diagnostics
To analyze current catalogs:
```bash
python -m scripts.dataset_analysis
```

### 5. Running the Web UI
Run the Streamlit application interface:
```bash
streamlit run streamlit_app.py
```
