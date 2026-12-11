# AI Provider Troubleshooting

- `NOT_CONFIGURED`: Set the provider's env var or run `openclone ai setup <provider>`.
- `AUTH_FAILED`: Verify key validity and permissions (`HTTP 401/403`).
- `RATE_LIMITED`: Retry after backoff (`HTTP 429`).
- `UNAVAILABLE`: Check network/endpoint/region (`DASHSCOPE_REGION` for Qwen).
