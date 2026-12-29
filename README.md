# Service Delivery Executive Cockpit

A portfolio-grade Streamlit prototype for service delivery governance, designed around an executive operating rhythm: service health, operational control, trends, and accountable actions.

## What it demonstrates

- **Executive overview:** service RAG scorecard, headline KPIs, leadership focus and action summary.
- **Operational governance:** incident priority exposure, backlog ageing, team workload and management interpretation.
- **SLA & service trends:** six-month SLA, availability and major-incident trends with service filtering.
- **Risk & action register:** owner, priority, due date and status tracking for governance follow-through.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Design and data principles

- All data is synthetic and illustrative. No customer, employer, or production information is included.
- No live enterprise integrations are connected.
- Existing RAG logic remains in `services/scorecard.py`: availability, SLA achievement and major incidents contribute to the worst-of-three service rating.
- Trend and operational insights are descriptive, not predictive.
- This is a portfolio prototype, not a production-ready ITSM system.

## Project structure

```
app.py
data/
  demo_data.py
  governance_data.py
screens/
  governance.py
  trends.py
services/
  scorecard.py
  trend_metrics.py
tests/
```

## Next evolution

Potential next increments include editable action ownership, drill-through from a service to incident records, scenario-based service reviews, and validated imports from an explicitly approved data source.
