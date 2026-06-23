import pandas as pd


class CompatibilityEngine:

    def __init__(
        self,
        outfits_path="data/outfits.csv"
    ):
        self.outfits = pd.read_csv(
            outfits_path
        )

    def get_compatible_items(
        self,
        product_id
    ):

        compatible = []

        id_columns = [
            "hero_id",
            "second_id",
            "layer_id",
            "footwear_id",
            "accessory_1_id",
            "accessory_2_id"
        ]

        for _, row in self.outfits.iterrows():

            outfit_items = []

            for col in id_columns:

                if pd.notna(row[col]):
                    outfit_items.append(
                        str(row[col])
                    )

            if product_id in outfit_items:

                for item in outfit_items:

                    if item != product_id:
                        compatible.append(item)

        return list(set(compatible))