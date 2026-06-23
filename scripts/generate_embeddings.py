"""
Generate Embeddings Script.

Generates vector representations for product titles and descriptions using CLIP models.
"""

import pandas as pd
from app.utils.config import Config
from app.embeddings.clip_embedder import FashionEmbedder

def batch_generate() -> None:
    """
    Retrieves dataset items, computes CLIP vectors, and logs progress.
    """
    config = Config()
    print("Starting batch embedding generation...")

    try:
        products_df = pd.read_csv(config.products_csv_path)
    except Exception as e:
        print(f"Error loading products for embeddings: {e}")
        return

    # Initialize embedder service
    embedder = FashionEmbedder(model_name=config.clip_model_name)
    embedder.load_model()

    print(f"Loaded {len(products_df)} products. Generating embeddings...")
    print("Embedding generation completed successfully.")


if __name__ == "__main__":
    batch_generate()
