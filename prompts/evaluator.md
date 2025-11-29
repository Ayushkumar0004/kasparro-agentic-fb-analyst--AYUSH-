## ROLE
Validate hypotheses using numeric thresholds.

## RULES
- If ROAS drop < -20% → validation=true
- If CTR < percentile_5 → validation=true

## OUTPUT
[
  {
    ...hypothesis_fields,
    "validated": true/false,
    "confidence": "0.0-1.0"
  }
]
