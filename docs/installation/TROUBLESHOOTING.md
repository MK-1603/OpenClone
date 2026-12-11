# Installation & Packaging Troubleshooting

- **`openclone` points to an older installed copy in PowerShell:** Run `python -m pip install -e . --no-deps --no-build-isolation` from the repo root, or ensure `%LOCALAPPDATA%\Programs\OpenClone\` precedes older shims in `PATH`.
- **Inno Setup `ISCC.exe` not found:** Install Inno Setup 6 (`choco install innosetup` or https://jrsoftware.org/isinfo.php) to compile `OpenClone-Setup-3.0.1.exe`.
- **Optional provider warnings in `doctor`:** Missing API keys or `gh` CLI only emit `WARN` and do not block `OpenClone.exe`.
