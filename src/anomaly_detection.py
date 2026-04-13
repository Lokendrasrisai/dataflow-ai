import pandas as pd
from sklearn.ensemble import IsolationForest

FEATURES = ["value", "latency_ms", "payload_kb", "quality_issue_count", "success_flag"]

def detect_anomalies(df: pd.DataFrame):
    out = df.copy()
    model = IsolationForest(contamination=0.05, random_state=42)
    preds = model.fit_predict(out[FEATURES])
    out["anomaly_flag"] = (preds == -1).astype(int)
    out["risk_score"] = (
        0.30 * (out["latency_ms"] / max(out["latency_ms"].max(), 1)) +
        0.20 * (out["value"] / max(out["value"].max(), 1)) +
        0.20 * (out["payload_kb"] / max(out["payload_kb"].max(), 1)) +
        0.20 * (out["quality_issue_count"] / max(out["quality_issue_count"].max(), 1)) +
        0.10 * (1 - out["success_flag"])
    )
    return out
