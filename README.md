<p align="center">
  <img
    src="assets/branding/openclone-logo.png"
    alt="OpenClone — Autonomous AI Software Engineering Framework"
    width="850"
  />
</p>

<p align="center">
  <a href="https://github.com/MK-1603/OpenClone/releases" title="Release Version 2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-38bdf8?style=flat&logo=github&logoColor=white" alt="Version 2.0.0" /></a>
  &nbsp;
  <a href="https://python.org"><img src="https://img.shields.io/badge/python-3.10%2B-10b981?style=flat&logo=python&logoColor=white" alt="Python 3.10+" /></a>
  &nbsp;
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6366f1?style=flat" alt="MIT License" /></a>
  &nbsp;
  <a href="tests/"><img src="https://img.shields.io/badge/tests-767%20passing%20%7C%200%20failed-059669?style=flat" alt="767 Passing Tests" /></a>
  &nbsp;
  <a href="security/"><img src="https://img.shields.io/badge/security-zero--trust%20governance-ef4444?style=flat" alt="Zero-Trust Governance" /></a>
  &nbsp;
  <a href="dist/openclone-universal-ai-suite.zip"><img src="https://img.shields.io/badge/universal%20plugin-all%20AI%20tools-8b5cf6?style=flat" alt="Universal AI Plugin" /></a>
</p>

<p align="center">
  <strong>Provider-Neutral · Zero-Trust Security · Deterministic Software Architecture · Anti-AI-Slop Governance</strong><br />
  <em>The Universal Engineering Standard for ChatGPT, Claude, Gemini, Antigravity, Codex, and Autonomous AI Agents.</em>
</p>

---

## 01. What is OpenClone?

**OpenClone** is the world's first open-source **Autonomous AI Software Development Framework (AISDF)**. 

Modern AI coding assistants (ChatGPT, Claude, Gemini, Cursor) are brilliant at generating code snippets, but they lack long-horizon memory, architectural awareness, verification discipline, and security governance. They hallucinate non-existent libraries, take destructive shortcuts, generate "AI-slop" (generic, unpolished designs), and leak credentials in log files.

OpenClone sits between **your high-level vision** and **any AI model or tool**, transforming generative AI from an unpredictable text-completer into a rigorous, production-grade engineering team.

---

## 02. The Core Problems OpenClone Solves

```
               WITHOUT OPENCLONE                               WITH OPENCLONE
 ┌───────────────────────────────────────────┐   ┌───────────────────────────────────────────┐
 │ ❌ Unstructured snippets and hallucinations│   │ ✅ Deterministic architecture & schema mapping
 │ ❌ Generic "AI-slop" templates & copy     │   │ ✅ Anti-slop finish gates & real browser QA│
 │ ❌ Accidental credential & secret leaks   │   │ ✅ In-flight multi-pass secret redaction  │
 │ ❌ Broken builds and phantom dependencies │   │ ✅ 767 automated regression & safety tests│
 │ ❌ Vendor lock-in to a single AI host     │   │ ✅ 100% provider-neutral multi-AI standard│
 └───────────────────────────────────────────┘   └───────────────────────────────────────────┘
```

1. **Eliminates AI Slop & Generic Design:** Enforces strict typography, real photographic stand-ins, one-system layout geometry, motion physics, and visual design standards at the caliber of Figma and Linear.
2. **Deterministic Architecture Governance:** LLMs can propose code, but deterministic policies, schema checks, and cryptographic digests decide what is permitted to execute or build.
3. **In-Flight Secret & Privacy Defense:** Every log line, argument, extra field, and exception traceback is continuously scrubbed in real-time, preventing API keys, AWS credentials, and tokens from leaking into agent traces.
4. **Autonomous Workforce Specialization:** Instead of one overloaded prompt trying to do everything, OpenClone orchestrates specialized engineering divisions (Requirements, Architecture, Security, Frontend, Backend, Database, QA, and Site Reliability).

---

## 03. The Idea-to-Product Engineering Workflow

OpenClone executes a proven, automated 8-stage lifecycle to turn an abstract prompt into a production-verified software system:

```mermaid
flowchart LR
    A["💡 1. Vision & Brief"] --> B["🔍 2. Requirements & Discovery"]
    B --> C["📐 3. System Architecture"]
    C --> D["🎨 4. Design Intelligence"]
    D --> E["⚡ 5. Autonomous Build"]
    E --> F["🛡️ 6. Security & Policy Audit"]
    F --> G["🧪 7. Test QA & Verification"]
    G --> H["🚀 8. Production Delivery"]
```

### Stage 1 — Idea Intake & Socratic Clarification
- You provide an idea or product goal in plain human language.
- OpenClone analyzes the problem space, resolves ambiguities, and establishes the project family (SaaS, Mobile, Developer Tool, E-Commerce, Distributed System).

### Stage 2 — Formal Requirements & Scope Isolation
- Translates vague ideas into concrete functional requirements, non-functional constraints, and acceptance criteria.
- Enforces strict boundaries to prevent scope creep or unnecessary dependency bloat.

