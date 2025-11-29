# Agent Graph — Kasparro Agentic System

```mermaid
flowchart LR
  U[User Query] --> P[Planner Agent]
  P --> D[Data Agent]
  D --> I[Insight Agent]
  I --> E[Evaluator Agent]
  E --> C[Creative Generator]
  E --> R[Reports]
  C --> R
  I --> L[Logs]
