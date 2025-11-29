import yaml
from pathlib import Path

class Planner:
    def __init__(self):
        self.prompt = Path("prompts/planner.md").read_text()

    def decompose(self, query: str):
        return {
            "task": "diagnose_roas",
            "query": query,
            "subtasks": [
                "load_data",
                "summarize",
                "generate_insights",
                "evaluate",
                "generate_creatives"
            ]
        }
