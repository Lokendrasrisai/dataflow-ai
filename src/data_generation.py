import numpy as np
import pandas as pd
from src.config import RANDOM_STATE, N_EVENTS

rng = np.random.default_rng(RANDOM_STATE)

SOURCES = ["web", "mobile", "api", "partner", "internal_batch"]
REGIONS = ["NA", "EU", "APAC", "LATAM"]
PRODUCTS = ["analytics", "workflow", "security", "platform", "geoai"]
EVENT_TYPES = ["click", "purchase", "login", "export", "sync", "error"]

def generate_raw_events():
    rows = []
    for i in range(1, N_EVENTS + 1):
        source = rng.choice(SOURCES)
        region = rng.choice(REGIONS)
        product = rng.choice(PRODUCTS)
        event_type = rng.choice(EVENT_TYPES, p=[0.30, 0.12, 0.18, 0.10, 0.20, 0.10])

        value = float(np.clip(rng.normal({"click": 4, "purchase": 120, "login": 2, "export": 12, "sync": 8, "error": 1}[event_type], 25), 0, 1200))
        latency_ms = float(np.clip(rng.normal({"web": 210, "mobile": 260, "api": 180, "partner": 340, "internal_batch": 420}[source], 110), 10, 5000))
        payload_kb = float(np.clip(rng.normal({"click": 3, "purchase": 12, "login": 4, "export": 26, "sync": 18, "error": 2}[event_type], 7), 0.1, 500))
        success_flag = int(rng.random() > {"error": 0.62, "sync": 0.08, "export": 0.05}.get(event_type, 0.02))

        # inject some dirty data patterns
        if rng.random() < 0.03:
            payload_kb = np.nan
        if rng.random() < 0.02:
            region = None
        if rng.random() < 0.02:
            latency_ms *= 6
        if rng.random() < 0.015:
            value *= 8

        rows.append({
            "event_id": f"EVT-{i:06d}",
            "source": source,
            "region": region,
            "product": product,
            "event_type": event_type,
            "value": round(float(value), 2),
            "latency_ms": round(float(latency_ms), 2),
            "payload_kb": None if pd.isna(payload_kb) else round(float(payload_kb), 2),
            "success_flag": success_flag
        })

    return pd.DataFrame(rows)
