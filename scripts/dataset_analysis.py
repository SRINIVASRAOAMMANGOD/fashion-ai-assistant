"""
Dataset Analysis Script.

Performs basic analysis and validation of the product and outfit catalog CSV files.
"""

import pandas as pd
from app.utils.config import Config


def analyze_datasets() -> None:
    """
    Loads product and outfit metadata and prints summary analytics.
    """
    config = Config()
    print("Starting dataset analysis...")

    try:
        products_df = pd.read_csv(config.products_csv_path)
        outfits_df = pd.read_csv(config.outfits_csv_path)
        print(f"Total Products loaded: {len(products_df)}")
        print(f"Total Outfits loaded: {len(outfits_df)}")
    except Exception as e:
        print(f"Error loading datasets: {e}")

    print("Dataset analysis complete.")


if __name__ == "__main__":
    analyze_datasets()
