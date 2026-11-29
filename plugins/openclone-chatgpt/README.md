# OpenClone ChatGPT Integration Plugin & Custom GPT Action

This package allows OpenAI ChatGPT (via Custom GPT Actions, GPT Store, or Custom Actions) to directly interface with OpenClone's 32 canonical engineering capabilities, autonomous execution engine, and architecture intelligence.

---

## 1. Quick Setup in ChatGPT (Custom GPT)

1. Open **[ChatGPT](https://chatgpt.com/)** and navigate to **Explore GPTs** -> **Create a GPT** (or edit your existing Custom GPT).
2. Go to the **Configure** tab.
3. Set Name and Instructions:
   - **Name:** `OpenClone Universal Engineering`
   - **Description:** `Autonomous software engineering framework with architecture analysis, formal verification, and code quality intelligence.`
   - **Instructions:**
     ```markdown
     You are the OpenClone Engineering Specialist powered by OpenClone AISDF v2.0.0.
     You have access to 32 canonical software engineering capabilities via Actions:
     - Architecture design, system modeling, and domain classification.
     - Formal test verification and defect management.
     - Autonomous task execution and security governance.
     Always invoke the corresponding OpenClone capability to verify code, analyze architecture, and validate designs.
     ```
4. Scroll down to **Actions** and click **Create new action**.
5. In the **Schema** box, click **Import from URL** or paste the contents of `openapi.json` from this package.
6. Set the **Server URL** to your OpenClone REST Gateway URL (e.g., `https://your-domain.com` or local tunnel via ngrok `https://xxxx.ngrok-free.app`).
7. In **Authentication**, choose:
   - **None** (for local development or open gateways)
   - **API Key / Bearer** (set your `OPENCLONE_CHATGPT_TOKEN` if authentication is enabled).
8. Click **Save** / **Update**.

---

## 2. Capabilities Exposed to ChatGPT

The included `openapi.json` exports 32 production-grade engineering capabilities:
- `openclone_analyze_requirements`: Analyze functional and non-functional software requirements.
- `openclone_execute_task`: Dispatch autonomous development tasks to workforce specialists.
- `openclone_verify_test_execution`: Perform independent test verification and evidence hashing.
- `openclone_evaluate_technology`: Evaluate software frameworks, databases, and libraries.
- `openclone_security_audit`: Audit codebase against the 19-point SaaS security baseline.
- `openclone_design_architecture`: Model microservices, schemas, and API contracts.

---

## 3. Running the OpenClone REST Gateway Locally

To expose the REST Gateway for ChatGPT:

```bash
# Start OpenClone with REST gateway enabled
python -m src.openclone.integrations.rest --port 8000
```

For connecting to cloud ChatGPT from localhost, you can expose port 8000 using Cloudflare Tunnel or ngrok:
```bash
ngrok http 8000
```
Then paste the generated `https://xxxx.ngrok.app` as the server URL in your ChatGPT Action schema.
