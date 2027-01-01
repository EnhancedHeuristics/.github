<div align="center">
  <a href="https://enhancedheuristics.ca/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/hero-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/hero-light.svg">
      <img alt="Enhanced Heuristics — Deterministic automation and open Canadian observability" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/hero-dark.svg" width="100%">
    </picture>
  </a>
  <br>
  <p align="center">
    <a href="https://enhancedheuristics.ca/"><img alt="enhancedheuristics.ca" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/nav-hub.svg?v=3" height="26"></a>&nbsp;
    <a href="https://enhancedheuristics.ca/brand/"><img alt="Brand and Guides" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/nav-brand.svg?v=3" height="26"></a>&nbsp;
    <a href="https://eyeeh.ca/"><img alt="eyeeh.ca Live" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/nav-eyeeh.svg?v=3" height="26"></a>&nbsp;
    <a href="https://deep.eyeeh.ca/"><img alt="deep.eyeeh.ca" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/nav-deep.svg?v=3" height="26"></a>&nbsp;
    <a href="https://govdata.eyeeh.ca/"><img alt="govdata.eyeeh.ca" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/nav-govdata.svg?v=3" height="26"></a>&nbsp;
    <a href="https://github.com/EnhancedHeuristics/.github/blob/main/SECURITY.md"><img alt="Security Policy" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/profile/assets/nav-security.svg?v=3" height="26"></a>
  </p>
</div>

> [!NOTE]
> **Active Alpha Development (Beta Target: Q1 2027).** Public **EyeEh** observability platforms (`eyeeh.ca`, `deep.eyeeh.ca`, `govdata.eyeeh.ca`) and open-source **Eh** infrastructure toolkits are live today while core `Eh` APIs and schemas evolve toward Beta.

---

## <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/pillar-eh.svg?v=2" width="24" height="24" alt="" align="absmiddle">&nbsp; Eh — Regulated Professional Corporation IT Suite

Self-contained, per-corporation "IT in a Box" governance with zero shared central cloud control plane, fail-closed zero-PHI boundaries, and open-source vendor toolkits.

