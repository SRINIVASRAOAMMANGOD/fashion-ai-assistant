# Database Schema & Relations

> **Project:** AI Fashion Outfit Recommendation System  
> **Databases:** Structured CSV Catalogs + ChromaDB Vector Store  

---

## Overview

The system uses a **two-layer data architecture**:

| Layer | Technology | Purpose |
|:---|:---|:---|
| **Relational Layer** | CSV Files (Pandas) | Structured product metadata and stylist-curated outfit templates |
| **Vector Layer** | ChromaDB | Dense 512-dimensional CLIP embeddings for semantic similarity search |

Both layers are connected by **`product_id`** — a shared primary key that bridges metadata lookups with vector retrievals.

---

## 1. Relational Layer (CSV Databases)

### 1.1. `products.csv` — Product Catalog

Stores metadata for every individual fashion item in the inventory.

| Column | Type | Key | Description | Example |
|:---|:---|:---|:---|:---|
| `id` | `string` | Primary Key | Unique product identifier — format: `{source}_{product_number}` | `myntra_28569210` |
| `name` | `string` | | Full product title | `Cotton Slim Fit Formal Shirt` |
| `brand` | `string` | | Brand name | `Arrow` |
| `price_inr` | `integer` | | Price in Indian Rupees (INR) | `1099` |
| `rating` | `float` | | Average user rating (out of 5) | `4.5` |
| `rating_count` | `integer` | | Number of ratings | `69` |
| `gender` | `string` | | Target demographic | `men`, `women`, `unisex` |
| `wear_type` | `string` | | High-level clothing category | `western`, `ethnic` |
| `category` | `string` | | Specific item type (slug format) | `formal-shirts`, `suits`, `track-pants` |
| `category_label` | `string` | | Human-readable category label | `Formal Shirts`, `Suits` |
| `occasion` | `string` | | Usage context tag | `office`, `casual`, `party`, `festive`, `wedding`, `sports`, `vacation`, `winter` |
| `tags` | `string` | | Semicolon-separated metadata tags for CLIP | `men;western;formal-shirts;office;Arrow` |
| `description` | `string` | | Product description with color, material, pattern | `White solid opaque Formal shirt, cutaway collar...` |
| `description_source` | `string` | | Source of description (`site` or `metadata`) | `site` |
| `image` | `string` | | Relative file path to product image | `images/myntra/28569210.jpg` |
| `site` | `string` | | Source e-commerce platform | `myntra`, `ajio`, `nykaa` |
| `product_url` | `string` | | Direct link to original listing | `https://www.myntra.com/...` |
| `collected_at` | `datetime` | | ISO 8601 timestamp of data collection | `2026-06-11T18:11:30Z` |

**Cardinality:** ~70 products

**Allowed values for `occasion`:**

```
casual | party | office | festive | wedding | sports | vacation | winter
```

---

### 1.2. `outfits.csv` — Outfit Compatibility Database

Defines stylist-curated outfit combinations, linking multiple products into a cohesive look.

