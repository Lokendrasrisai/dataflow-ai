import pandas as pd

def validate_events(df: pd.DataFrame):
    out = df.copy()

    out["missing_region"] = out["region"].isna().astype(int)
    out["missing_payload"] = out["payload_kb"].isna().astype(int)
    out["extreme_latency"] = (out["latency_ms"] > 1500).astype(int)
    out["extreme_value"] = (out["value"] > 800).astype(int)
    out["failed_event"] = (out["success_flag"] == 0).astype(int)

    out["quality_issue_count"] = (
        out["missing_region"] +
        out["missing_payload"] +
        out["extreme_latency"] +
        out["extreme_value"] +
        out["failed_event"]
    )

    out["quality_status"] = out["quality_issue_count"].apply(
        lambda x: "Healthy" if x == 0 else ("Warning" if x <= 2 else "Critical")
    )

    # simple remediation
    out["region"] = out["region"].fillna("Unknown")
    out["payload_kb"] = out["payload_kb"].fillna(out["payload_kb"].median())

    return out
