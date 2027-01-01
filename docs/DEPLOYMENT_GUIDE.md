# Enhanced Heuristics — Deployment & Edge Operations Guide

**Scope:** All live domains, Cloudflare Pages sites, Workers/D1/R2 services, container appliances, and Android releases under [`EnhancedHeuristics`](https://github.com/EnhancedHeuristics).

---

## 1. Domain, Redirect & Email Topology

| Hostname | Role | Target / Runtime | Redirect / Policy |
| --- | --- | --- | --- |
| `enhancedheuristics.ca` | Canonical Org Hub | Cloudflare Pages (`enhancedheuristics`) | Primary, pure-static strict-CSP |
| `www.enhancedheuristics.ca` | Alias | Cloudflare Dynamic Redirect | `301` -> `https://enhancedheuristics.ca` (preserves path & query) |
| `enhancedheuristics.com` (+ `www`, `*`) | Brand Mirror | Cloudflare Dynamic Redirect | `301` -> `https://enhancedheuristics.ca` (preserves path & query) |
| `ops.enhancedheuristics.com` | Ops Alias | Cloudflare Dynamic Redirect | `301` -> `https://ops.enhancedheuristics.ca` (preserves path & query) |
| `ops.enhancedheuristics.ca` | Ops & Posture Hub | Cloudflare Worker (`eh-ops`) + D1 (`eh-ops-db`) | Protected by Cloudflare Zero Trust Access |
| `eyeeh.ca` (+ `www`) | Canadian Service Status | Cloudflare Pages (`eyeeh`) | Primary (`www` -> `301` root) |
| `data.eyeeh.ca` | EyeEh Public Data Plane | Cloudflare R2 (`eyeeh-snapshots`) | Read-only cached JSON / Atom / RSS |
| `deep.eyeeh.ca` | Open Content Explorer | Cloudflare Pages (`eyeeh-deep`) | Pure-static strict-CSP |
| `govdata.eyeeh.ca` | GovData Explorer | Cloudflare Pages (`eyeeh-govdata`) | Pure-static strict-CSP |
| `govdata-api.eyeeh.ca` | GovData Verified Mirror | Cloudflare R2 (`eyeeh-govdata-snapshots`) | Read-only SHA-256-verified JSON/Atom |
| `*.pages.dev` | Preview/Default Origins | Account Bulk Redirect (`pages_dev_redirects`) | `301` -> canonical custom domains + `X-Robots-Tag: noindex, nofollow` |

**Email Routing & Anti-Spoofing (`enhancedheuristics.ca` and `enhancedheuristics.com`):**
- `security@enhancedheuristics.ca` -> forwards to `<operator-forwarding-inbox>`
- `security@enhancedheuristics.com` -> forwards to `<operator-forwarding-inbox>`
- Catch-all rule on both zones: **Drop** (no open mailbox catch-all)
- SPF: `v=spf1 include:_spf.mx.cloudflare.net -all` (hardfail)
- DMARC: `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;`
- TLS-RPT: `v=TLSRPTv1; rua=mailto:<operator-forwarding-inbox>`
- CAA (both zones): `issue`/`issuewild` limited to `letsencrypt.org` and `pki.goog; cansignhttpexchanges=yes`, plus `iodef` `mailto:security@enhancedheuristics.ca`

---

## 2. Cloudflare Zone Hardening Baseline

Apply and verify these settings on every `EnhancedHeuristics` zone:
- **SSL/TLS:** Full (`strict`), `always_use_https: on`, `min_tls_version: 1.2` (`1.3` preferred), `tls_1_3: zrt`, `0rtt: on`, `http3: on`, `ech: on` where supported.
- **Attack Surface:** `websockets: off` on static/redirect zones.
- **HSTS:** `enabled: true`, `max_age: 31536000` (`63072000` in `_headers`), `include_subdomains: true`, `preload: true`, `nosniff: true`.
- **Cache:** Smart Tiered Cache enabled on public Pages/R2 zones.

---

## 3. Pure-Static Cloudflare Pages Deployments

Never deploy a repository root directory directly (doing so risks exposing `.git/`, `README.md`, `scripts/`, or `tests/`).

1. **Pre-Deploy Verification:** Run the repository's offline verifier (`python3 scripts/verify-site.py` or `verify_repo.py`) and unit tests.
2. **Allowlist Staging (`${RUNNER_TEMP}/*-pages-dist`):**
   - Copy **only** public web assets (`index.html`, `404.html`, `brand/`, `_headers`, `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt`, `site.webmanifest`, `.well-known/`, `assets/`).
   - Assert forbidden files (`README.md`, `scripts/`, `tests/`, `.github/`, `wrangler.*`, `functions/`) are absent from the staging directory.
3. **Mandatory `_headers` Baseline:**
   - Strict CSP (`default-src 'none'`, `style-src 'self'`, `style-src-attr 'none'`, `script-src-attr 'none'`, `img-src 'self'`, `font-src 'self'`, `frame-ancestors 'none'`, `object-src 'none'`, `upgrade-insecure-requests`).
   - `Strict-Transport-Security: max-age=63072000; includeSubDomains; preload`
   - `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`
   - `Cross-Origin-Opener-Policy: same-origin`, `Cross-Origin-Embedder-Policy: require-corp`, `Cross-Origin-Resource-Policy: same-origin`
   - `X-Robots-Tag: noindex, nofollow` on `https://:project.pages.dev/*` and `https://:version.:project.pages.dev/*`
4. **Local Manual Deploy Note (Windows PowerShell 5.1):**
   - Clear stale `Env:CLOUDFLARE_API_TOKEN` and `Env:CLOUDFLARE_ACCOUNT_ID` before running Wrangler OAuth (`bun x wrangler pages deploy "$stageDir" --project-name=<name> --branch=main --commit-dirty=false`).
   - Note: Classic Pages projects cannot be created with `wrangler pages project create` without `--force` on Wrangler `4.177+`; use the Cloudflare API/Dashboard for initial project creation.

---

## 4. Workers, D1, R2 & `Eh-Ops` Deployments

### Free-Tier Cron Ceiling (Shared Account)
While `EnhancedHeuristics` shares legacy Cloudflare Free account `<CLOUDFLARE_ACCOUNT_ID>`, account Cron Triggers are capped at **5 total**:
- Legacy shared-account workloads (scheduled for Wave 7 account isolation): 3 crons
- `eyeeh-poller`: 1 cron
- `eh-ops`: **1 multiplexed cron** (`17 */6 * * *`)
- Total: **`5/5`**. Do not add additional crons until completing Wave 7 (Section 6).

### `Eh-Ops` First-Time Production Rollout
1. Apply sequential D1 migrations to `eh-ops-db` (`<EH_OPS_D1_DATABASE_ID>`) — keep database ID placeholders in git so CI tests remain hermetic, and inject real IDs strictly at deploy time.
2. Create R2 bucket `eh-ops-archive` and Vectorize index `eh-ops-docs-vec` (when enabling semantic search).
3. Configure Cloudflare Zero Trust Access application protecting `ops.enhancedheuristics.ca` (deny unauthenticated requests by default; grant scoped operator identity + service tokens only).
4. Set required Worker secrets via `wrangler secret put` (never commit values to git or CI YAML).
5. Deploy `eh-ops` and verify `GET https://ops.enhancedheuristics.ca/healthz`.

### `EyeEh` Production Deploy
- Automated via GitHub Actions `Deploy` workflow on push to `main` (runs full Python/TS checks, applies pending D1 migrations, deploys `eyeeh-poller`, refreshes CelesTrak TLE catalog best-effort, and deploys `eyeeh` Pages).

---

## 5. `Eh` Appliance & `EyeEh-Android` Releases

### `Eh` (Per-Corporation IT in a Box)
- Build reproducible multi-arch (`amd64` / `arm64`) non-root images under `ghcr.io/enhancedheuristics/eh-*`.
- Pin every image reference in rendered Compose / Podman Quadlet manifests by verified `@sha256:` digest using `eh-release sign` and `eh-release render-compose -floor <semver>`.
- Reject any manifest violating `min_compatible_version` anti-rollback floor or expiry window (`<= 14 days`), or containing unresolved `REPLACE_FROM_SIGNED_MANIFEST` placeholders.
- Deploy one isolated appliance instance per professional corporation with clinic-local TLS certificates and append-only audit logs.

### `EyeEh-Android` (`ca.eyeeh.app`)
- CI verifies unit tests (Robolectric), Android Lint (`warningsAsErrors = true`), Gradle SHA-256 verification metadata, and `java-kotlin` CodeQL.
- Sign release AAB bundles strictly outside git using a protected offline upload keystore; verify zero tracking/ad SDKs and bilingual EN/FR metadata before Play Console upload.

---

## 6. Wave 7 Runbook — Dedicated Cloudflare Account & Secret Segregation

When ready for hard billing, IAM, and cron isolation from the legacy shared Cloudflare account:
1. Create a dedicated `EnhancedHeuristics` Cloudflare account with enforced 2FA and scoped API tokens (zero access to unrelated zones on the legacy shared account).
2. Pre-stage R2 buckets (`eyeeh-snapshots`, `eyeeh-govdata-snapshots`, `eh-ops-archive`), D1 (`eh-ops-db`), Pages (`enhancedheuristics`, `eyeeh`, `eyeeh-deep`, `eyeeh-govdata`), Workers (`eyeeh-poller`, `eyeeh-breach-intake`, `eh-console`, `eh-ops`), and Zero Trust Access on `ops.enhancedheuristics.ca`.
3. Restore the full multi-cron schedule in `Eh-Ops/wrangler.jsonc` once freed from the shared 5-cron ceiling.
4. Mirror DNS, Email Routing, CAA, DMARC, TLS 1.3/HSTS settings, and redirect rules for `enhancedheuristics.ca`, `enhancedheuristics.com`, and `eyeeh.ca` in the new account, then update registrar nameservers.
5. Rotate `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, and Worker/R2 secrets across `EnhancedHeuristics.ca`, `EyeEh`, `EyeEh-deep`, `EyeEh-GovData`, `Eh`, and `Eh-Ops`.
6. Remove `eh-ops`, `eh-console`, `eyeeh-poller`, `eyeeh-breach-intake`, `eyeeh-snapshots`, and `eyeeh-govdata-snapshots` from the legacy shared-account posture allowlists, then retire the legacy account resources after a 7-day soak window.

---

## 7. Mandatory Post-Deploy Verification

Run after every production deployment or DNS/redirect change:
- **HTTP 301 Redirect Checks (no redirect-follow):**
  - `https://enhancedheuristics.com/` -> `301` `https://enhancedheuristics.ca/`
  - `https://www.enhancedheuristics.com/brand/?x=1` -> `301` `https://enhancedheuristics.ca/brand/?x=1`
  - `https://ops.enhancedheuristics.com/healthz` -> `301` `https://ops.enhancedheuristics.ca/healthz`
  - `https://www.enhancedheuristics.ca/` -> `301` `https://enhancedheuristics.ca/`
  - `https://enhancedheuristics.pages.dev/` -> `301` `https://enhancedheuristics.ca/`
- **Live Site Verifiers:**
  - `EnhancedHeuristics.ca`: `HTTP 200` on `/`, `/brand/`, `/assets/img/og-card.png`, `/site.webmanifest`, `/.well-known/security.txt`, `/llms.txt` with strict CSP header.
  - `EyeEh`: `python scripts/verify_live.py`
  - `EyeEh-deep`: `python scripts/verify_live.py` (`59/59` probes)
  - `EyeEh-GovData`: `python scripts/verify_live.py` (`35/35` probes)
- **GitHub Redirect & CI Check:** Confirm `main` CI + CodeQL (or `gosec`/`govulncheck` on private repos) are green across affected repos.
