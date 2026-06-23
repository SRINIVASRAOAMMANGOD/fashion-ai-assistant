## Retrieval System

### Objective

Build a retrieval pipeline that identifies the most relevant fashion products based on user preferences using both metadata and multimodal embeddings.

### Approach

The retrieval system uses a hybrid search strategy combining metadata filtering and vector similarity search. User queries are first processed by Gemini to extract structured attributes such as occasion, category, and style. These attributes are used to filter products in ChromaDB, reducing the search space. Similarity search is then performed on precomputed CLIP-based multimodal embeddings generated from product images and metadata.

### Outcome

The system successfully retrieves the most relevant fashion products for a given user query. By combining structured filters with semantic similarity search, retrieval accuracy is improved while reducing irrelevant results. The retrieved products serve as candidate items for the compatibility and outfit ranking stages.

### Key Learning

Hybrid retrieval provides better performance than using metadata filtering or vector search alone. Metadata improves precision, while multimodal embeddings capture semantic relationships between fashion products, resulting in more relevant recommendations.

query
↓
Gemini Intent
↓
Query Embedding
↓
Chroma Retrieval
↓
Retrieved Products