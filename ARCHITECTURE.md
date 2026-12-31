# PULSE — Architecture Overview

**Specification Baseline:** Pulse v3.1 Consolidated + Intelligent Open-Web Discovery Amendment
**Budget Target:** ₹0/month (strictly free-tier services, no automatic billing or overages)
**Scope:** Single-user, owner-only personal monitoring and discovery assistant

## 1. Core Design Principle
The user specifies **what** they want to monitor or discover; Pulse determines **where** to check, **what** to evaluate, and **when** to notify—combining reliable direct monitoring of known official sites with intelligent open-web discovery for unknown sources and arbitrary topics.

## 2. System Components
1. **Background Monitoring & Discovery Engine (Python + GitHub Actions)**
   - **Direct Monitoring (LLM-independent):** `httpx`, `beautifulsoup4`, `feedparser`, `pypdf` (optional `pdfplumber`), and public APIs for known official portals (e.g., IBPS, SBI) and approved sources. Continues functioning even if AI/search APIs are unavailable.
   - **Intelligent Open-Web Discovery (Week 4+):** Uses **GroqCloud** (initial configurable model: `openai/gpt-oss-120b`) for query generation, structured rule extraction, relevance evaluation, and summarisation, paired with **Tavily Search API** (basic mode) for open-web search and candidate source discovery.
   - **Private Eligibility Engine:** Deterministic Python rules run against the protected profile; full personal profiles are never sent to external AI or search providers.
2. **Persistent Database & Concurrency (Supabase PostgreSQL + Psycopg 3)**
   - Connected via Supabase's IPv4-compatible **session pooler** for local Windows Python and GitHub Actions.
   - **9-table core design** (`user_profiles`, `trackers`, `sources`, `tracker_sources`, `items`, `item_versions`, `monitoring_runs`, `notifications`, `system_logs`) extended with JSONB/typed columns for discovery objectives, stored search queries, source provenance/approval, verification status, AI summaries, and API quota/usage tracking (any dedicated quota table requires explicit justification before adding).
   - **Transactional safety:** Item writes, revisions, pending notifications, and checkpoints commit inside a single PostgreSQL transaction before external Telegram delivery.
   - **Atomic SQL leases:** `lease_owner`, `lease_expires_at`, and `lease_version` prevent concurrent scheduled and manual runs from colliding.
3. **Interactive Backend & Frontend (Release 1.5 — Supabase Auth/Edge Functions + React/TypeScript PWA)**
   - Single owner account with public registration and anonymous sign-in disabled; Row Level Security (RLS) enforced from Week 2.
   - Supabase Edge Functions (Deno/TypeScript) handle fast interactive requests, deterministic rule-based commands (`Fuse.js`, `chrono-node` fallback), Groq-assisted natural language understanding (Release 1.5), manual `workflow_dispatch` triggers, and validated Telegram webhooks.
   - Three-screen React + TypeScript PWA hosted on Cloudflare Pages (no FastAPI, Redis, Celery, Kubernetes, or Web Push in initial releases).
4. **Delivery & Independent Reliability**
   - **Telegram Bot API:** Primary mobile/desktop delivery (static verified chat ID in Release 1.0; 5-minute pairing and idempotent `callback_actions` buttons in Release 1.5).
   - **Healthchecks.io:** Independent external heartbeat (4-hour schedule, 2-hour grace period) with email alerts to detect silent scheduler failures.

## 3. Quota, Privacy & Security Guardrails
- **Application-level free-tier caps (configurable):** Max 75 Groq requests/day, 150,000 Groq tokens/day, and 800 Tavily credits/month, with persistent atomic quota accounting, query caching, duplicate query prevention, HTTP 429 handling, and graceful suspension before overage.
- **Groq ZDR & Data Minimisation:** Enable Groq Zero Data Retention where supported; send only minimised, sanitised public/generic queries; never leak credentials or personal profiles to logs, Git, or external APIs.
- **Untrusted Web Data & Source Approval:** All webpages, PDFs, and search snippets are treated as untrusted data. Candidate sources discovered via Tavily require explicit user approval before becoming permanently monitored sources. Scanned/unreadable PDFs (<50 meaningful chars or mixed image pages) route to manual review rather than silent rejection.

## 4. Staged Delivery Roadmap
- **Release 1.0 (Weeks 1–5+):** Direct recruitment monitoring (IBPS, SBI) + PostgreSQL concurrency/leases (Week 2) + Cloud scheduling, Telegram & Healthchecks.io (Week 3) + Groq & Tavily open-web discovery and private eligibility matching (Week 4) + PDF handling, missed-run recovery, and Week 5 checkpoint.
- **Release 1.5:** Auth hardening, TypeScript/Groq Edge Functions, interactive Telegram pairing/buttons, 3-screen React PWA, and API usage/discovered-source visibility.
- **Release 2.0:** Multi-domain expansion, advanced query refinement, evaluation scorecard (raw counts, Precision, Recall, F2), and sanitised portfolio release.