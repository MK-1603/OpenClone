# Installing OpenClone 1.0.0

## System Requirements
- **Operating System:** Windows 10/11 (x64), macOS, or Linux
- **Python:** Minimum `>= 3.10` (verified on Python `3.15.0` on Windows 11 x64)
- **Runtime Dependencies:** None required in `pyproject.toml` (`dependencies = []`); optional extras available for `dev` (`jsonschema`, `pytest`) and `documents` (`pypdf`, `python-docx`, `openpyxl`).

## Method 1: Python Package Install (Recommended for Developers)
```powershell
pip install -e . --no-deps --no-build-isolation
```
Verify:
```powershell
openclone --version
# Expected: OpenClone 1.0.0
```

## Method 2: Standalone Windows Executables
From `release/windows/`:
- **CLI Executable:** `openclone.exe`
- **Dedicated Desktop Terminal:** `OpenClone-Terminal.exe`
- **Portable Archive:** `OpenClone-Portable-x64.zip`

## Method 3: Windows Setup Script
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\setup.ps1
```
