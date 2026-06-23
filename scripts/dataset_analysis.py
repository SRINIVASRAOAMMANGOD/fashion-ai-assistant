# """
# Dataset Analysis Script.

# Analyzes the products and outfits datasets to print out basic stats,
# column structures, missing values, and attribute distributions.

# python -m scripts.dataset_analysis

# """

# import pandas as pd

# # Load datasets
# products_df = pd.read_csv("data/products.csv")
# outfits_df = pd.read_csv("data/outfits.csv")

# # # Print sizes
# # print("=== Dataset Sizes ===")
# # print(f"Total products: {len(products_df)}")
# # print(f"Total outfits: {len(outfits_df)}\n")

# # # Print columns
# # print("=== Product Columns ===")
# # print(list(products_df.columns))
# # print("\n=== Outfit Columns ===")
# # print(list(outfits_df.columns), "\n")

# # # Print missing values count
# # print("=== Missing Values in Products ===")
# # print(products_df.isnull().sum()[products_df.isnull().sum() > 0])
# # print("\n=== Missing Values in Outfits ===")
# # print(outfits_df.isnull().sum()[outfits_df.isnull().sum() > 0], "\n")

# # # Print attribute distributions
# # print("=== Gender Distribution ===")
# # print("Products:\n", products_df["gender"].value_counts(dropna=False))
# # print("\nOutfits:\n", outfits_df["gender"].value_counts(dropna=False), "\n")

# # print("=== Occasion Distribution ===")
# # print("Products:\n", products_df["occasion"].value_counts(dropna=False))
# # print("\nOutfits:\n", outfits_df["occasion"].value_counts(dropna=False), "\n")

# # print("=== Category Distribution in Products ===")
# # print(products_df["category"].value_counts(dropna=False))
# # print(products_df["occasion"].unique())

# # import pandas as pd

# # df = pd.read_csv("data/outfits.csv")

# # print(df.columns.tolist())

# # print(df.head(1).to_dict("records"))

# import pandas as pd

# df = pd.read_csv("data/products.csv")

# print(df.columns.tolist())

# print(df[["id","name","image"]].head())

import pandas as pd

df = pd.read_csv("data/outfits.csv")

print(
    df.groupby(
        ["gender", "occasion"]
    ).size()
)