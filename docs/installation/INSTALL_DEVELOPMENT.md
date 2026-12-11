# Developer Installation (From Source)

## Prerequisites
- Python `>= 3.10`
- Git

## Steps (Windows PowerShell)
```powershell
git clone https://github.com/MK-1603/OpenClone.git
cd OpenClone
.\setup.ps1 -Development -Verify
```
Or manually:
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]" --no-build-isolation
.\.venv\Scripts\python.exe -m pytest tests/ -q
```
Copy `.env.example` to `.env` if you want local environment overrides. Never commit `.env`.
