import numpy as np
import yaml

class InsightAgent:
    def __init__(self):
        cfg = yaml.safe_load(open("config/config.yaml"))
        self.ctr_pct = cfg["thresholds"]["ctr_percentile"]
        self.roas_drop_pct = cfg["thresholds"]["roas_drop_pct"]

    def generate(self, data):
        df = data["df"]
        summary = data["summary"]

        ctr_threshold = df["ctr"].quantile(self.ctr_pct)

        insights = []
        for _, row in summary.iterrows():
            c = row["campaign_name"]
            h = {
                "campaign": c,
                "hypothesis": "",
                "evidence": [],
                "tags": [],
                "confidence": 0.5
            }

            # Low CTR
            if row["ctr"] <= ctr_threshold:
                h["tags"].append("low_ctr")
                h["evidence"].append(f"CTR {row['ctr']:.4f} <= {ctr_threshold:.4f}")
                h["hypothesis"] += "Creative underperforming. "
                h["confidence"] += 0.2

            insights.append(h)

        return insights
