# Troubleshooting Guide (v1.0.0)

## `openclone` command not found
- Ensure Python Scripts directory is on `PATH`, or invoke `python -m openclone --version`.
- For standalone usage, run `release/windows/openclone.exe` directly.

## `openclone doctor` reports `WARN` for AI Providers / Database / Deployment
- These integrations are **optional**. Connect only the providers you need (`openclone openai connect`, `openclone github connect`, etc.).

## `PySide6` missing on Python 3.15
- `OpenClone-Terminal.exe` uses Python 3.15's built-in `tkinter`/`ttk` stack so no external GUI wheel is required.

## `OpenClone-Setup-x64.exe` not generated locally
- Compiling the setup installer requires Inno Setup 6 (`ISCC.exe`). Standalone executables (`openclone.exe`, `OpenClone-Terminal.exe`) and `OpenClone-Portable-x64.zip` build without `ISCC.exe`.
