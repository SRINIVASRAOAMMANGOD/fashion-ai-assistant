# app/recommendation/ranker.py

class OutfitRanker:

    def rank(
        self,
        products,
        retrieval_score=0
    ):

        ranked = []

        for product in products:

            score = 0

            score += retrieval_score

            score += 5

            score += 5

            score += 3

            product["score"] = score

            ranked.append(product)

        ranked.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return ranked