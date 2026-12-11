# Data Engineering (`src/openclone/data_engineering/engine.py`)

`DataEngineeringEngine` decouples pipelines from any single database using `DataStorageAdapter` (`InMemoryDataAdapter`, `JSONLDataAdapter`):
- `ingest()` — writes raw datasets and records lineage.
- `validate_quality()` — checks completeness, required fields, and uniqueness.
- `run_etl()` — transforms source datasets, enforces quality gates, writes curated targets, and logs lineage.
- `run_micro_batch_stream()` — processes micro-batch event streams.
