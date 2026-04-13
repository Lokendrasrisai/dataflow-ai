from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
MODELS_DIR = PROJECT_ROOT / "models"

RAW_PATH = OUTPUTS_DIR / "raw_events.csv"
VALIDATED_PATH = OUTPUTS_DIR / "validated_events.csv"
ANOMALY_PATH = OUTPUTS_DIR / "anomaly_events.csv"
AGG_PATH = OUTPUTS_DIR / "aggregated_metrics.csv"
SUMMARY_PATH = OUTPUTS_DIR / "dataflow_summary.json"
METRICS_PATH = OUTPUTS_DIR / "pipeline_metrics.txt"

RANDOM_STATE = 42
N_EVENTS = 4000
