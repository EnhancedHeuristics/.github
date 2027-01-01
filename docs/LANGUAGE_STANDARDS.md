# Enhanced Heuristics — Multi-Language & CI Hardening Standards

> **Scope:** Authoritative per-language linting, compiler hardening, sanitizer, cryptographic, and CI verification baselines across all **14** [`EnhancedHeuristics`](https://github.com/EnhancedHeuristics) repositories.
> **Companion Playbook:** [`HARDENING_PLAYBOOK.md`](HARDENING_PLAYBOOK.md) · [`DEVELOPMENT_GUIDE.md`](DEVELOPMENT_GUIDE.md)

---

## 1. Universal Baseline (Every Repository)

| Invariant | Standard | Enforcement |
| --- | --- | --- |
| **Git Object Format** | SHA-256 (`hash_algorithm = sha256`, 64-char OIDs) | Immutable at repo creation; verified in validators |
| **Encoding & Line Endings** | BOM-free UTF-8, Unix LF (`\n`), `core.autocrlf = false` | Offline repo validators + CI BOM/LF checks |
| **Secrets & PHI** | Zero committed credentials, keystores, D1 UUIDs, or PHI/PII | Secret scanning + push protection + offline hygiene scanners |
| **Org Segregation** | `EnhancedHeuristics` identities only (`security@enhancedheuristics.ca`, `EnhancedHeuristics/.github`) | Repo validators + `.github` Org Config CI |
| **Cryptography** | PQC target (`ML-KEM`/`ML-DSA`/`SLH-DSA`), `>= P-384` interim floor, TLS 1.2+ (1.3 preferred) | Runtime verifiers + unit tests + DNSSEC posture classification |

---

## 2. Rust (Zero-Crate `std` & High-Assurance CLIs / MCP Servers)

*Applies to: `GraceHopper/hopper-rs`, `Eh-Crucible/crucible-rs`, `Eh-FlowMatic/flowmatic-rs`.*

- **Crate Root:** Place `#![forbid(unsafe_code)]` at the top of `src/main.rs` (and `src/lib.rs` if present).
- **`Cargo.toml` Lints:**
  ```toml
  [lints.rust]
  unsafe_code = "forbid"
  unsafe_op_in_unsafe_fn = "deny"
  unused_must_use = "deny"

  [lints.clippy]
  undocumented_unsafe_blocks = "deny"
  multiple_unsafe_ops_per_block = "deny"
  ptr_as_ptr = "deny"
  borrow_as_ptr = "deny"
  ```
- **Hardened Release Profile:**
  ```toml
  [profile.release]
  opt-level = 3
  lto = true
  codegen-units = 1
  panic = "abort"
  overflow-checks = true
  strip = "symbols"
  ```
- **Arithmetic & Parsing:** Use explicit `.checked_*`, `.saturating_*`, or `.wrapping_*` operations; never depend on silent release-mode integer wraparound. Enforce bounded recursion/fuel limits and strict input size caps on JSON-RPC / MCP stdio parsers.
- **Required CI Gates (Linux + Windows):**
  1. `cargo fmt --all -- --check`
  2. `cargo clippy --offline --locked --all-targets -- -D warnings`
  3. `cargo test --offline --locked`
  4. `cargo build --release --offline --locked` followed by golden vector / FCVS conformance binary checks.
- **Supply Chain (When External Crates Are Added):** Prefer zero external crates (`[dependencies]` empty). If any external crate is ever added, enforce `cargo-deny` (`deny.toml`) and `cargo-vet` (`supply-chain/config.toml`). If `unsafe` is ever required in a specialized driver, gate with Miri Tree Borrows (`MIRIFLAGS="-Zmiri-tree-borrows"`) and Kani.

---

## 3. Lean 4 (Core Formal Verification)

*Applies to: `GraceHopper/lean`, `Eh-Crucible/lean`, `Eh-FlowMatic/lean`.*

- **Zero-Mathlib Core Discipline:** Keep proof suites grounded in Core Lean 4 (`lean-toolchain` pinned, e.g., `leanprover/lean4:v4.16.0`) so builds finish in seconds with zero bloated external proof libraries.
- **Zero `sorry` & Zero Custom Axioms:** Every theorem must kernel-check cleanly (`lake build`) with zero `sorry` placeholders and zero unverified axioms.
- **Executable Oracle Parity:** Compile and run the verification executable (`lake exe hopper_verify` / `crucible_verify` / `flowmatic_verify`) in CI and cross-check Rust outputs against Lean 4 DRT oracles (`run_lean_rust_drt.py --check-lean-oracle`).

---

## 4. Go (`Eh` Control Plane & Edge Daemon)

*Applies to: `Eh/services/core`, `Eh/services/edge`.*

- **Formatting & Static Analysis:** `gofmt -l` (zero diffs), `go vet ./...` (`GOOS=linux go vet ./...` on Windows), SHA-256-verified `golangci-lint` (`config verify` + `run`), `govulncheck ./...`, and `gosec -severity medium -confidence high ./...`.
- **Testing & Race Safety:** `go test -race -count=1 ./...` plus native live-TLS sibling mock tests (`./services/edge/internal/adapters/...`) and live PostgreSQL 16 TLS 1.3 / SCRAM-SHA-256 integration tests.
- **Static Release Binaries:** `CGO_ENABLED=0 go build -trimpath -buildvcs=false` for both `linux/amd64` and `linux/arm64`.
- **Cryptography:** Enforce `P-384` / `P-521` (`ES384`/`ES512`) via `strictP384` policy for new credentials, mTLS TLS 1.3 between `eh-edge` and `eh-core`, and strict duplicate-key JSON rejection on JWT headers/claims.

---

## 5. TypeScript, Cloudflare Workers, D1 & Next.js

*Applies to: `Eh-Ops`, `EyeEh`, `Eh/apps/console`.*

- **Compiler Strictness (`tsconfig.json`):**
  - Require `"strict": true` and `"noEmit": true`; add `"noUncheckedIndexedAccess": true` and `"noFallthroughCasesInSwitch": true` across Worker/library projects.
- **Supply Chain & Dependency Hygiene:**
  - Install with `npm ci --ignore-scripts` (with explicit `allowScripts` only where required by native Worker runtimes like `workerd`/`esbuild`), and gate CI on `npm audit --audit-level=moderate`.
- **Cloudflare Workers & D1:**
  - Keep `compatibility_date` current, keep `workers_dev: false` and `preview_urls: false` on production Workers, and set `observability.enabled` + `observability.traces.enabled` appropriately (except where intentionally disabled for strict zero-PII anonymous intake such as `eyeeh-breach-intake`).
  - Use sequential numbered D1 migrations (`0001..latest`) with `INSERT ... ON CONFLICT DO UPDATE` (never `INSERT OR REPLACE` on FTS5 virtual tables).
  - Verify Cloudflare Access JWTs strictly against `P-384` (`ES384`) / `RS384` / `RS256` with explicit JWKS caching and clock-skew bounds; reject `P-256` / `ES256`.
- **Next.js (`Eh/apps/console`):**
  - Standalone output with `NEXT_TELEMETRY_DISABLED=1`, strict CSP headers verified via container smoke test, and zero client-side secret leakage.

---

## 6. Python (`uv` & Zero-Dependency Stdlib Tooling)

*Applies to: `Eh-synology`, `Eh-unifi`, `Eh-level` tools, `EyeEh*` generators/verifiers, `GraceHopper`/`Eh-Crucible`/`Eh-FlowMatic` scripts.*

- **Stdlib-First & Reproducible Lockfiles:**
  - Keep validators, MCP servers, and static-site generators stdlib-only on Python 3.11+ whenever possible.
  - When `pyproject.toml` declares packages, commit `uv.lock`, update via `uv lock --offline`, and run CI with `uv run --offline`.
- **Runtime Safety & `-O` Invariants:**
  - Never guard security checks with `assert` (which `python -O` strips); use explicit `if ...: raise ValueError(...)`.
  - Gate CI on `python -m compileall -q`, `python -W error::ResourceWarning -m unittest discover -s tests -v`, `python -O -m unittest discover -s tests -v`, and `ruff check` where configured.
  - On Windows, verify stdio MCP servers explicitly under `PYTHONIOENCODING=cp1252` with `PYTHONUTF8` unset.
  - Always set explicit timeouts on `urllib`/`http.client` calls and keep TLS certificate verification enabled by default.

---

## 7. PowerShell 5.1 & PowerShell 7.4+

*Applies to: `Eh-level`, `Eh-synology`, `Eh-unifi`.*

- **Dual-Version Compatibility:** Scripts targeting Windows endpoints must parse and pass under both **Windows PowerShell 5.1** and **PowerShell 7.4+ (`pwsh`)**.
- **Forbidden Syntax in PS 5.1 Scripts:** Never use `&&`, `||`, `??`, or ternary `?:`. Separate dependent commands with `;` and explicit `if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }`.
- **Encoding & Strictness:** Use `Set-StrictMode -Version Latest`, BOM-free UTF-8 file I/O (`[IO.File]::WriteAllText(..., [Text.UTF8Encoding]::new($false))`), and pinned `PSScriptAnalyzer 1.25.0` with repo-local `PSScriptAnalyzerSettings.psd1`.
- **TLS & Safety Guards:** Never downgrade `[Net.ServicePointManager]::SecurityProtocol` (preserve `SystemDefault` or bitwise-OR `Tls12`/`Tls13`). Enforce `ConfirmImpact = 'High'` and `Tag-Gate` checks on mutating RMM scripts.

---

## 8. POSIX `sh`, BusyBox `ash` & Bash

*Applies to: `Eh-synology`, `Eh-unifi`, `Eh`.*

- **POSIX / BusyBox `ash` (`/bin/sh`):** Start with `set -eu`; forbid Bashisms (`[[`, `local -a`, `pipefail`, arrays). Validate with both `sh -n` and `shellcheck -s sh`.
- **Bash (`#!/usr/bin/env bash`):** Start with `set -euo pipefail`, quote all variable expansions, clean up temporary directories via `trap`, and validate with `shellcheck`.

---

## 9. Kotlin & Android (`EyeEh-Android`)

*Applies to: `EyeEh-Android`.*

- **Dependencies & Builds:** Centralize versions in `gradle/libs.versions.toml`; enable R8 minification (`isMinifyEnabled = true`), resource shrinking (`isShrinkResources = true`), and full native debug symbols for Play bundles (`dependenciesInfo.includeInApk = false`).
- **Privacy & Network Hardening:** Declare `network_security_config.xml` with `cleartextTrafficPermitted="false"`, exclude cached SQLite databases from cloud backup, zero ad/analytics/tracking SDKs, zero committed `.jks`/`.keystore`/`.p12` files.
- **CI Gates:** `./gradlew testDebugUnitTest`, `./gradlew lintDebug`, `./gradlew assembleDebug assembleRelease bundleRelease`, and CodeQL (`java-kotlin`).

---

## 10. Terraform (HCL), Containers & Reverse Proxies

*Applies to: `Eh`, `Eh-unifi`.*

- **Terraform:** Enforce `terraform fmt -check -recursive` and `terraform init -backend=false && terraform validate` in CI; keep state/backups encrypted and regionalized to Canadian regions (`northamerica-northeast1` / `northamerica-northeast2`).
- **Containers (`Dockerfile` / `Containerfile` / `compose.yaml`):**
  - Pin every external base image with an immutable `@sha256:` digest (zero floating `:latest` tags).
  - Run workloads as explicit non-root numeric UID:GID (`65532:65532`), verify via `docker inspect` in CI, and enforce `no-new-privileges:true`, dropped capabilities, and read-only root filesystems.
  - Validate reverse-proxy configs (`Caddyfile`) with a digest-pinned Caddy image in CI.

---

## 11. Pure-Static HTML / CSS / JS & Strict CSP

*Applies to: `EnhancedHeuristics.ca`, `EyeEh`, `EyeEh-deep`, `EyeEh-GovData`, `Eh-FlowMatic/web`.*

- **Zero Edge Runtime Leakage:** Assert `test ! -e site/_worker.js` and `test ! -d site/functions` in static-site CI.
- **Externalized Assets Only:** Move all styles and scripts to external `.css` / `.js` files; zero `<style>`, zero executable inline `<script>`, zero `style="..."`, zero `on*=` attributes.
- **Mandatory Security Headers (`_headers`):**
  - `Content-Security-Policy` with zero `'unsafe-inline'` or `'unsafe-eval'`, explicit `script-src-attr 'none'`, `style-src-attr 'none'`, `object-src 'none'`, `frame-ancestors 'none'`.
  - `Strict-Transport-Security: max-age=63072000; includeSubDomains; preload`
  - `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `Cross-Origin-Opener-Policy: same-origin`, `Cross-Origin-Resource-Policy: same-origin` (or `same-site` where subdomains consume static JSON), and restrictive `Permissions-Policy`.

---

## 12. GitHub Actions Workflows (`zizmor` & Full SHA Pinning)

*Applies to: All 14 repositories.*

1. **Pin Every `uses:` Reference:**
   - External actions: 40-character SHA-1 commit hash + version comment (`# v7`).
   - `EnhancedHeuristics/.github/` reusable workflows: 64-character SHA-256 commit hash.
2. **Checkout Hardening:** Use `actions/checkout@v7` (SHA-256 Git compatible) with `persist-credentials: false`.
3. **Least-Privilege Permissions:** Set top-level `permissions: contents: read`; elevate per-job only when required (`deployments: write`, `issues: write`, `security-events: write`).
4. **Bounded Concurrency & Timeouts:** Declare `concurrency:` on every workflow and `timeout-minutes:` on every job with steps.
5. **Automated Workflow SAST (`zizmor`):** Include a `zizmor` job using `zizmorcore/zizmor-action` pinned by 40-char SHA (`advanced-security: false`, `annotations: true`, `online-audits: false`) in every repository's CI workflow.
6. **Dependency Updates & Supply-Chain Cooldown:** Maintain `.github/dependabot.yml` covering `github-actions` (plus repo ecosystems) on a weekly schedule with `cooldown: { default-days: 7 }` (enforced by `zizmor` `dependabot-cooldown`).
