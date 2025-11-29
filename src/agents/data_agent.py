import pandas as pd
import yaml
from pathlib import Path

class DataAgent:
    def __init__(self):
        self.config = yaml.safe_load(open("config/config.yaml"))

    def load(self):
        path = self.config["data"]["sample_path"] if self.config["data"]["use_sample_data"] \
            else self.config["data"]["full_path"]

        df = pd.read_csv(path, parse_dates=["date"])
        return df

    def summarize(self, df):
        summary = df.groupby("campaign_name").agg(
            spend=("spend", "sum"),
            impressions=("impressions", "sum"),
            clicks=("clicks", "sum"),
            ctr=("ctr", "mean"),
            revenue=("revenue", "sum"),
            roas=("roas", "mean")
        ).reset_index()
        return summary

    def compute_roas_series(self, df):
        ts = df.groupby(["date", "campaign_name"]).roas.mean().reset_index()
        return ts

    def process(self):
        df = self.load()
        return {
            "df": df,
            "summary": self.summarize(df),
            "roas_series": self.compute_roas_series(df)
        }
