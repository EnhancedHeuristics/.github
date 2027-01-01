# Enhanced Heuristics — Organization Hardening Playbook

> **Audience:** Maintainers, contributors, and auditors working across all repositories under [`EnhancedHeuristics`](https://github.com/EnhancedHeuristics) (regulated `Eh` automation, zero-crate `GraceHopper`/`Eh-Crucible`/`Eh-FlowMatic` formal-verification tools, `Eh-*` infrastructure toolkits, and zero-cost `EyeEh` Canadian observability platforms).
> **Companion Reference:** [`LANGUAGE_STANDARDS.md`](LANGUAGE_STANDARDS.md) · [`DEVELOPMENT_GUIDE.md`](DEVELOPMENT_GUIDE.md) · [`DEPLOYMENT_GUIDE.md`](DEPLOYMENT_GUIDE.md) · [`SECURITY.md`](../SECURITY.md)

---

## The Six Hardening Pillars

| # | Pillar | Core Standard | Primary Verification Gate |
| --- | --- | --- | --- |
| **1** | **Post-Quantum & `>= P-384` Cryptography** | FIPS 203 `ML-KEM`, FIPS 204 `ML-DSA`, FIPS 205 `SLH-DSA`; `>= P-384` (`ES384`/`ES512`) interim floor through Dec 31, 2028; TLS 1.2+ (1.3 preferred) | `verifyPortalJWTWithPolicy`, Access `ES384` verifier, DNSSEC Alg `14`/`16` classification, TLS cert verification tests |
| **2** | **High-Assurance Rust & Lean 4 Formal Verification** | Zero external crates (`std`-only), `#![forbid(unsafe_code)]`, strict `[lints.rust]` + `[lints.clippy]`, `[profile.release]` `overflow-checks = true` + `lto = true` + `panic = "abort"`, Core Lean 4 (`0 sorry`) + DRT oracle parity | `cargo fmt --check`, `cargo clippy --locked --all-targets -- -D warnings`, `cargo test --offline --locked`, `lake build`, FCVS/conformance binaries |
| **3** | **Zero-Tracker Pure-Static Web & Strict CSP** | Zero `_worker.js`/`functions/` on static Pages, zero executable inline `<script>`/`<style>`/`style=`/`on*=`, `default-src 'none'` / self-only CSP, `style-src-attr 'none'`, `script-src-attr 'none'`, HSTS preload | Offline site validators (`verify-site.py`, `verify_repo.py`), `python -O -m unittest`, container/live header probes |
| **4** | **Multi-Language Static Analysis & Supply Chain** | Deterministic lockfiles (`Cargo.lock`, `uv.lock`, `package-lock.json`, `go.sum`, `libs.versions.toml`), strict typechecking, SAST (`govulncheck`, `gosec`, `ruff`, `shellcheck`, `PSScriptAnalyzer`, `npm audit`, Android Lint), offline mock-first testing | Per-stack CI jobs + offline validators on Ubuntu and Windows |
| **5** | **Git SHA-256, `zizmor` & Repository Governance** | 64-char SHA-256 Git object format, 40-char SHA-1 / 64-char SHA-256 workflow pins, `persist-credentials: false`, `zizmor` workflow audit, Immutable Releases, Private Vulnerability Reporting, squash-only linear history | `zizmorcore/zizmor-action`, `.github` org CI pin validator, GitHub repo governance audits |
| **6** | **Sovereign Canadian Portability & Zero-PHI Boundaries** | Fail-closed zero-PHI telemetry boundaries, air-gapped offline execution (`--offline` / `--islanded`), digest-pinned non-root containers (`@sha256:`), portable self-hosted CI & Canadian hosting paths | Offline conformance suites, non-root `65532:65532` container smoke tests, `validate_repo.py` residency checks |

---

## Pillar 1 — Post-Quantum Cryptography & `>= P-384` Floor

Aligned with the Dec 30, 2026 USG/NIST post-quantum transition baseline:

1. **Target Algorithms:**
   - **Key Establishment:** FIPS 203 `ML-KEM` (hybrid `X25519MLKEM768` / `SecP384r1MLKEM1024`).
   - **Digital Signatures:** FIPS 204 `ML-DSA` (`ML-DSA-87` / `ML-DSA-65`) and FIPS 205 `SLH-DSA`.
2. **Interim Bridge Floor (through Dec 31, 2028):**
   - `ECDSA`/`ECDH` on `P-384` (`ES384`) or `P-521` (`ES512`); `RSA-3072` / `RSA-4096` where required by legacy platforms.
   - `Eh-Ops` (`src/auth/access.ts`) rejects `P-256` / `ES256` JWTs and restricts EC keys strictly to `P-384` (`ES384`).
   - `Eh` (`services/core/internal/api/auth_jwt.go`) provides strict `P-384`/`P-521` policy enforcement (`strictP384`).
   - `EyeEh` and `EyeEh-Android` classify DNSSEC Alg `13` (`ECDSAP256SHA256`) and Alg `15` (`ED25519`) as `pre_2028_deprecated`, and Alg `14` (`ECDSAP384SHA384`) and Alg `16` (`ED448`) as `cnsa_interim_compliant`.
3. **Transition Exceptions & Explicit Labeling:**
   - Where zero-dependency air-gapped compatibility requires `Ed25519` (such as `GraceHopper` `hopper.attestation.v2` / `in-toto` DSSE or legacy TUF/WebAuthn verification), keep keyrings algorithm-segregated (`ed25519:<hex>` vs HMAC), bind replay nonces and timestamps, and document the `P-384`/`ML-DSA-87` migration target explicitly.
4. **Transport Security:**
   - Enforce TLS 1.2 minimum (TLS 1.3 preferred) everywhere. Never silently disable certificate verification (`InsecureSkipVerify: true` or `verify=False` without an explicit operator opt-in flag and local-lab scope). Always configure bounded network timeouts.

---

## Pillar 2 — High-Assurance Rust & Lean 4 Formal Verification

Applies to `GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`, and any future Rust or formal-verification repository:

1. **Zero-Crate `std`-Only Core (Where Practical):**
   - Eliminating third-party crates removes transitive dependency attack surface completely (`Cargo.lock` contains only the workspace crate).
   - If a future crate introduces dependencies, commit `Cargo.lock`, enforce `cargo-deny` (`deny.toml`) and `cargo-vet` (`supply-chain/config.toml`), and pass `--locked` to every Cargo invocation.
2. **Memory Safety & Compiler Hardening:**
   - Place `#![forbid(unsafe_code)]` at the crate root (`src/main.rs` / `src/lib.rs`).
   - Declare strict `[lints.rust]` and `[lints.clippy]` directly in `Cargo.toml`:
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
   - Harden `[profile.release]` so arithmetic overflows never silently wrap in release binaries:
     ```toml
     [profile.release]
     opt-level = 3
     lto = true
     codegen-units = 1
     panic = "abort"
     overflow-checks = true
     strip = "symbols"
     ```
3. **CI Gates & Formal Verification:**
   - Gate every push/PR on `cargo fmt --all -- --check`, `cargo clippy --offline --locked --all-targets -- -D warnings`, `cargo test --offline --locked`, and release-binary conformance verification on both Linux and Windows.
   - Formalize safety-critical invariants in Core Lean 4 (`0 sorry`, zero external Mathlib bloat) and cross-check Rust implementations against Lean 4 differential random-testing (DRT) oracles and golden conformance vectors.
   - For crates with `unsafe` blocks (if ever introduced in specialized drivers), run Miri with Tree Borrows (`MIRIFLAGS="-Zmiri-tree-borrows"`) and Kani bounded model checking.

---

## Pillar 3 — Pure-Static Strict-CSP Web & Safe Local Workbenches

Applies to `EnhancedHeuristics.ca`, `EyeEh`, `EyeEh-deep`, `EyeEh-GovData`, `Eh-FlowMatic/web/`, and `Eh/apps/console`:

1. **Zero Edge Runtime in Static Sites:**
   - Pure-static Pages repositories (`EnhancedHeuristics.ca`, `EyeEh-deep`, `EyeEh-GovData`, `EyeEh` `site/`) must never ship `_worker.js` or `functions/` inside the static site output directory.
2. **Strict Content Security Policy (No `'unsafe-inline'`):**
   - Externalize all CSS (`*.css`) and JS (`*.js`). Forbid inline `<style>`, inline executable `<script>`, `style="..."` attributes, and `on*=` event attributes (JSON-LD `<script type="application/ld+json">` is permitted because browsers do not execute it).
   - Enforce `style-src 'self'`, `style-src-attr 'none'`, `script-src-attr 'none'`, `object-src 'none'`, `frame-ancestors 'none'`, `base-uri 'self'` or `'none'`, `Strict-Transport-Security: max-age=63072000; includeSubDomains; preload`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `Cross-Origin-Opener-Policy: same-origin`, and strict `Permissions-Policy`.
   - Even offline `file://` workbenches (e.g., `Eh-FlowMatic/web/index.html`) must externalize CSS and JS (`workbench.css`, `workbench.js`) and enforce `default-src 'none'; style-src 'self'; style-src-attr 'none'; script-src 'self'; script-src-attr 'none'; img-src 'self' data:`.
3. **Zero Trackers & Zero PII:**
   - Zero advertising pixels, zero third-party cookies, zero cross-site CDN fetches for fonts/scripts/styles.

---

## Pillar 4 — Multi-Language Static Analysis & Deterministic Supply Chain

See [`LANGUAGE_STANDARDS.md`](LANGUAGE_STANDARDS.md) for exact command matrices per language:

- **Go (`Eh`):** `gofmt`, `go vet`, `golangci-lint` (SHA-256 verified binary), `go test -race -count=1`, `govulncheck`, `gosec`, static `CGO_ENABLED=0 -trimpath` builds.
- **TypeScript / Workers / Next.js (`Eh-Ops`, `EyeEh`, `Eh/apps/console`):** `strict: true`, `noUncheckedIndexedAccess: true`, `npm ci --ignore-scripts`, `npm audit --audit-level=moderate`, `tsc --noEmit`, `vitest`/`node --test`.
- **Python (`Eh-synology`, `Eh-unifi`, `Eh-level`, `EyeEh*`, `GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`):** stdlib-first or `uv.lock` (`uv run --offline`), `compileall`, `ruff check`, `python -W error::ResourceWarning -m unittest`, and `python -O -m unittest` to verify no runtime invariant relies on `assert`.
- **PowerShell 5.1 & 7.4+ (`Eh-level`, `Eh-synology`, `Eh-unifi`):** Dual-version AST parse check, zero PS 7-only operators (`&&`, `||`, `??`), `Set-StrictMode -Version Latest`, BOM-free UTF-8 I/O, pinned `PSScriptAnalyzer 1.25.0`.
- **POSIX `sh` / BusyBox `ash` / Bash:** `sh -n` + `shellcheck -s sh` (for BusyBox/POSIX scripts) and `shellcheck` (for Bash).
- **Kotlin / Android (`EyeEh-Android`):** `gradle/libs.versions.toml`, R8 `isMinifyEnabled = true`, `isShrinkResources = true`, `cleartextTrafficPermitted="false"`, zero committed keystores, Android Lint + Robolectric + CodeQL.
- **Terraform & Containers (`Eh`, `Eh-unifi`):** `terraform fmt -check -recursive`, `terraform validate`, `@sha256:` digest-pinned base images, explicit non-root numeric UID (`65532:65532`), `no-new-privileges:true`, read-only rootfs.

---

## Pillar 5 — Git SHA-256, `zizmor` & Repository Governance

1. **Git SHA-256 Everywhere:**
   - Every `EnhancedHeuristics` repository and companion `.wiki` MUST use `hash_algorithm: sha256` (64-character OIDs) with `core.autocrlf = false`, BOM-free UTF-8, and Unix LF (`\n`).
2. **GitHub Actions Hardening (`zizmor` Clean):**
   - Pin third-party actions to full 40-character SHA-1 commit hashes (with version comments) and `EnhancedHeuristics/.github/` reusable workflows to full 64-character SHA-256 commit hashes.
   - Always use `actions/checkout@v7` (required for SHA-256 Git clones) with `persist-credentials: false`.
   - Set top-level `permissions: contents: read`, explicit `timeout-minutes` on every non-caller job, and `concurrency:` groups on every workflow.
   - Run `zizmorcore/zizmor-action` (pinned by 40-char SHA, `advanced-security: false`, `annotations: true`, `online-audits: false`) in CI on every repository.
   - Enable `.github/dependabot.yml` for `github-actions` (and language ecosystems where applicable).
3. **GitHub Repository Controls:**
   - **Immutable Releases:** Enabled across all 14 repositories (prevents tag/asset tampering after publication).
   - **Merge Discipline:** Squash-only merges (`allow_squash_merge=true`, `allow_merge_commit=false`, `allow_rebase_merge=false`, `delete_branch_on_merge=true`).
   - **Public Repos:** Enforce branch protection on `main` (`required_linear_history=true`, `allow_force_pushes=false`, `allow_deletions=false`, required CI checks), Private Vulnerability Reporting, Secret Scanning + Push Protection, Dependabot Alerts + Security Updates, and CodeQL.
   - **Private Repos:** Enable Dependabot Vulnerability Alerts and run in-CI SAST (`zizmor`, `govulncheck`, `gosec`, `npm audit`, `cargo clippy`, `ruff`, `shellcheck`).

---

## Pillar 6 — Sovereign Canadian Portability & Zero-PHI Boundaries

1. **Zero-PHI & Per-Corporation Containment:**
   - Clinic/professional-corporation deployments (`Eh`) operate inside each corporation's own boundary with append-only WORM audit logs and zero shared central tenant cloud.
   - Zero PII/PHI in logs, issues, PRs, test fixtures, or public observability snapshots (`EyeEh`, `Eh-Ops`).
2. **Air-Gapped & Self-Hosted Portability:**
   - All verification suites (`GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`, `Eh`, `Eh-synology`, `Eh-level`, `Eh-unifi`, `EyeEh*`) execute deterministically offline with zero external SaaS dependencies or live hardware required.
   - Keep CI logic in plain repository scripts (`scripts/`, `tools/`, `Makefile`/CLI binaries) rather than proprietary vendor-only steps so every repository remains trivially portable to Canadian self-hosted Git/CI infrastructure (e.g., Forgejo + Woodpecker/Forgejo Actions on Canadian sovereign hosts) if needed.
3. **Organization & Attribution Hygiene:**
   - Maintain strict operational segregation between `EnhancedHeuristics` and any unrelated organizations (`security@enhancedheuristics.ca`, `EnhancedHeuristics/.github`).
   - Comply with Canadian protected-title restrictions in all attribution copy, docs, and metadata.
