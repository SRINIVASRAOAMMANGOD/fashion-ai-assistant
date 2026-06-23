# app/recommendation/user_filter.py

import pandas as pd


class UserFilter:

    def __init__(
        self,
        products_path="data/products.csv"
    ):
        self.products = pd.read_csv(
            products_path
        )

    def filter_products(
        self,
        product_ids,
        gender,
        occasion
    ):

        filtered = []

        for product_id in product_ids:

            product = self.products[
                self.products["id"] == product_id
            ]

            if product.empty:
                continue

            product = product.iloc[0]

            if gender is None:
                gender_match = (
                    str(product["gender"]).lower() == "women"
                )
            else:
                gender_match = (
                    str(product["gender"]).lower()
                    == str(gender).lower()
    )

            occasion_match = (
                occasion is None
                or str(product["occasion"]).lower()
                == str(occasion).lower()
            )

            if gender_match and occasion_match:

                filtered.append({
                    "id": product["id"],
                    "name": product["name"],
                    "category": product["category"],
                    "gender": product["gender"],
                    "occasion": product["occasion"],
                    "image": product["image"]
                })

        return filtered