| Column | Type | Key | Description | Example |
|:---|:---|:---|:---|:---|
| `outfit_id` | `string` | Primary Key | Unique outfit identifier — format: `outfit {prefix}{number}` | `outfit W1`, `outfit M4` |
| `gender` | `string` | | Target demographic for the outfit | `women`, `men` |
| `wear_type` | `string` | | Outfit style category | `western`, `ethnic` |
| `occasion` | `string` | | Outfit usage context | `party`, `office`, `casual`, `festive`, `wedding`, `sports`, `vacation`, `winter` |
| `theme` | `string` | | Curated style concept / mood name | `Black cocktail`, `Crisp office formal` |
| `hero` | `string` | | Name of the primary/hero garment | `Women Bodycon Midi Length Dress (Fyre Rose)` |
| `hero_id` | `string` | FK -> products.id | Product ID of the hero garment | `ajio_703182002` |
| `second` | `string` | | Name of the complementary garment (bottomwear/skirt) | `Women Olive High-Rise Trousers` |
| `second_id` | `string` | FK -> products.id (nullable) | Product ID of the second garment | `nykaa_19331662` |
| `layer` | `string` | | Name of the outerwear (blazer, coat, jacket) | `Single-Breasted Formal Blazer` |
| `layer_id` | `string` | FK -> products.id (nullable) | Product ID of the layer garment | `myntra_30441198` |
| `footwear` | `string` | | Name of the matching footwear | `Classic Women's Heels (Lavie)` |
| `footwear_id` | `string` | FK -> products.id | Product ID of the footwear | `myntra_42540276` |
| `accessory_1` | `string` | | Name of the primary accessory (bag, jewelry) | `Sparkle Framed Clutch (Lavie)` |
| `accessory_1_id` | `string` | FK -> products.id | Product ID of accessory 1 | `myntra_15660676` |
| `accessory_2` | `string` | | Name of the secondary accessory (optional) | `Women Stone-Studded Necklace & Earrings Set` |
| `accessory_2_id` | `string` | FK -> products.id (nullable) | Product ID of accessory 2 | `ajio_700825576` |
| `palette` | `string` | | Comma-separated dominant color palette | `black / red`, `grey / brown / pink / black` |
| `items_count` | `integer` | | Total number of products in the outfit | `3`, `4`, `5` |
| `total_price_inr` | `integer` | | Sum of all item prices in INR | `2313` |
| `image_files` | `string` | | Semicolon-separated relative image paths for all outfit items | `images/ajio/703182002.jpg;images/myntra/42540276.jpg` |
| `stylist_rationale` | `string` | | Stylist-written coordination notes | `Black midi with a gold chain waist detail...` |

**Cardinality:** ~26 outfits

> **Note:** `second_id`, `layer_id`, and `accessory_2_id` are **nullable** — not every outfit requires all garment slots (e.g., a dress may not need a separate bottom).

---

## 2. Vector Layer — ChromaDB

### 2.1. Collection: `fashion_products`

A persistent vector index that stores precomputed CLIP embeddings for each product.

| Field | Type | Description |
|:---|:---|:---|
| `id` | `string` | Product ID — matches `products.id` (e.g., `myntra_28569210`) |
| `embedding` | `float[512]` | L2-normalized, combined CLIP image + text embedding vector |
| `metadata` | `object` | Structured product metadata stored alongside the vector |

**Metadata fields stored inside ChromaDB:**

| Metadata Key | Type | Source |
|:---|:---|:---|
| `name` | `string` | `products.name` |
| `gender` | `string` | `products.gender` |
| `occasion` | `string` | `products.occasion` |
| `category` | `string` | `products.category` |
| `wear_type` | `string` | `products.wear_type` |
| `brand` | `string` | `products.brand` |
| `price_inr` | `integer` | `products.price_inr` |

**Distance Metric:** Cosine Similarity  
**Storage:** Disk-backed persistent client at `data/chroma_db/`  
**Embedding Dimensions:** 512  

**How embeddings are built (Offline Pipeline):**

```
Text Prompt   ---> CLIP Text Encoder  --->  Text Vector (512-d)   ---+
Product Image ---> CLIP Image Encoder ---> Image Vector (512-d)   ---+--> Blended Vector (L2-normalized) --> ChromaDB
```

---

## 3. Entity Relationship Diagram

```
+---------------------------------------+
|           products.csv                |
|                                       |
|  id  (PK) ----------------------------+---+
|  name                                 |   |
|  brand                                |   |
|  price_inr                            |   |
|  rating                               |   |
|  rating_count                         |   |
|  gender                               |   |
|  wear_type                            |   |
|  category                             |   |
|  category_label                       |   |
|  occasion                             |   |
|  tags                                 |   |
|  description                          |   |
|  image                                |   |
|  site                                 |   |
|  product_url                          |   |
|  collected_at                         |   |
+---------------------------------------+   |
                                            |  id referenced 1-to-many (up to 6 slots per outfit)
+-------------------------------------------+---+
|                  outfits.csv                   |
|                                                |
|  outfit_id (PK)                                |
|  gender                                        |
|  wear_type                                     |
|  occasion                                      |
|  theme                                         |
|  hero         <- hero_id        (FK, required) |
|  second       <- second_id      (FK, optional) |
|  layer        <- layer_id       (FK, optional) |
|  footwear     <- footwear_id    (FK, required) |
|  accessory_1  <- accessory_1_id (FK, required) |
|  accessory_2  <- accessory_2_id (FK, optional) |
|  palette                                       |
|  items_count                                   |
|  total_price_inr                               |
|  image_files                                   |
|  stylist_rationale                             |
+------------------------------------------------+

+--------------------------------------------------+
|         ChromaDB: fashion_products               |
|                                                  |
|  id  (= products.id)  <--- SHARED KEY            |
|  embedding[512]                                  |
|  metadata:                                       |
|    -> name, gender, occasion, category,          |
|       wear_type, brand, price_inr                |
+--------------------------------------------------+
```

