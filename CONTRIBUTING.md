# Contributing to Enhanced Heuristics

Thank you for contributing to **Enhanced Heuristics** (`https://github.com/EnhancedHeuristics`).

## Core Invariants

1. **64-Character SHA-256 Git Object Format:** All repositories use Git 2.41+ SHA-256 object IDs.
2. **BOM-Free UTF-8 & Unix LF (`\n`):** Configure `git config core.autocrlf false` on Windows before editing.
3. **Zero Secrets & Zero PHI:** Never commit API tokens, database UUIDs, keystores, or real patient/client data.
4. **Offline Verification First:** Run each repository's offline validator (`tools/validate_repo.py`, `scripts/verify_repo.py`, or `scripts/verify-site.py`) and test suites before opening a pull request.
5. **Security Disclosures:** Follow [`SECURITY.md`](SECURITY.md) and report vulnerabilities privately via GitHub Security Advisories or `security@enhancedheuristics.ca`.

## Organization Guides

- [`docs/HARDENING_PLAYBOOK.md`](docs/HARDENING_PLAYBOOK.md) — 6-pillar security baseline: PQC/`>= P-384`, high-assurance Rust & Lean 4, strict-CSP static web, multi-language SAST, Git SHA-256/`zizmor`/governance, and sovereign portability.
- [`docs/LANGUAGE_STANDARDS.md`](docs/LANGUAGE_STANDARDS.md) — Per-language linting, compiler hardening, sanitizer, and CI gate specifications across all 14 repositories.
- [`docs/BRANDING_GUIDE.md`](docs/BRANDING_GUIDE.md) — Visual identity, naming taxonomy, color tokens, SVG marks, and attribution rules.
- [`docs/DEVELOPMENT_GUIDE.md`](docs/DEVELOPMENT_GUIDE.md) — Universal invariants, zero-PHI guardrails, offline mock-first testing, and workflow security.
- [`docs/DEPLOYMENT_GUIDE.md`](docs/DEPLOYMENT_GUIDE.md) — Domains, `.com` redirects, Cloudflare hardening, Pages staging, Workers/D1, and live verification.
- [`workflow-templates/`](workflow-templates/) — SHA-pinned, `zizmor`-hardened starter GitHub Actions CI templates.
