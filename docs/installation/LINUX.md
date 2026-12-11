# Linux Installation — OpenClone 1.0.0

## Prerequisites
- Python `>= 3.10`
- Git (for source checkout or editable installation)

## Install & Verify
```bash
pip install -e . --no-deps --no-build-isolation
openclone --version
openclone doctor
```

## User Data Locations
- Config: `~/.openclone` (or `$OPENCLONE_CONFIG_DIR`)
- Data/Logs: `~/.local/share/openclone` (or `$OPENCLONE_DATA_DIR`)
