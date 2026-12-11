# Windows Release Testing — OpenClone 1.0.0

- **Resource & Doctor Tests:** `tests/test_resource_management_1_0.py`
- **Installer & Upgrade Tests:** `tests/test_windows_installer_1_0.py`
- **ConPTY & Shell Tests:** `tests/test_conpty_shells_1_0.py`
- **Frozen Binary Verification:** Run `openclone.exe --version`, `openclone.exe install verify --json`, and `openclone.exe doctor` from an isolated temporary directory outside the repository.
