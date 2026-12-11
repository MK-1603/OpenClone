# Executable Build Guide

Build `dist/OpenClone.exe`, `dist/README-INSTALLATION.md`, and `dist/OpenClone-Portable.zip`:
```powershell
python tools/build_executable.py
```
Requires `pyinstaller` and bundles `openclone/__main__.py`, all `src.openclone.*` submodules, and `VERSION`.