---

## 4. Foreign Key Relations Summary

| Relation | From Table | Column | To Table | Column | Nullable |
|:---|:---|:---|:---|:---|:---|
| Hero Garment | `outfits` | `hero_id` | `products` | `id` | No |
| Second Garment | `outfits` | `second_id` | `products` | `id` | Yes |
| Layer (Outerwear) | `outfits` | `layer_id` | `products` | `id` | Yes |
| Footwear | `outfits` | `footwear_id` | `products` | `id` | No |
| Accessory 1 | `outfits` | `accessory_1_id` | `products` | `id` | No |
| Accessory 2 | `outfits` | `accessory_2_id` | `products` | `id` | Yes |
| Vector Index | `chroma_db` | `id` | `products` | `id` | No |

---

## 5. Product ID Format

Product IDs encode their origin e-commerce platform:

| Prefix | Platform | Example |
|:---|:---|:---|
| `myntra_` | Myntra | `myntra_28569210` |
| `ajio_` | AJIO | `ajio_703182002` |
| `nykaa_` | Nykaa | `nykaa_19331662` |

---

## 6. Outfit Slot Roles

Each outfit in `outfits.csv` uses up to **6 product slots**:

| Slot | Column | Role | Required |
|:---|:---|:---|:---|
| **Hero** | `hero_id` | Primary garment (topwear, dress, kurta) | Yes |
| **Second** | `second_id` | Complementary piece (trousers, skirt, leggings) | Optional |
| **Layer** | `layer_id` | Outerwear (blazer, jacket, coat, dupatta) | Optional |
| **Footwear** | `footwear_id` | Matching shoes, sandals, heels, sneakers | Yes |
| **Accessory 1** | `accessory_1_id` | Bag, clutch, necklace, watch | Yes |
| **Accessory 2** | `accessory_2_id` | Secondary jewelry, belt, sunglasses | Optional |

---

## 7. Compatibility Engine Data Flow

```
User Query (natural language)
        |
        v
[Intent Extraction - LLM]
   -> { gender, age, occasion, style }
        |
        v
[Query Embedding - CLIP Text Encoder]
   -> 512-dimensional vector
        |
        v
[ChromaDB Vector Search]
   -> Top-10 product IDs          <-- reads: fashion_products (vector layer)
        |
        v
[MultiModal Re-ranking]
   -> Scored & sorted product IDs <-- reads: products.csv metadata
        |
        v
[Compatibility Engine]
   -> Matches product IDs to outfits  <-- reads: outfits.csv (hero_id, second_id, layer_id, ...)
   -> Scores: gender (+100), occasion (+100), style (+50), theme (+20)
        |
        v
[Best Outfit Selected]
   -> Full outfit row with all item IDs
        |
        v
[LLM Explanation + UI Rendering]
   -> Product details fetched from products.csv using item IDs
```

---

## 8. Re-ranking Score Rules

| Rule | Condition | Points | Applied In |
|:---|:---|:---|:---|
| Gender Match | Intent gender == product/outfit gender | +30 (retriever) / +100 (outfit) | `MultiModalRetriever` / `CompatibilityEngine` |
| Occasion Match | Intent occasion == product/outfit occasion | +50 (retriever) / +100 (outfit) | `MultiModalRetriever` / `CompatibilityEngine` |
| Category Bonus | Occasion is `office` AND category contains `formal` | +20 | `MultiModalRetriever` |
| Style Match | Intent style == outfit `wear_type` | +50 | `CompatibilityEngine` |
| Theme Relevance | Intent terms appear in outfit `theme` | +20 | `CompatibilityEngine` |

---

*End of Database Schema Documentation.*
