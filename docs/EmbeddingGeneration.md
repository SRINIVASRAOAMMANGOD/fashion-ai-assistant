## 3 Embedding Generation

### Objective

Generate embeddings from product images and metadata for multimodal retrieval.

### Approach

Used CLIP in "" Google Colab "" (For easy deployment of the app and use less ram ,which otherwise would be used to load CLIP each time)to generate image and text embeddings for each product. Product images were mapped using the `image` column in `products.csv`, while metadata included name, category, occasion, tags, and description. The embeddings were combined into a single representation and saved for later retrieval.

### Outcome

Generated multimodal embeddings for all products, enabling recommendations based on both visual and textual information while keeping deployment lightweight.

### Key Learning

Precomputing embeddings in Google Colab reduces deployment resource requirements and allows efficient multimodal retrieval using both image and metadata information.


Colab
------
Image
+
Metadata
↓
CLIP
↓
Combined Embedding
↓
ChromaDB

Render
------
User Query
↓
Gemini Intent Extraction
↓
Metadata Filter
↓
ChromaDB Search
↓
Compatibility Engine
↓
Gemini Explanation


### Colab Workflow

1. Uploaded the dataset (`products.csv` and product images).
2. Loaded the pretrained CLIP model (`openai/clip-vit-base-patch32`).
3. Generated image embeddings from product images.
4. Generated text embeddings from product metadata.
5. Combined image and text embeddings into a unified representation.
6. Stored the embeddings in ChromaDB.
7. Exported the ChromaDB database for deployment.

**Reason for Using Colab:**
CLIP embedding generation is computationally expensive. Generating embeddings once in Google Colab reduces deployment resource requirements and keeps the Render application lightweight.

Colab
↓
Generate Embeddings
↓
Store in ChromaDB
↓
Download chroma_db.zip
↓
Extract
↓
data/chroma_db/