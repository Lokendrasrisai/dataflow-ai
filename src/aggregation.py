import pandas as pd

def aggregate_metrics(df: pd.DataFrame):
    agg = (
        df.groupby(["product", "source"])
        .agg(
            events=("event_id", "count"),
            avg_latency_ms=("latency_ms", "mean"),
            avg_value=("value", "mean"),
            failure_rate=("failed_event", "mean"),
            anomaly_rate=("anomaly_flag", "mean"),
            avg_quality_issues=("quality_issue_count", "mean"),
        )
        .reset_index()
        .sort_values(["anomaly_rate", "failure_rate", "avg_latency_ms"], ascending=False)
    )
    return agg
