# Machine Learning Engineering (`src/openclone/ml_engine/`)

- **`MLEngine` (`engine.py`):** Supports dataset ingestion, validation, standardization/preprocessing, algorithm selection, training, evaluation (MSE/RMSE/R²), hyperparameter optimization, experiment tracking, model registration, deployment, drift detection, and automated retraining.
- **Modular Adapters (`adapters.py`):** Built-in zero-dependency `PythonLinearAdapter` plus environment probes (`probe_available_frameworks()`) for `numpy`, `pandas`, `sklearn`, `torch`, `tensorflow`, `xgboost`, `mlflow`, and `optuna`.
