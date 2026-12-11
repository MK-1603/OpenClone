# macOS Installation — OpenClone 1.0.0

## Prerequisites
- macOS with Python `>= 3.10`
- Git

## Install & Verify
```bash
pip install -e . --no-deps --no-build-isolation
openclone --version
openclone doctor
```

## User Data Locations
- Config: `~/.openclone` (or `$OPENCLONE_CONFIG_DIR`)
- Data/Logs: `~/.local/share/openclone` (or `$OPENCLONE_DATA_DIR`)
