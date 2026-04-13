import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

import json
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

from src.config import RAW_PATH, VALIDATED_PATH, ANOMALY_PATH, AGG_PATH, SUMMARY_PATH, METRICS_PATH
from src.pipeline import main as run_pipeline

st.set_page_config(page_title="DataFlow AI", layout="wide")

def ensure_artifacts():
    required_paths = [RAW_PATH, VALIDATED_PATH, ANOMALY_PATH, AGG_PATH, SUMMARY_PATH]
    missing = [p for p in required_paths if not p.exists()]
    if missing:
        st.warning("No generated outputs found. Initializing DataFlow AI...")
        try:
            with st.spinner("Running data pipeline, validation, and anomaly detection..."):
                run_pipeline()
            st.success("DataFlow AI initialized successfully.")
            st.rerun()
        except Exception as e:
            st.error(f"Initialization failed: {e}")
            st.stop()

ensure_artifacts()

st.markdown(
    '''
    <style>
    .block-container {padding-top: 1.3rem; max-width: 1300px;}
    .hero {
      padding: 1.5rem 1.7rem;
      border-radius: 28px;
      background: linear-gradient(135deg, rgba(15,23,42,0.98), rgba(14,165,233,0.90), rgba(249,115,22,0.76));
      border: 1px solid rgba(255,255,255,0.10);
      box-shadow: 0 24px 60px rgba(2,6,23,0.30);
      margin-bottom: 1rem;
    }
    .hero h1 {color: white; margin: 0 0 0.25rem 0; font-size: 2.35rem;}
    .hero p {color: #f1f5f9; margin: 0; line-height: 1.75;}
    </style>
    ''',
    unsafe_allow_html=True
)

st.markdown(
    '''
    <div class="hero">
      <h1>DataFlow AI</h1>
      <p>Data pipeline intelligence system for ingestion, validation, anomaly detection, and analytics readiness.</p>
    </div>
    ''',
    unsafe_allow_html=True
)

validated_df = pd.read_csv(VALIDATED_PATH)
anomaly_df = pd.read_csv(ANOMALY_PATH)
agg_df = pd.read_csv(AGG_PATH)
summary = json.loads(Path(SUMMARY_PATH).read_text(encoding="utf-8"))

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Events", summary["total_events"])
m2.metric("Critical Quality Events", summary["critical_quality_events"])
m3.metric("Anomaly Events", summary["anomaly_events"])
m4.metric("Avg Latency", f"{summary['avg_latency_ms']:.0f} ms")

left, right = st.columns([1.15, 0.85])

with right:
    st.markdown("### Executive Summary")
    st.info(summary["executive_summary"])
    st.markdown("### Highest Risk Product/Source Pairs")
    st.dataframe(agg_df.head(10), use_container_width=True, hide_index=True)

with left:
    st.markdown("### Pipeline Quality Queue")
    queue = anomaly_df.sort_values(["anomaly_flag", "quality_issue_count", "latency_ms"], ascending=[False, False, False]).head(20)
    st.dataframe(
        queue[["event_id", "product", "source", "event_type", "quality_status", "anomaly_flag", "risk_score"]],
        use_container_width=True,
        hide_index=True
    )

st.markdown("### Data Quality & Anomaly Insights")
a, b = st.columns(2)

with a:
    status_counts = validated_df["quality_status"].value_counts()
    fig = plt.figure(figsize=(8, 4.5))
    plt.bar(status_counts.index, status_counts.values)
    plt.title("Quality Status Distribution")
    plt.ylabel("Event Count")
    st.pyplot(fig)

with b:
    fig2 = plt.figure(figsize=(8, 4.5))
    plt.hist(anomaly_df["latency_ms"], bins=30)
    plt.title("Latency Distribution")
    plt.xlabel("Latency (ms)")
    plt.ylabel("Event Count")
    st.pyplot(fig2)

st.markdown("### Event Inspector")
event_id = st.selectbox("Inspect event", anomaly_df["event_id"].tolist())
row = anomaly_df[anomaly_df["event_id"] == event_id].iloc[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Product", row["product"])
c2.metric("Source", row["source"])
c3.metric("Quality", row["quality_status"])
c4.metric("Anomaly", int(row["anomaly_flag"]))

st.dataframe(
    pd.DataFrame({
        "field": ["event_type", "value", "latency_ms", "payload_kb", "quality_issue_count", "risk_score"],
        "value": [row["event_type"], row["value"], row["latency_ms"], row["payload_kb"], row["quality_issue_count"], row["risk_score"]]
    }),
    use_container_width=True,
    hide_index=True
)

if METRICS_PATH.exists():
    st.markdown("### Pipeline Metrics")
    st.code(Path(METRICS_PATH).read_text(encoding="utf-8"))
