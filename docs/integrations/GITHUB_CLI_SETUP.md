# GitHub CLI (`gh`) Setup

OpenClone requires the official GitHub CLI (`gh`) for GitHub authentication and repository operations.

## Windows Installation
```powershell
winget install --id GitHub.cli
```
Or download the official MSI installer from `https://cli.github.com/`.

## Verify Installation
```powershell
gh --version
openclone github status
```

If `gh` is missing, `openclone github connect` reports `NOT_INSTALLED` with installation instructions.
