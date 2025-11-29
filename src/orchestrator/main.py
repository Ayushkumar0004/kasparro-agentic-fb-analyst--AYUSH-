import json
from pathlib import Path
from agents.planner import Planner
from agents.data_agent import DataAgent
from agents.insight_agent import InsightAgent
from agents.evaluator import Evaluator
from agents.creative_generator import CreativeGenerator

def orchestrate(query):
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    planner = Planner()
    plan = planner.decompose(query)

    data_agent = DataAgent()
    data = data_agent.process()

    insight_agent = InsightAgent()
    insights = insight_agent.generate(data)

    evaluator = Evaluator()
    evaluated = evaluator.validate(insights, data)

    creative_gen = CreativeGenerator()
    creatives = creative_gen.generate(evaluated, data)

    # Write outputs
    (reports_dir / "insights.json").write_text(json.dumps(evaluated, indent=2))
    (reports_dir / "creatives.json").write_text(json.dumps(creatives, indent=2))

    # Summary report
    with open(reports_dir / "report.md", "w") as f:
        f.write("# Kasparro FB Ads Report\n\n")
        for item in evaluated:
            f.write(f"## {item['campaign']}\n")
            f.write(f"- Hypothesis: {item['hypothesis']}\n")
            f.write(f"- Confidence: {item['confidence']}\n")
            for e in item["evidence"]:
                f.write(f"  - Evidence: {e}\n")
