# app/recommendation/ranker.py

class OutfitRanker:

    def rank(
        self,
        products,
        retrieval_score=0
    ):

        ranked = []

        for idx, product in enumerate(products):

            score = retrieval_score

            # Prefer dresses
            if "dress" in str(
                product["category"]
            ).lower():
                score += 10

            # Prefer vacation categories
            if product["occasion"] == "vacation":
                score += 5

            # Small diversity score
            score += max(
                0,
                len(products) - idx
            )

            product["score"] = score

            ranked.append(product)

        ranked.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return ranked