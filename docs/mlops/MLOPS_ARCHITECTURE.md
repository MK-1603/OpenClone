# MLOps Architecture (`src/openclone/mlops/engine.py`)

- **`ModelRegistry`:** Versioned artifact store tracking `STAGING`, `PRODUCTION`, and `ARCHIVED` stages.
- **`MLOpsEngine`:** Coordinates `run_training_pipeline()` (with reproducibility manifest), `serve_predict()`, and `monitor_and_retrain()` (drift detection + automated retraining).
