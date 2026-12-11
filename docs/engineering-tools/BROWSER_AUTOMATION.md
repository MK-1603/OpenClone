# Browser Automation & Runtime Visual Verification

OpenClone integrates browser inspection and automated E2E verification across two complementary toolchains without duplicating custom browser harnesses.

## Browser Engineering Tools

1. **Chrome DevTools MCP** (`tool-chrome-devtools-mcp`, Plugin `v1.10.1`, Apache-2.0):
   - Capabilities: Live DOM inspection, Core Web Vitals (`debug-optimize-lcp`), accessibility auditing (`a11y-debugging`), heap/memory leak analysis (`memory-leak-debugging`), cookie debugging.
   - Participation: **Browser Testing** and **Validation** workflow stages.
2. **Playwright CLI** (`tool-playwright-cli`, Skill-bound):
   - Capabilities: Cross-browser Playwright test execution, multi-viewport responsiveness checks, regression screenshots.
   - Install Command *(requires approval)*: `npm install -D @playwright/test && npx playwright install`

## Governance Rules

- Never probe or bypass anti-bot challenges, logins, or CAPTCHAs automatically.
- Capture real console errors, failing DOM assertions, and network status codes as verification evidence before claiming visual correctness.
