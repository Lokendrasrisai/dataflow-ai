# DataFlow AI

DataFlow AI is a portfolio-grade data pipeline intelligence system that simulates ingestion, transformation, quality validation, anomaly detection, and executive monitoring for business data workflows.

## What it does
- simulates raw incoming operational/business data
- runs validation and quality checks
- detects anomalies and pipeline risks
- transforms data into analytics-ready outputs
- produces an executive summary dashboard
- shows how data engineering and AI can work together for operational reliability

## Why this project matters
This project adds the missing **data pipeline / data systems** signal to an AI portfolio. It shows the ability to think beyond models and into scalable data operations, quality monitoring, and business analytics readiness.

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline
streamlit run app/streamlit_app.py
```

## Outputs
- `outputs/raw_events.csv`
- `outputs/validated_events.csv`
- `outputs/anomaly_events.csv`
- `outputs/aggregated_metrics.csv`
- `outputs/dataflow_summary.json`
- `outputs/pipeline_metrics.txt`
