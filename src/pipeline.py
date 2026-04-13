from src.config import OUTPUTS_DIR, MODELS_DIR, RAW_PATH, VALIDATED_PATH, ANOMALY_PATH, AGG_PATH, SUMMARY_PATH, METRICS_PATH
from src.utils import ensure_dirs, save_json
from src.data_generation import generate_raw_events
from src.validation import validate_events
from src.anomaly_detection import detect_anomalies
from src.aggregation import aggregate_metrics

def main():
    ensure_dirs([OUTPUTS_DIR, MODELS_DIR])

    print("Step 1/5: Generating raw events...")
    raw_df = generate_raw_events()
    raw_df.to_csv(RAW_PATH, index=False)

    print("Step 2/5: Running validation and quality checks...")
    valid_df = validate_events(raw_df)
    valid_df.to_csv(VALIDATED_PATH, index=False)

    print("Step 3/5: Detecting anomalous events...")
    anomaly_df = detect_anomalies(valid_df)
    anomaly_df.to_csv(ANOMALY_PATH, index=False)

    print("Step 4/5: Aggregating operational metrics...")
    agg_df = aggregate_metrics(anomaly_df)
    agg_df.to_csv(AGG_PATH, index=False)

    print("Step 5/5: Building summary...")
    summary = {
        "total_events": int(len(anomaly_df)),
        "critical_quality_events": int((anomaly_df["quality_status"] == "Critical").sum()),
        "anomaly_events": int(anomaly_df["anomaly_flag"].sum()),
        "avg_latency_ms": round(float(anomaly_df["latency_ms"].mean()), 2),
        "executive_summary": "DataFlow AI simulated an end-to-end data pipeline, identified quality issues and anomalies, and transformed raw events into analytics-ready operational insights."
    }
    save_json(SUMMARY_PATH, summary)

    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        f.write(f"Total Events: {summary['total_events']}\n")
        f.write(f"Critical Quality Events: {summary['critical_quality_events']}\n")
        f.write(f"Anomaly Events: {summary['anomaly_events']}\n")
        f.write(f"Average Latency (ms): {summary['avg_latency_ms']:.2f}\n")

    print(f"Saved raw events to: {RAW_PATH}")
    print(f"Saved validated events to: {VALIDATED_PATH}")
    print(f"Saved anomaly events to: {ANOMALY_PATH}")
    print(f"Saved aggregated metrics to: {AGG_PATH}")
    print(f"Saved summary to: {SUMMARY_PATH}")
    print(f"Saved metrics to: {METRICS_PATH}")

if __name__ == "__main__":
    main()
