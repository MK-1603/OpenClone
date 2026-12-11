# Windows Installation — OpenClone 1.0.0

## Prerequisites
- Windows 10 or Windows 11 (x64)
- Python `>= 3.10` (verified on Python `3.15.0`) for source/editable installs

## Option 1: Standalone Executables (`release/windows/`)
- CLI: `openclone.exe --version` (`OpenClone 1.0.0`)
- Dedicated Desktop Terminal: `OpenClone-Terminal.exe`
- Portable Archive: `OpenClone-Portable-x64.zip`

## Option 2: Python Package Install
```powershell
pip install -e . --no-deps --no-build-isolation
openclone --version
openclone doctor
```

## User Data Locations
User configuration and logs are stored outside the installation directory:
- Config: `%APPDATA%\OpenClone` (override with `OPENCLONE_CONFIG_DIR`)
- Data/Logs: `%LOCALAPPDATA%\OpenClone` (override with `OPENCLONE_DATA_DIR`)
