from src.agents.evaluator import Evaluator

def test_evaluator():
    ev = Evaluator()
    sample = [{
        "campaign": "Test",
        "tags": ["low_ctr"],
        "confidence": 0.5,
        "evidence": []
    }]
    out = ev.validate(sample, {})
    assert out[0]["validated"] == True
    assert out[0]["confidence"] > 0.5
