# Installing OpenClone on Windows

## Standard User Installation
1. Download `OpenClone-Setup-3.0.1.exe` from the release assets (and verify its SHA-256 checksum against `SHA256SUMS.txt`).
2. Run `OpenClone-Setup-3.0.1.exe`.
3. Choose **Install for me only** (`%LOCALAPPDATA%\Programs\OpenClone\`, no administrator privileges required) or optional system-wide (`C:\Program Files\OpenClone\`).
4. Keep **Add OpenClone to PATH** checked and complete the wizard.
5. Open a new PowerShell window and run:
   ```powershell
   openclone --version
   openclone
   ```
6. Complete first-time setup, configure any optional providers, and run `doctor` to verify health.

## Directory Separation
- **Binaries:** `%LOCALAPPDATA%\Programs\OpenClone\`
- **User Configuration:** `%APPDATA%\OpenClone\`
- **User Data / Logs / Cache:** `%LOCALAPPDATA%\OpenClone\`
- **Workspace State:** `<workspace>\.openclone\`
