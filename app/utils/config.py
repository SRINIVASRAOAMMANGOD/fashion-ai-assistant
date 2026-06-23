"""
Configuration module.

Handles loading configurations from environmental settings.
"""

import os


class Config:
    """
    Application configuration registry loaded from environment variables.
    """

    def __init__(self):
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
        self.clip_model_name = os.getenv("CLIP_MODEL_NAME", "openai/clip-vit-base-patch32")
        self.chroma_db_path = os.getenv("CHROMA_DB_PATH", "./chroma_db")
        self.products_csv_path = os.getenv("PRODUCTS_CSV_PATH", "data/products.csv")
        self.outfits_csv_path = os.getenv("OUTFITS_CSV_PATH", "data/outfits.csv")
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.debug = os.getenv("DEBUG", "True").lower() == "true"
