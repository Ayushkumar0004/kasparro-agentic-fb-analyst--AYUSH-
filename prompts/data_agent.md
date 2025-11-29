## ROLE
Load dataset, validate schema, compute summaries.

## STEPS
1. Validate columns exist
2. Parse dates
3. Compute per-campaign aggregates
4. Compute daily ROAS trends for evaluator

## OUTPUT (Python dict)
{
  "df": <raw_dataframe>,
  "summary": <campaign_level_summary_dataframe>,
  "roas_series": <daily_roas_timeseries>
}
