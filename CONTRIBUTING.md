# Contributing to Enhanced Heuristics

Thank you for contributing to **Enhanced Heuristics** (`https://github.com/EnhancedHeuristics`).

## Core Invariants

1. **64-Character SHA-256 Git Object Format:** All repositories use Git 2.41+ SHA-256 object IDs.
2. **BOM-Free UTF-8 & Unix LF (`\n`):** Configure `git config core.autocrlf false` on Windows before editing.
3. **Zero Secrets & Zero PHI:** Never commit API tokens, database UUIDs, keystores, or real patient/client data.
4. **Offline Verification First:** Run each repository's offline validator (`tools/validate_repo.py`, `scripts/verify_repo.py`, or `scripts/verify-site.py`) and test suites before opening a pull request.
5. **Security Disclosures:** Follow [`SECURITY.md`](SECURITY.md) and report vulnerabilities privately via GitHub Security Advisories or `security@enhancedheuristics.ca`.

## Organization Guides

- [`docs/BRANDING_GUIDE.md`](docs/BRANDING_GUIDE.md) — Visual identity, naming taxonomy, color tokens, SVG marks, and attribution rules.
- [`docs/DEVELOPMENT_GUIDE.md`](docs/DEVELOPMENT_GUIDE.md) — Per-stack standards, PQC/`>= P-384` crypto baseline, zero-PHI guardrails, and workflow security.
- [`docs/DEPLOYMENT_GUIDE.md`](docs/DEPLOYMENT_GUIDE.md) — Domains, `.com` redirects, Cloudflare hardening, Pages staging, Workers/D1, and live verification.
