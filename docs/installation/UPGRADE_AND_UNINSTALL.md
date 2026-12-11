# Upgrade and Uninstall

## Upgrading
- Run `OpenClone-Setup-3.0.1.exe` over an existing installation or run `openclone setup --repair`.
- User configuration (`%APPDATA%\OpenClone\`), logs/cache (`%LOCALAPPDATA%\OpenClone\`), credentials, and `<workspace>\.openclone\` are preserved across upgrades.

## Uninstalling
- Uninstall via **Windows Settings > Apps** or `unins000.exe`.
- Uninstallation removes application binaries (`OpenClone.exe`) and shortcuts while preserving user project workspaces.
