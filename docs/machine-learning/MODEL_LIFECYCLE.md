# Model Lifecycle (`src/openclone/ml_engine/` & `src/openclone/mlops/`)

1. **Ingest & Validate** (`MLEngine.ingest_dataset`, `validate_dataset`)
2. **Preprocess & Tune** (`preprocess_and_engineer_features`, `optimize_hyperparameters`)
3. **Train & Register** (`MLOpsEngine.run_training_pipeline` -> `ModelRegistry` `STAGING` -> `PRODUCTION`)
4. **Serve & Monitor** (`serve_predict`, `detect_drift`)
5. **Retrain** (`monitor_and_retrain` increments model version on drift detection)
