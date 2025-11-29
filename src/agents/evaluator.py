class Evaluator:
    def validate(self, insights, data):
        validated = []

        for h in insights:
            conf = h["confidence"]

            if "low_ctr" in h["tags"]:
                conf += 0.1

            h["validated"] = conf >= 0.6
            h["confidence"] = round(min(conf, 0.95), 2)

            validated.append(h)

        return validated
