# Quick Start — OpenClone 1.0.0

1. **Check Version & System Health:**
   ```powershell
   openclone --version
   openclone doctor
   openclone status
   ```
2. **Initialize User Configuration & Inspect Workspace:**
   ```powershell
   openclone setup
   openclone inspect --project .
   ```
3. **Discover Commands, Agents & Providers:**
   ```powershell
   openclone --help
   openclone agents list
   openclone providers list
   ```
4. **Launch Interactive Console or Desktop Terminal:**
   ```powershell
   openclone
   # Or launch the dedicated desktop terminal:
   openclone --desktop
   ```
