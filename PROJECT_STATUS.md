# Pulse Project Status

## Current release
Release 1.0

## Current development stage
Week 1 completed — ready for Week 2 (Database, duplicate detection and concurrency)

## Completed features
- Local project structure initialised in D:\pulse with Python 3.13 .venv and Git (private GitHub repo)
- Root .gitignore protecting .venv/, .env files, caches, and logs
- Synthetic HTML test fixture (tests/fixtures/sample_notices.html)
- Basic HTML extractor (engine/extractors/html_extractor.py) extracting 2 fictional notices cleanly while ignoring page noise
- Live HTTP source feasibility probe (engine/connectors/source_probe.py)
- Manual GitHub Actions workflow (.github/workflows/source_probe.yml) verified running while laptop is switched off
- Local vs. cloud feasibility verified: IBPS Official (HTTP 200) and SBI Careers (HTTP 200) are both accessible locally and from GitHub Actions
- Adopted Pulse v3.1 Intelligent Open-Web Discovery Amendment (GroqCloud + Tavily free-tier discovery alongside direct monitoring)

## Installed dependencies
- httpx
- beautifulsoup4

## Last successful execution
- 2026-12-31: GitHub Actions "Week 1 Source Feasibility Probe" succeeded (IBPS Official: HTTP 200, 221,201 chars; SBI Careers: HTTP 200, 384,640 chars)

## Tests completed
- Manual offline extraction test on tests/fixtures/sample_notices.html (2/2 notices extracted)
- Local and cloud accessibility probes for IBPS Official and SBI Careers (both ACCESSIBLE)
- Automated Pytest suite (T01–T04) planned for Week 2

## Current problems
- None (resolved earlier ModuleNotFoundError in Actions by saving requirements.txt and using python -m pip install)

## Architectural decisions
- Dual monitoring architecture: Direct monitoring (HTTPX/BeautifulSoup/RSS/API/pypdf, LLM-independent) + Intelligent Open-Web Discovery (GroqCloud + Tavily, starting Week 4)
- Confirmed IBPS Official and SBI Careers as viable Release 1.0 direct live HTML sources
- Supabase PostgreSQL (9-table core schema extended in Week 2 for discovery objectives, stored queries, source provenance/approval, verification status, AI summaries, and shared atomic API quota accounting), Psycopg 3, IPv4 session pooler, atomic SQL leases, single-transaction commits
- GroqCloud Free API (configurable model, initial `openai/gpt-oss-120b`, ZDR enabled where supported; conservative app caps: 75 req/day, 150,000 tokens/day)
- Tavily Free API (basic search mode; conservative app cap: 800 credits/month)
- Strict ₹0 service budget: persistent quota reservation, caching, 429 handling, graceful degradation, no auto-billing
- Privacy: generic search queries only; private eligibility matching remains in protected Python logic; zero personal profile/secret transmission to external AI/search APIs
- Telegram-first notifications and Healthchecks.io independent heartbeat (Week 3)
- Release 1.5 interactive layer: Groq-assisted NLU in Supabase Edge Functions with TypeScript deterministic rules as fast path/fallback

## Next development step
Start Release 1.0, Week 2, Step 1: Set up Supabase PostgreSQL (owner account, disabled public/anonymous sign-up, RLS) and design migrations incorporating the 9-table schema plus Open-Web Discovery & quota fields, Psycopg 3 session pooler connection, atomic SQL leases, transactions, and automated tests T01–T04.

## Actual time spent
~1.5 hours

## Current operating expenditure
₹0