# Implementation Plan - Precomputed Multimodal Embedding Generation

This document details the strategy for precomputing product embeddings using CLIP in Google Colab and retrieving them efficiently in the production web app on Render.

---

## 1. Input Data Flow

```mermaid
graph LR
    CSV[data/products.csv] -->|1. Parse Metadata| Meta[Extract: name, category, occasion, tags, description]
    CSV -->|2. Resolve Local Image Path| ImgPath[images/myntra/28569210.jpg]
    Meta -->|3. Format Text Prompt| Prompt[Concatenated Text String]
    ImgPath -->|4. Read File| Img[PIL.Image Binary]
```

1. **Catalog Metadata Parsing**: Read `data/products.csv`. For each row, extract `name`, `category`, `occasion`, `tags`, and `description`.
2. **Text Prompt Formatting**: Concatenate metadata fields into a structured textual representation to maximize context capture:
   `f"A {category} named '{name}', suitable for {occasion} wear. Style tags: {tags}. Description: {description}"`
3. **Image Loading**: Read the corresponding catalog image from the path specified in the `image` column (e.g., `data/images/myntra/28569210.jpg`) and convert it to a PIL image.

---

## 2. Embedding Generation Flow (Google Colab)

Google Colab (GPU accelerated) loads the model, processes the dataset, and exports the vectors, avoiding runtime resource constraints.

```mermaid
graph TD
    CLIP[Load Pretrained CLIP Model] -->|1. Load Weights| Colab[Colab GPU Runtime]
    Prompt -->|2. Text Tokenizer| CLIP_Text[CLIP Text Encoder]
    Img -->|3. Image Preprocessor| CLIP_Vision[CLIP Vision Encoder]
    CLIP_Text -->|4. Normalize| Vec_Text[512d Normalized Text Vector]
    CLIP_Vision -->|5. Normalize| Vec_Img[512d Normalized Image Vector]
```

1. **Model Loading**: Load `CLIPModel` and `CLIPProcessor` (variant `openai/clip-vit-base-patch32`) in Google Colab.
2. **Vision Encoding**: Process the PIL image, run it through the CLIP vision encoder, and extract a 512-dimensional vector. Normalize the vector to unit length ($L_2$ norm).
3. **Text Encoding**: Tokenize the formatted prompt text, pass it through the CLIP text encoder, extract a 512-dimensional vector, and normalize it.

---

## 3. Combined Embedding Strategy

To integrate visual characteristics and text keywords into a single index entry, we combine both vectors:

$$\vec{v}_{combined} = \text{Normalize}\left( \alpha \vec{v}_{img} + (1 - \alpha) \vec{v}_{txt} \right)$$

- **Algorithm**: Compute the weighted sum of the normalized text and image vectors (using $\alpha = 0.5$ by default), then perform $L_2$ normalization on the resulting vector.
- **Rationale**: Since CLIP maps text and image representations into a shared latent space, adding the normalized vectors yields a midpoint vector that represents the union of their semantic content. The resulting vector remains **512-dimensional**, conserving database storage and accelerating vector calculations.

---

## 4. Output File Format

We will save the generated embeddings to a lightweight compressed NumPy file:
- **File Name**: `data/product_embeddings.npz`
- **Structure**: 
  - `ids`: Array of strings containing the unique product identifiers (e.g. `myntra_28569210`).
  - `embeddings`: Float32 matrix of shape `(num_products, 512)` containing the combined semantic vectors.
- **Why this format**: Extremely fast to serialize/deserialize using `numpy.savez_compressed` and `numpy.load`. It has zero dependencies beyond NumPy (which is already installed) and loads directly into RAM in milliseconds.

---

## 5. Architectural Design: Multimodal Retrieval on Render

Render's free tier has a **512MB RAM limit**, making it impossible to load the CLIP model (~350MB runtime footprint) without container crashes. We solve this bottleneck with a hybrid cloud-local search strategy:

```mermaid
sequenceDiagram
    participant User as Web UI (Render)
    participant LLM as Gemini API (Cloud)
    participant DB as Vector Store (Chroma)

    Note over User, LLM: Case A: Text Query Search
    User->>LLM: Send styling query (e.g., "beach wedding outfit")
    LLM->>User: Extract metadata tags: occasion='vacation', category='dresses'
    User->>DB: Query Chroma using pre-filtered metadata tags (0MB local AI footprint)

    Note over User, LLM: Case B: Multimodal Image Query
    User->>LLM: Upload reference image
    LLM->>LLM: Describe image contents & visual style (Gemini Vision)
    LLM->>User: Return text description + style tags
    User->>DB: Query Chroma using description embeddings or tags
```

1. **Precomputing**: Precomputing vectors in Colab leaves the web app with only database lookups, reducing local RAM requirements.
2. **Metadata Filtering for Text Queries**: For search queries, we use Gemini API (running in Google's cloud with zero Render memory footprint) to parse user intent into discrete tags (e.g. occasion, category). We then perform a fast pre-filtered query against Chroma DB.
3. **Cloud Vision for Image Queries**: When a user uploads a reference style image, the app sends it to the Gemini Vision API. Gemini describes the style and content of the image in detail. The web app uses this description to retrieve matching precomputed vectors, enabling visual search without loading PyTorch or CLIP vision weights locally.
