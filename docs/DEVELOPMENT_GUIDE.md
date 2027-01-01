# Enhanced Heuristics — Development Best Practices Guide

**Scope:** All **14** repositories under [`EnhancedHeuristics`](https://github.com/EnhancedHeuristics) (`.github`, `EnhancedHeuristics.ca`, `Eh`, `Eh-Ops`, `GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`, `Eh-synology`, `Eh-level`, `Eh-unifi`, `EyeEh`, `EyeEh-Android`, `EyeEh-deep`, `EyeEh-GovData`, and companion `.wiki` repos).

> **Hardening References:** See [`HARDENING_PLAYBOOK.md`](HARDENING_PLAYBOOK.md) (6-pillar security baseline) and [`LANGUAGE_STANDARDS.md`](LANGUAGE_STANDARDS.md) (per-stack static analysis, compiler hardening, and CI gates).

---

## 1. Universal Repository Invariants

1. **64-Character SHA-256 Git Object Format:**
   - Every repository and companion `.wiki` MUST use `hash_algorithm: sha256` (`Git >= 2.41`).
   - When creating any new org repository via GitHub API, pass `-f hash_algorithm=sha256` (immutable after creation).
   - Never force-push `main`; reusable workflow pins depend on immutable 64-character SHA-256 commit OIDs.
2. **BOM-Free UTF-8 & Unix LF (`\n`):**
   - Configure `git config core.autocrlf false` on Windows immediately after cloning.
   - Write JSON, YAML, scripts, Markdown, SVG, HTML, and CSS without a UTF-8 BOM (`0xEF 0xBB 0xBF`) and with LF line endings.
   - In Windows PowerShell 5.1, avoid `Set-Content -Encoding UTF8` (writes BOM); use `[IO.File]::WriteAllText($path, $text, (New-Object System.Text.UTF8Encoding $false))`.
3. **Zero Secrets, Zero PHI, Zero PII:**
   - Never commit API keys, Cloudflare tokens, D1 UUIDs, Android keystores, or real patient/clinic data.
   - Keep central shared credentials out of repositories; store local dev overrides in gitignored `.env` files with documented `.env.example` templates.
4. **Strict Org Segregation:**
   - Never introduce `TitanHold` URLs, `ops.titanhold.ca` webhooks, `security@titanhold.ca`, or `TitanHold/.github` reusable workflow refs into `EnhancedHeuristics` repositories.
   - Use `security@enhancedheuristics.ca` and pin reusable org workflows to `EnhancedHeuristics/.github`.
5. **Protected Title Compliance:**
   - Never refer to Andrew D. Paolucci with the legally protected title (`e`+`ngineer` or compound forms) anywhere in source comments, UI strings, docs, metadata, or commit messages.

---

## 2. Cryptographic Baseline (`>= P-384` & PQC Readiness)

Aligned with the Dec 30, 2026 USG/NIST post-quantum cryptographic transition guidance:

- **Target Algorithms:** FIPS 203 `ML-KEM` (hybrid `X25519MLKEM768` / `SecP384r1MLKEM1024`), FIPS 204 `ML-DSA` (`ML-DSA-87` / `ML-DSA-65`), and FIPS 205 `SLH-DSA`.
- **Acceptable Interim Bridges (through Dec 31, 2028):** `ECDSA` / `ECDH` `P-384` (`ES384`) and `P-521` (`ES512`), `RSA-3072` / `RSA-4096`.
- **Deprecated for New Use:** `< 384`-bit curves (`P-256` / `ES256`, standalone `X25519`, `Ed25519` for new signing designs; keep legacy verification only where required for backward compatibility).
- **TLS & Transport:** Enforce TLS 1.2 minimum (TLS 1.3 preferred), certificate hostname validation enabled by default (no silent `verify=False`), and explicit HTTP timeouts on every outbound request.

---

## 3. Regulated IT & Safety Guardrails (`Eh` Pillar)

- **Three-Mode Governance (`Eh`):**
  1. `READ_ONLY_AUDIT` — Zero writes; passive discovery and posture snapshots only.
  2. `USER_ASSIST_GATED` — Writes require explicit human approval, passkey assertion, and confirmation token.
  3. `AUTONOMOUS` — Strictly allowlisted low-risk remediations with append-only WORM audit logs and rollback checks.
- **Least-Privilege API Guards:**
  - `Eh-synology`: Default to read-only `(api, method)` allowlists; never enable write calls without explicit opt-in and mock-TLS test coverage.
  - `Eh-level`: Enforce `Tag-Gate` (`script-allow` / `script-block` / `pin` / `reinstall`), lockfiles for concurrent execution, and `ConfirmImpact = 'High'` on mutating cmdlets.
  - `Eh-unifi`: Separate viewer/read-only API keys from mutating keys; validate WebSocket/HMAC signatures and enforce shared per-console rate limiters.
- **Zero-PHI Boundary:** Edge adapters (`Eh`) redact patient/client identifiers before telemetry egress and run passive-only probes where medical IoT or printers are involved.

---

## 4. Per-Stack Standards & Verification Commands

### Rust (Zero-Crate `std` & Formal Verification — `GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`)
- Enforce `#![forbid(unsafe_code)]` at crate roots (`src/main.rs`), strict `[lints.rust]` / `[lints.clippy]` in `Cargo.toml`, and hardened `[profile.release]` (`overflow-checks = true`, `lto = true`, `codegen-units = 1`, `panic = "abort"`).
- Gate every PR on `cargo fmt --all -- --check`, `cargo clippy --offline --locked --all-targets -- -D warnings`, `cargo test --offline --locked`, and golden FCVS/conformance binary verification on both Linux and Windows.
- Keep zero external crates where practical; if external crates are ever introduced, enforce `cargo-deny` and `cargo-vet`.

### Lean 4 (Core Formal Proofs — `GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`)
- Pin `lean-toolchain` to Core Lean 4 (`v4.16.0`, zero Mathlib bloat) with `0 sorry` and zero unverified axioms.
- Build (`lake build`) and execute verification binaries (`lake exe hopper_verify` / `crucible_verify` / `flowmatic_verify`) plus DRT oracle parity checks in CI.

### Go (`Eh`)
- Format with `gofmt -w .` (CI fails on any diff).
- Run `go vet ./...`, `golangci-lint run`, `go test -race -count=1 ./...`, `govulncheck ./...`, and `gosec`.
- Build static release binaries with `CGO_ENABLED=0 -trimpath`.
- Run native sibling live mock tests from `Eh/` (`go test -count=1 -v ./services/edge/internal/adapters/...`) against sibling `../Eh-synology` and `../Eh-unifi`.
- Note: On Windows, cross-check Linux-only packages with `GOOS=linux go vet ./...`.

### TypeScript, Cloudflare Workers & Next.js (`Eh-Ops`, `EyeEh`, `Eh/apps/console`)
- Enable `strict: true`, `noUncheckedIndexedAccess: true`, `verbatimModuleSyntax: true`, and `noFallthroughCasesInSwitch: true` in `tsconfig.json`.
- Gate every PR on `bun run typecheck` (`tsc --noEmit`) and unit tests (`vitest run`).
- Keep `wrangler.jsonc` / `cloudflare.config.ts` bindings synchronized with TypeScript `Env` types.
- For D1 SQLite migrations, use sequential numbered files (`0001..latest`), lint with SQLite rules, verify clean-room replay in CI, and use `INSERT ... ON CONFLICT DO UPDATE` (never `INSERT OR REPLACE` on FTS5 tables).
- For Next.js (`Eh/apps/console`), build standalone outputs with strict CSP headers and run dependency audits.

### Python (`Eh-synology`, `Eh-unifi`, `Eh-level` tools, `EyeEh*` verifiers)
- Prefer zero external dependencies for CLI/verifier toolkits so they run cleanly with stdlib Python 3.11+.
- Where third-party dependencies are used, commit `uv.lock` and refresh with `uv lock --offline` after any `pyproject.toml` change; install with `uv sync --frozen`.
- Validate offline with each repo's checker (`validate_repo.py`, `verify_repo.py`, `verify-site.py`), `python -m unittest discover -v`, and `ruff check .` / `ruff format --check .` where configured.
- Run `python -O -m unittest` on pure-static site verifiers to ensure no runtime invariant depends on `assert`.

### PowerShell 5.1 & 7+ (`Eh-level`)
- Maintain dual compatibility across Windows PowerShell 5.1 and PowerShell 7.4+.
- Forbid PowerShell 7-only syntax (`&&`, `||`, `??`, ternary `?:`).
- Use `Set-StrictMode -Version Latest`, explicit BOM-free UTF-8 I/O, and `PSScriptAnalyzerSettings.psd1`.
- Normalize line breaks (`\s+`) when asserting against stderr messages in tests because Windows PowerShell 5.1 wraps console output at 80 columns.
- Always test offline via `powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools\Test-Repo.ps1`.

### POSIX `sh`, BusyBox `ash` & Bash (`Eh-synology`, `Eh-unifi`, `Eh`)
- Use `set -eu` for POSIX/BusyBox `ash` scripts (never Bashisms like `[[` or `pipefail` in `/bin/sh` scripts) and `set -euo pipefail` for Bash scripts.
- Lint every `.sh` file with `shellcheck` (`-s sh` for POSIX/BusyBox targets).

### Kotlin / Android (`EyeEh-Android`)
- Centralize dependencies in `gradle/libs.versions.toml` and maintain `gradle/verification-metadata.xml` SHA-256 checksums.
- Keep `isMinifyEnabled = true`, `isShrinkResources = true`, zero tracking/ad SDKs, and zero committed keystores.
- Gate PRs on Android Lint (`warningsAsErrors = true`), unit tests (Robolectric), Gradle dependency submission, and CodeQL (`java-kotlin`).

### Terraform & Containers (`Eh`, `Eh-unifi`)
- Run `terraform fmt -check -recursive` and `terraform init -backend=false && terraform validate`.
- Pin every base image in `Containerfile`, `Dockerfile`, and `compose.yaml` to a verified `@sha256:` digest (never floating `:latest` tags).
- Run containers as explicit non-root numeric UIDs with `no-new-privileges:true`, healthchecks, and read-only root filesystems where supported.
- Never reference legacy `ghcr.io/titanhold/*`; use `ghcr.io/enhancedheuristics/*`.

### Pure-Static HTML / CSS / JS (`EnhancedHeuristics.ca`, `EyeEh`, `EyeEh-deep`, `EyeEh-GovData`)
- Zero edge runtime code: forbid `_worker.js`, `wrangler.*`, and `functions/` inside pure-static Pages directories.
- Externalize all CSS (`assets/css/`) and JS (`assets/js/`). Zero inline `style="..."` attributes, zero inline event handlers (`on*`), zero executable inline `<script>` tags (JSON-LD `<script type="application/ld+json">` only).
- Enforce `default-src 'none'` / self-only CSP, `style-src-attr 'none'`, `script-src-attr 'none'`, and validate every HTML/JSON-LD/XML/`security.txt` artifact offline before merging.

---

## 5. Offline Mock-First Testing

- **No Live Hardware Required in CI:** Every adapter/toolkit ships a deterministic offline mock server (`Eh-synology` TLS mock, `Eh-unifi` local API mock, `Eh-level` offline API server) so every PR passes 100% hermetically without touching live clinic NAS/RMM/UniFi equipment.
- **Keep Lowercase Plugin Parity:** `Eh-synology`, `Eh-level`, and `Eh-unifi` enforce `^[a-z0-9]+(?:-[a-z0-9]+)*$` in `plugin.json["name"]` (`eh-synology`, `eh-level`, `eh-unifi`).

---

## 6. GitHub Actions Workflow Security

Every workflow under `.github/workflows/` MUST enforce:

1. **Full SHA Pinning:**
   - Third-party actions: 40-character SHA-1 commit hash with trailing version comment (e.g., `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7`).
   - `EnhancedHeuristics/.github/` reusable workflows: full **64-character SHA-256** commit hash.
2. **Credential Isolation:** Set `persist-credentials: false` on `actions/checkout@v7` (v7 is required for SHA-256 Git clones).
3. **Least-Privilege Permissions:** Default to `permissions: contents: read` at workflow level; elevate only on the specific job that needs `deployments: write` or `issues: write`.
4. **Bounded Execution:** Set `timeout-minutes` and `concurrency` groups on every workflow.
5. **Automated Workflow SAST (`zizmor`) & Security Scanning:** Run `zizmorcore/zizmor-action` (pinned by 40-char SHA, `advanced-security: false`, `annotations: true`, `online-audits: false`) in CI on every repository, keep CodeQL active on all public repositories, and keep `govulncheck` + `gosec` active on private Go repositories (`Eh`) where GitHub CodeQL is skipped.
6. **Immutable Releases & Repository Controls:** Enable **Immutable Releases**, squash-only merges (`allow_merge_commit=false`, `allow_rebase_merge=false`, `delete_branch_on_merge=true`), Dependabot vulnerability alerts, and (on public repos) Private Vulnerability Reporting, Secret Scanning + Push Protection, and `main` branch protection with linear history.
