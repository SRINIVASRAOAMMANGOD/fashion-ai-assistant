class MultiModalRetriever:

    def score(
        self,
        metadata,
        intent
    ):

        score = 0

        # Gender Match
        if (
            intent.get("gender")
            and metadata.get("gender")
        ):

            gender = intent["gender"]

            if (
                gender == "male"
                and metadata["gender"] == "men"
            ):
                score += 30

            elif (
                gender == "female"
                and metadata["gender"] == "women"
            ):
                score += 30

        # Occasion Match
        if (
            intent.get("occasion")
            and metadata.get("occasion")
        ):

            if (
                metadata["occasion"].lower()
                ==
                intent["occasion"].lower()
            ):
                score += 50

        # Category Bonus

        category = str(
            metadata.get("category", "")
        ).lower()

        if (
            intent.get("occasion")
            == "office"
        ):

            if (
                "formal"
                in category
            ):
                score += 20

        return score