| Project | Architecture &amp; Capabilities | Access &amp; Docs |
| :--- | :--- | :--- |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/eh-core.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **`Eh`**<br>`Go 1.26` · `Next.js 16` | Per-corporation Go Core API, P-384 mTLS Edge Daemon (`eh-edge`), Operator Console, and 3-mode governance (`READ_ONLY_AUDIT`, `USER_ASSIST_GATED`, `AUTONOMOUS`) for Ontario clinics (PHIPA / CPSO). | Private&nbsp;Alpha<br>`Apache-2.0` |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/eh-ops.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **`Eh-Ops`**<br>`Workers` · `D1` | Dedicated Zero-Trust operations, telemetry, posture, SBOM/CVE drift, and agent coordination hub serving `ops.enhancedheuristics.ca` (renamed from `Eh-Intel`). | Private&nbsp;Alpha<br>`Apache-2.0` |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/eh-synology.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **[`Eh-synology`](https://github.com/EnhancedHeuristics/Eh-synology)**<br>`Python` · `ash` · `MCP` | Zero-dependency Synology NAS (DSM 7.x) WebAPI toolkit, 2-tool MCP server (`eh-synology`), read-only guard, BusyBox `ash` Task Scheduler scripts, hardening blueprints, and offline TLS mock server. | `MIT` · Public<br>[Repo](https://github.com/EnhancedHeuristics/Eh-synology) · [Wiki](https://github.com/EnhancedHeuristics/Eh-synology/wiki) |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/eh-level.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **[`Eh-level`](https://github.com/EnhancedHeuristics/Eh-level)**<br>`PowerShell` · `OpenAPI` | Level.io RMM PowerShell 5.1/7+ endpoint scripts, `LevelRmm` REST API v2 module, declarative monitor and automation blueprints, Tag-Gate schemas, offline mock API server, and Antigravity plugin. | `MIT` · Public<br>[Repo](https://github.com/EnhancedHeuristics/Eh-level) · [Wiki](https://github.com/EnhancedHeuristics/Eh-level/wiki) |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/eh-unifi.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **[`Eh-unifi`](https://github.com/EnhancedHeuristics/Eh-unifi)**<br>`Python` · `MCP` | Ubiquiti UniFi Site Manager API, Cloud Connector proxy, local Integration APIs (Network, Protect, Access, InnerSpace, Talk, Connect, Mobility), RFC 6455 WSS/HMAC verifiers, container labs, and MCP server. | `MIT` · Public<br>[Repo](https://github.com/EnhancedHeuristics/Eh-unifi) · [Wiki](https://github.com/EnhancedHeuristics/Eh-unifi/wiki) |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/eh-core.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **`GraceHopper` / `Eh-Crucible` / `Eh-FlowMatic`**<br>`Rust (std)` · `Lean 4` · `MCP` | Zero-crate `#![forbid(unsafe_code)]` Rust and Core Lean 4 (`0 sorry`) formal-verification, epistemic governance (`DCI` 14 acts, Hamilton HOS, Hamming SEC-DED, Lamport FSM), and 1946–1958 historical compiler suites. | Private&nbsp;Alpha<br>`Apache-2.0` |

---

## <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/pillar-eyeeh.svg?v=2" width="24" height="24" alt="" align="absmiddle">&nbsp; EyeEh — Canadian Digital Infrastructure &amp; Open-Data Suite

Independent, zero-cost (`$0/month` on Cloudflare Free tier), zero-sign-in, pure-static, bilingual EN/FR Canadian public status, digital infrastructure, open content, and open-data platforms.

| Platform | Coverage &amp; Capabilities | Live &amp; Docs |
| :--- | :--- | :--- |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/pillar-eyeeh.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **[`EyeEh`](https://github.com/EnhancedHeuristics/EyeEh)**<br>`TypeScript` · `Python` | Monitors 33 essential Canadian business services, 10 sector editions, 13 provinces/territories, 40 Canadian ISP ASNs, `.ca` DNSSEC posture, 7 regulated-industry playbooks, physical Atlas, 23 advisory feeds, and 14 breach feeds. | **Live** · `Apache-2.0`<br>[eyeeh.ca](https://eyeeh.ca/) · [Breaches](https://eyeeh.ca/breaches/) · [Network](https://eyeeh.ca/network/) · [Atlas](https://eyeeh.ca/atlas/) · [Atom](https://data.eyeeh.ca/feed.xml) · [Wiki](https://github.com/EnhancedHeuristics/EyeEh/wiki) |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/pillar-eyeeh.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **[`EyeEh-Android`](https://github.com/EnhancedHeuristics/EyeEh-Android)**<br>`Kotlin` · `Material 3` | Independent Android companion app (`ca.eyeeh.app`) with offline Room cache, bilingual EN/FR UI, WorkManager outage alerts, and native on-device System DNS, DoH DNSSEC, TCP RTT, and HTTPS/TLS Probe Lab. | **RC** · `Apache-2.0`<br>[eyeeh.ca](https://eyeeh.ca/) · [Repo](https://github.com/EnhancedHeuristics/EyeEh-Android) · [Wiki](https://github.com/EnhancedHeuristics/EyeEh-Android/wiki) |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/pillar-eyeeh.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **[`EyeEh-deep`](https://github.com/EnhancedHeuristics/EyeEh-deep)**<br>`Python` · `Static Web` | Pure-static, multi-dimensional public repository for Canadian open content across 27 curated collections and 14/14 Canadian jurisdictions, with schema-validated YAML entries and static JSON/Atom APIs. | **Live** · `Apache-2.0`<br>[deep.eyeeh.ca](https://deep.eyeeh.ca/) · [Repo](https://github.com/EnhancedHeuristics/EyeEh-deep) · [Wiki](https://github.com/EnhancedHeuristics/EyeEh-deep/wiki) |
| <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/pillar-eyeeh.svg?v=2" width="22" height="22" alt="" align="absmiddle">&nbsp; **[`EyeEh-GovData`](https://github.com/EnhancedHeuristics/EyeEh-GovData)**<br>`Python` · `Static Web` | Pure-static explorer and SHA-256-verified mirror of official Canadian federal, provincial, territorial, and municipal open government data across 6 canonical domains, 30 portals, and 71 mirrored datasets. | **Live** · `Apache-2.0`<br>[govdata.eyeeh.ca](https://govdata.eyeeh.ca/) · [Repo](https://github.com/EnhancedHeuristics/EyeEh-GovData) · [Wiki](https://github.com/EnhancedHeuristics/EyeEh-GovData/wiki) |

---

## <img src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/mark-dark.svg?v=2" width="24" height="24" alt="" align="absmiddle">&nbsp; Organization Hub, Handbooks &amp; Standards

| Surface / Handbook | Purpose &amp; Key Standards | Links |
| :--- | :--- | :--- |
| **[`EnhancedHeuristics.ca`](https://github.com/EnhancedHeuristics/EnhancedHeuristics.ca)** | Pure-static, strict-CSP organization homepage, project directory, and `/brand/` visual identity hub (`enhancedheuristics.com` redirects `301` -> `.ca`). | [enhancedheuristics.ca](https://enhancedheuristics.ca/) · [Brand Hub](https://enhancedheuristics.ca/brand/) · [llms.txt](https://enhancedheuristics.ca/llms.txt) |
| **[Organization Hardening Playbook](https://github.com/EnhancedHeuristics/.github/blob/main/docs/HARDENING_PLAYBOOK.md)** | Six-pillar hardening architecture: PQC/`>= P-384`, zero-crate `#![forbid(unsafe_code)]` Rust &amp; Core Lean 4, strict-CSP static web, multi-language SAST, `zizmor`/SHA-256 governance, and sovereign portability. | [Playbook](https://github.com/EnhancedHeuristics/.github/blob/main/docs/HARDENING_PLAYBOOK.md) · [Templates](https://github.com/EnhancedHeuristics/.github/tree/main/workflow-templates) |
| **[Multi-Language &amp; CI Standards](https://github.com/EnhancedHeuristics/.github/blob/main/docs/LANGUAGE_STANDARDS.md)** | Per-language compiler hardening, sanitizer, cryptographic, and CI gate reference across Go, Rust, Lean 4, TypeScript, Python, PowerShell, POSIX `sh`, Kotlin/Android, Terraform/Containers, and Static Web. | [Read Standards](https://github.com/EnhancedHeuristics/.github/blob/main/docs/LANGUAGE_STANDARDS.md) |
| **[Branding &amp; Visual Identity Guide](https://github.com/EnhancedHeuristics/.github/blob/main/docs/BRANDING_GUIDE.md)** | Two-pillar brand architecture, naming taxonomy, Arctic Heuristic color tokens, typography, official SVG suite ([`brand/`](https://github.com/EnhancedHeuristics/.github/tree/main/brand)), and attribution rules. | [Read Guide](https://github.com/EnhancedHeuristics/.github/blob/main/docs/BRANDING_GUIDE.md) |
| **[Development Best Practices Guide](https://github.com/EnhancedHeuristics/.github/blob/main/docs/DEVELOPMENT_GUIDE.md)** | 64-character SHA-256 Git mandate (`Git 2.41+`), PQC / `>= P-384` crypto baseline, zero-PHI boundaries, BOM-free UTF-8 LF, per-stack linting, and full-SHA pinned Actions. | [Read Guide](https://github.com/EnhancedHeuristics/.github/blob/main/docs/DEVELOPMENT_GUIDE.md) |
| **[Deployment &amp; Edge Operations Guide](https://github.com/EnhancedHeuristics/.github/blob/main/docs/DEPLOYMENT_GUIDE.md)** | `.ca` / `.com` DNS &amp; email topology, Cloudflare TLS 1.3 + HSTS preload hardening, allowlist-staged Pages deploys, Workers/D1/R2 operations, and live verification. | [Read Guide](https://github.com/EnhancedHeuristics/.github/blob/main/docs/DEPLOYMENT_GUIDE.md) |

### Provenance, Privacy &amp; Coordinated Security Disclosure

| Standard | Guarantee |
| :--- | :--- |
| **SHA-256 Git Everywhere** | Every repository under `EnhancedHeuristics` uses Git's 64-character SHA-256 object format (`Git 2.41+`) with BOM-free UTF-8 LF validation and full-SHA pinned workflows. |
| **Zero-Tracker Pure-Static Web** | Public web frontends serve pure-static HTML/CSS with strict self-only CSP, zero executable inline scripts, zero tracking cookies, and TLS 1.3 + HSTS preload. |
| **Fail-Closed Zero-PHI Boundary** | Regulated IT automation runs strictly inside each corporation's own boundary with append-only audit chains and zero patient or client data egress. |
| **Security Disclosures** | Report vulnerabilities privately via GitHub Private Vulnerability Reporting or email **[`security@enhancedheuristics.ca`](mailto:security@enhancedheuristics.ca)** (`.com` forwards identically; see [SECURITY.md](https://github.com/EnhancedHeuristics/.github/blob/main/SECURITY.md)). |

---

<p align="center">
  <sub>Independent Canadian software and public-interest observability organization founded by Andrew D. Paolucci. Not affiliated with any government agency or monitored vendor. &copy; 2026 Andrew D. Paolucci / <a href="https://enhancedheuristics.ca/">EnhancedHeuristics.ca</a>.</sub>
</p>
