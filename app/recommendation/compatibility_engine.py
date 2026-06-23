import pandas as pd


class CompatibilityEngine:

    def __init__(
        self,
        outfits_path="data/outfits.csv"
    ):
        self.outfits = pd.read_csv(
            outfits_path
        )

    def get_outfit(
        self,
        product_id,
        occasion=None,
        gender=None
    ):

        id_columns = [
            "hero_id",
            "second_id",
            "layer_id",
            "footwear_id",
            "accessory_1_id",
            "accessory_2_id"
        ]

        # Convert LLM gender to dataset gender

        if gender == "male":
            gender = "men"

        elif gender == "female":
            gender = "women"

        # Pass 1:
        # Product + Occasion + Gender

        for _, row in self.outfits.iterrows():

            outfit_items = []

            for col in id_columns:

                if pd.notna(row[col]):
                    outfit_items.append(
                        str(row[col])
                    )

            if product_id not in outfit_items:
                continue

            occasion_match = (
                occasion is None
                or str(row["occasion"]).lower()
                == str(occasion).lower()
            )

            gender_match = (
                gender is None
                or str(row["gender"]).lower()
                == str(gender).lower()
            )

            if occasion_match and gender_match:
                return row.to_dict()

        # Pass 2:
        # Product + Gender

        for _, row in self.outfits.iterrows():

            outfit_items = []

            for col in id_columns:

                if pd.notna(row[col]):
                    outfit_items.append(
                        str(row[col])
                    )

            if product_id not in outfit_items:
                continue

            gender_match = (
                gender is None
                or str(row["gender"]).lower()
                == str(gender).lower()
            )

            if gender_match:
                return row.to_dict()

        # Pass 3:
        # Product only

        for _, row in self.outfits.iterrows():

            outfit_items = []

            for col in id_columns:

                if pd.notna(row[col]):
                    outfit_items.append(
                        str(row[col])
                    )

            if product_id in outfit_items:
                return row.to_dict()

        return None

    def get_ranked_outfits(
        self,
        retrieved_ids,
        intent,
        query=""
    ):
        id_columns = [
            "hero_id",
            "second_id",
            "layer_id",
            "footwear_id",
            "accessory_1_id",
            "accessory_2_id"
        ]

        intent_gender = intent.get("gender")
        normalized_intent_gender = None
        if intent_gender:
            intent_gender_lower = str(intent_gender).lower()
            if intent_gender_lower in ["male", "men", "man"]:
                normalized_intent_gender = "men"
            elif intent_gender_lower in ["female", "women", "woman"]:
                normalized_intent_gender = "women"
            else:
                normalized_intent_gender = intent_gender_lower

        intent_occasion = intent.get("occasion")
        intent_style = intent.get("style")

        candidates = []
        evaluated_outfit_ids = set()

        for rank_idx, product_id in enumerate(retrieved_ids):
            for _, row in self.outfits.iterrows():
                outfit_id = row["outfit_id"]
                if outfit_id in evaluated_outfit_ids:
                    continue

                outfit_items = []
                for col in id_columns:
                    if pd.notna(row[col]):
                        outfit_items.append(str(row[col]))

                if product_id in outfit_items:
                    evaluated_outfit_ids.add(outfit_id)

                    # Normalize outfit fields
                    outfit_gender = str(row["gender"]).lower().strip()
                    outfit_occasion = str(row["occasion"]).lower().strip()
                    outfit_wear_type = str(row.get("wear_type", "")).lower().strip()
                    theme_lower = str(row.get("theme", "")).lower()

                    # 1. Gender Match (+100)
                    gender_matches = False
                    if normalized_intent_gender is not None:
                        gender_matches = (outfit_gender == normalized_intent_gender)

                    # 2. Occasion Match (+100)
                    occasion_matches = False
                    if intent_occasion is not None:
                        occasion_matches = (outfit_occasion == str(intent_occasion).lower().strip())

                    # 3. Style Match (+50)
                    style_matches = False
                    if intent_style is not None:
                        style_matches = (outfit_wear_type == str(intent_style).lower().strip())

                    # 4. Theme Relevance (+20)
                    theme_relevant = False
                    if intent_occasion is not None and str(intent_occasion).lower().strip() in theme_lower:
                        theme_relevant = True
                    if intent_style is not None and str(intent_style).lower().strip() in theme_lower:
                        theme_relevant = True
                    
                    query_words = [w.strip(".,!?()\"'").lower() for w in query.split()]
                    stop_words = {"need", "outfit", "wear", "dress", "clothing", "look", "year", "old", "for", "with", "from", "that", "a", "an", "the", "to", "in", "on", "at", "and", "or"}
                    for w in query_words:
                        if len(w) > 3 and w not in stop_words and w in theme_lower:
                            theme_relevant = True
                            break

                    # Score calculation
                    score = 0
                    if gender_matches:
                        score += 100
                    if occasion_matches:
                        score += 100
                    if style_matches:
                        score += 50
                    if theme_relevant:
                        score += 20

                    # Exact match check
                    gender_filter_ok = (normalized_intent_gender is None or gender_matches)
                    occasion_filter_ok = (intent_occasion is None or occasion_matches)
                    is_exact = (gender_filter_ok and occasion_filter_ok)

                    candidates.append({
                        "outfit_id": outfit_id,
                        "product_id": product_id,
                        "theme": row.get("theme", "N/A"),
                        "occasion": row.get("occasion", "N/A"),
                        "gender": row.get("gender", "N/A"),
                        "score": score,
                        "is_exact": is_exact,
                        "retrieval_rank": rank_idx,
                        "outfit_row": row.to_dict()
                    })

        if not candidates:
            return None, []

        # Filter for exact matches if any exist
        exact_matches = [c for c in candidates if c["is_exact"]]
        if exact_matches:
            filtered_candidates = exact_matches
        else:
            filtered_candidates = candidates

        # Sort: first by score descending, second by retrieval_rank ascending (tie-breaker)
        sorted_candidates = sorted(
            filtered_candidates,
            key=lambda x: (-x["score"], x["retrieval_rank"])
        )

        best_candidate = sorted_candidates[0]
        
        # Sort all evaluated candidates by score desc for debug display
        all_candidates_sorted = sorted(
            candidates,
            key=lambda x: (-x["score"], x["retrieval_rank"])
        )

        return best_candidate["outfit_row"], all_candidates_sorted