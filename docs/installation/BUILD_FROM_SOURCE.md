# Building OpenClone from Source (Windows)

## Prerequisites
- Python `>= 3.10`
- PyInstaller (`python -m pip install pyinstaller`)
- Optional for `.exe` installer: Inno Setup 6 (`ISCC.exe`)

## Build Commands
```powershell
# Build standalone executable (dist\windows\OpenClone.exe)
.\packaging\windows\build.ps1 -Target Exe

# Build portable archive (dist\portable\OpenClone-Portable-3.0.1.zip)
.\packaging\windows\build.ps1 -Target Portable

# Build installer (dist\installer\OpenClone-Setup-3.0.1.exe)
.\packaging\windows\build.ps1 -Target Installer

# Run tests and build all targets + checksums
.\packaging\windows\build.ps1 -Target All -RunTests

# Clean generated build artifacts
.\packaging\windows\build.ps1 -Clean
```
