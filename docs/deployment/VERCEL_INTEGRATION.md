# Vercel Integration

`VercelAdapter` (`src/openclone/deploy/providers.py`) detects framework/build config, discovers projects via `VERCEL_TOKEN`, and gates production deployment behind `--approved`.
