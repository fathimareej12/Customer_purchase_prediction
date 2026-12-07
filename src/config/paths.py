from pathlib import Path

PROJECT_PATH=Path(__file__).resolve().parent.parent.parent

DATA_PATH=PROJECT_PATH/'Data'/'Raw Data'

ARTIFACTS_PATH=PROJECT_PATH/'artifacts'

REPORTS_PATH=PROJECT_PATH/'reports'

CHART_PATH=ARTIFACTS_PATH/'charts'

MODEL_PATH=ARTIFACTS_PATH/'models'