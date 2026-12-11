# Validation Engine

`PreCommitValidationEngine.validate(profile=ValidationProfile.STANDARD)` supports `quick`, `standard`, `full`, `security`, and `release` profiles, combining sensitive-file checks, diff code review, `tools/scan_secrets.py --mode tracked`, and `tools/validate_repository.py`. Failed checks are never masked.
