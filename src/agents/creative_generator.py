class CreativeGenerator:
    def generate(self, evaluated, data):
        df = data["df"]
        creatives = []

        for h in evaluated:
            if "low_ctr" in h["tags"]:
                msgs = df[df["campaign_name"] == h["campaign"]]["creative_message"].dropna().unique()

                suggestions = [
                    f"{m} — Limited-time offer!" for m in msgs[:3]
                ]

                creatives.append({
                    "campaign": h["campaign"],
                    "original_messages": msgs[:3].tolist(),
                    "suggested_messages": suggestions,
                    "suggested_ctas": ["Shop Now", "Buy Now"]
                })

        return creatives
