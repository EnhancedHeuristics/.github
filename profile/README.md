<div align="center">
  <img src="assets/mark.svg" alt="Enhanced Heuristics" width="64" height="64">
  <h1>Enhanced Heuristics</h1>
  <p><strong>Per-corporation clinical &amp; regulated IT automation (Eh) and independent Canadian digital infrastructure observability (EyeEh).</strong></p>
  <p>
    <a href="https://enhancedheuristics.ca/">enhancedheuristics.ca</a> &middot;
    <a href="https://eyeeh.ca/">eyeeh.ca</a> &middot;
    <a href="https://deep.eyeeh.ca/">deep.eyeeh.ca</a> &middot;
    <a href="https://govdata.eyeeh.ca/">govdata.eyeeh.ca</a>
  </p>
</div>

---

> [!WARNING]
> **Status: Alpha — Active Development.** Projects under `EnhancedHeuristics` are in active development; APIs, schemas, and operational interfaces may evolve without notice. Beta milestones are targeted for Q1 2027.

## Product Suites

### 1. Eh — "IT in a Box" for Regulated Professional Corporations
Self-contained, per-corporation IT automation and immutable compliance monitoring with zero shared cloud control plane and strict zero-PHI boundaries:
- **`Eh`** *(Private, `Apache-2.0`, Alpha)* — Go Core API, Edge Daemon (`eh-edge`), Next.js 16 Operator Console, and 3-mode governance (`READ_ONLY_AUDIT`, `USER_ASSIST_GATED`, `AUTONOMOUS`).
- **[`Eh-synology`](https://github.com/EnhancedHeuristics/Eh-synology)** *(Public, `MIT`, Alpha)* — Zero-dependency Synology NAS (DSM 7.x) Python WebAPI toolkit, 2-tool MCP server (`eh-synology`), BusyBox `ash` Task Scheduler scripts, blueprints, and offline TLS mock server.
- **[`Eh-level`](https://github.com/EnhancedHeuristics/Eh-level)** *(Public, `MIT`, Alpha)* — Level.io RMM PowerShell 5.1/7+ endpoint scripts, `LevelRmm` REST API v2 module, declarative blueprints, offline mock API server, and Antigravity skills.
- **[`Eh-unifi`](https://github.com/EnhancedHeuristics/Eh-unifi)** *(Public, `MIT`, Alpha)* — Ubiquiti UniFi Site Manager API, Cloud Connector proxy, local Integration APIs (Network, Protect, Access, InnerSpace, Talk, Connect, Mobility), SSH/CLI diagnostics, container labs, and MCP server.

### 2. EyeEh — Canadian Digital Infrastructure, Service Status & Open-Data Suite
Zero-cost (`$0/month` on Cloudflare Free tier), pure-static, bilingual EN/FR Canadian public observability and open-data tools:
- **[`EyeEh`](https://github.com/EnhancedHeuristics/EyeEh)** ([eyeeh.ca](https://eyeeh.ca/), [Wiki](https://github.com/EnhancedHeuristics/EyeEh/wiki), [Breaches](https://eyeeh.ca/breaches/), [Network](https://eyeeh.ca/network/), [Knowledge](https://eyeeh.ca/knowledge/), [Atlas](https://eyeeh.ca/atlas/), [Atom Feed](https://data.eyeeh.ca/feed.xml)) — Public Canadian business service status platform monitoring 33 essential web services, 10 Canadian sector editions, 13 provinces/territories, 40 Canadian ISP ASNs, 7 regulated-industry playbooks, 23 vendor advisory feeds, and 14 breach/cyber feeds (`Apache-2.0`, Alpha · Live).
- **[`EyeEh-Android`](https://github.com/EnhancedHeuristics/EyeEh-Android)** ([eyeeh.ca](https://eyeeh.ca/), [Wiki](https://github.com/EnhancedHeuristics/EyeEh-Android/wiki)) — Independent Android companion app (`ca.eyeeh.app`) with on-device DNS/DoH/TCP/HTTPS Probe Lab and zero tracking SDKs (`Apache-2.0`, RC).
- **[`EyeEh-deep`](https://github.com/EnhancedHeuristics/EyeEh-deep)** ([deep.eyeeh.ca](https://deep.eyeeh.ca/), [Wiki](https://github.com/EnhancedHeuristics/EyeEh-deep/wiki)) — Open, multi-dimensional public repository for Canadian open content across 27 collections and 14/14 Canadian jurisdictions (`Apache-2.0`, Alpha · Live).
- **[`EyeEh-GovData`](https://github.com/EnhancedHeuristics/EyeEh-GovData)** ([govdata.eyeeh.ca](https://govdata.eyeeh.ca/), [Wiki](https://github.com/EnhancedHeuristics/EyeEh-GovData/wiki)) — Open Canadian government data explorer and SHA-256-verified mirror across federal, provincial/territorial, and municipal portals (`Apache-2.0`, Alpha · Live).

### 3. Organization Hub & Operations
- **[`EnhancedHeuristics.ca`](https://github.com/EnhancedHeuristics/EnhancedHeuristics.ca)** ([enhancedheuristics.ca](https://enhancedheuristics.ca/)) — Pure-static, strict-CSP organization homepage and project directory.
- **`Eh-Intel`** *(Private)* — Dedicated Zero-Trust operations, posture, SBOM/CVE drift, and agent coordination hub (`ops.enhancedheuristics.ca`).

## Provenance & Security Standards
- **64-character SHA-256 Git everywhere:** All `EnhancedHeuristics` repositories use Git's SHA-256 object format (`Git 2.41+`).
- **BOM-free UTF-8 & Unix LF:** Enforced across all repositories via offline validators and CI gates.
- **Security Disclosures:** Report vulnerabilities privately via GitHub Private Vulnerability Reporting or email **`security@enhancedheuristics.ca`** (see [SECURITY.md](https://github.com/EnhancedHeuristics/.github/blob/main/SECURITY.md)).
