# AI Provider Architecture

Centralized multi-provider layer in `src/openclone/ai/`:
- `AIProviderRegistry` & `ProviderAdapter` (`OpenAIAdapter`, `AnthropicAdapter`, `GeminiAdapter`, `KimiAdapter`, `QwenAdapter`)
- `ProviderCredentialManager` (env vars + OS keyring + session memory; never writes plaintext secrets to config)
- `ProviderHealthChecker`, `ModelRegistry`, `ModelDiscoveryService`, `ModelRouter`
- `AIExecutionEngine`, `AIUsageTracker`, `AIExecutionHistory`
- `BrowserLauncher` (`open chatgpt|claude|gemini|kimi|qwen|ai`)
- `MultiModelResearchOrchestrator` & `WebResearchTool`