### Stage 3 — System Design & Architecture
- Models microservice topology, data schemas, API contracts, caching layers, and asynchronous event pipelines before writing code.
- Establishes database decoupling and multi-tenant isolation policies.

### Stage 4 — Design Intelligence & Experience Engineering (DIEE)
- Produces clean, professional user experiences with real UI component primitives, accessible color contrasts, responsive breakpoints, and purposeful micro-interactions.
- Rejects generic AI aesthetics in favor of clean, modern craftsmanship.

### Stage 5 — Autonomous Specialist Execution
- Dispatches implementation tasks to dedicated worker roles (Frontend, Backend API, Database Migration, Security Hardening).
- Preserves context across asynchronous tasks and thread pools via contextual correlation tracking.

### Stage 6 — Zero-Trust Security & Compliance Audit
- Audits code against the 19-point SaaS security baseline: parameterization, Row-Level Security (RLS), SSRF defenses, authentication guardrails, and cryptographic audit hashing.

### Stage 7 — Independent Verification & Evidence Gates
- Verifies observable test outputs, coverage reports, and git diffs.
- No code is claimed complete without verifiable execution evidence.

### Stage 8 — Verified Delivery & Release Packaging
- Assembles complete, runnable deliverables ready for cloud deployment, Dockerization, or local execution.

---

## 04. Universal AI Tool Integration (One Plugin for All Assistants)

OpenClone does not force you into a proprietary editor or a single AI vendor. The framework publishes a single, universal redistributable plugin package:

<p align="center">
  📦 <strong>Global Universal Plugin Archive:</strong><br />
  <code>openclone-universal-ai-suite.zip</code>
</p>

This unified package natively integrates into:

### 1. OpenAI ChatGPT (Custom GPT Actions)
- **Interface:** OpenAPI 3.0 / Custom GPT Actions
- **How to Use:**
  1. In ChatGPT, open **Explore GPTs** -> **Create a GPT** -> **Configure**.
  2. Click **Create new action** and import the included `openapi.json`.
  3. ChatGPT instantly acquires all 32 canonical OpenClone engineering capabilities (architecture design, defect triage, security verification, code generation).

### 2. Claude Code & Anthropic Runtimes
- **Interface:** Model Context Protocol (MCP) & Native Plugin Manifest
- **How to Use:**
  Install the plugin package directly into your Claude environment:
  ```bash
  claude plugin add path/to/openclone-universal-ai-suite.zip
  ```
  Claude Code immediately loads all specialist skills, verification gates, and MCP tools.

### 3. Google Gemini & Antigravity IDE
- **Interface:** Native Antigravity Plugin Engine
- **How to Use:**
  Load the universal plugin via the plugin manager:
  ```bash
  agy plugin install path/to/openclone-universal-ai-suite.zip
  ```
  Antigravity activates all 16 specialist engineering agents, security governance rules, and background MCP bridges.

### 4. OpenAI Codex & Autonomous Agent Platforms
- **Interface:** Agent Plugin Protocol
- **How to Use:**
  ```bash
  codex plugin install path/to/openclone-universal-ai-suite.zip
  ```
  The agent runtime reads the embedded manifests and activates full engineering lifecycle governance.

### 5. Z.ai, LibreChat, and Open WebUI
- **Interface:** Function Calling & REST Bridge
- Import the bundled `openapi.json` into the Tool or Function Calling settings to route execution through OpenClone's high-speed gateway.

---

## 05. Production Security & Data Protection Guarantees

OpenClone is built for enterprise and sensitive codebases where data privacy and deterministic safety are non-negotiable:

- **Automated In-Flight Secret Redaction:** Multi-pass regex scrubbing monitors messages, formatting arguments, extra metadata, and tracebacks before any text reaches an output sink or log file.
- **Zero-Traceback Leakage:** Formatted exception tracebacks are scrubbed at the formatter layer, guaranteeing that variables containing API keys or tokens are neutralized before storage.
- **Safe Public Serialization:** Public responses strictly expose sanitized allowlisted fields (`error`, `code`, `category`, `message`, `correlation_id`, `request_id`). Internal paths, stack frames, and sensitive diagnostics are quarantined.
- **Context Isolation:** Concurrent requests never share execution context; token-based lifecycle resets prevent cross-task leakage in asynchronous and multithreaded environments.

---

## 06. Verification & Quality Metrics

- **Automated Test Baseline:** 767 / 767 passing automated tests across 72 test suites with 0 failures.
- **Repository Integrity:** `tools/validate_repository.py` passes with 0 errors and 0 warnings across all 56 capability engines, 31 domains, and schemas.
- **Zero External Dependencies for Core:** Platform error management, context propagation, and secret redaction run strictly on Python standard library modules.

---

## 07. Community & License

OpenClone is open-source software licensed under the **[MIT License](LICENSE)**.  
Copyright (c) 2026 OpenClone Contributors.
