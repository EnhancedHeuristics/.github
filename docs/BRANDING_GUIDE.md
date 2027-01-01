# Enhanced Heuristics — Brand & Visual Identity Guide

**Organization:** [`EnhancedHeuristics`](https://github.com/EnhancedHeuristics)  
**Canonical Hub:** [`https://enhancedheuristics.ca/`](https://enhancedheuristics.ca/) (`https://enhancedheuristics.com/` redirects `301` -> `.ca`)  
**Brand Assets:** [`brand/`](../brand/) &middot; [`profile/assets/mark.svg`](../profile/assets/mark.svg) &middot; [`enhancedheuristics.ca/brand/`](https://enhancedheuristics.ca/brand/)

---

## 1. Brand Mission & Two-Pillar Architecture

**Enhanced Heuristics** unites two independent, zero-ambiguity Canadian software pillars under one rigorous operational umbrella:

| Pillar | Name | Accent | Purpose & Audience | Flagship Properties |
| --- | --- | --- | --- | --- |
| **Regulated IT Pillar** | **Eh** | Heuristic Cyan (`#22d3ee`) + Verification Emerald (`#34d399`) | Per-corporation "IT in a Box" automation, compliance monitoring, formal-verification engines, and vendor toolkits for regulated clinics and professional corporations (zero-PHI boundary, zero shared central cloud control plane). | `Eh` (private), `Eh-Ops` (`ops.enhancedheuristics.ca`, private), `GraceHopper` (private), `Eh-Crucible` (private), `Eh-FlowMatic` (private), `Eh-synology`, `Eh-level`, `Eh-unifi` |
| **Canadian Public Pillar** | **EyeEh** | Sovereign Crimson (`#b91c1c`) + Pure White (`#ffffff`) | Zero-cost (`$0/month` on Cloudflare Free tier), bilingual EN/FR, zero-sign-in Canadian service status, digital infrastructure, open content, and government open-data platforms. | `EyeEh` (`eyeeh.ca`), `EyeEh-Android` (`ca.eyeeh.app`), `EyeEh-deep` (`deep.eyeeh.ca`), `EyeEh-GovData` (`govdata.eyeeh.ca`) |

> **Why `Eh-Ops` instead of `Eh-Intel`?** The operations/telemetry Worker and repository were renamed from `Eh-Intel` to **`Eh-Ops`** to prevent any confusion with Intel Corporation processors, hardware drivers, or firmware tooling, and to align directly with `ops.enhancedheuristics.ca` and the `eh-ops` skill.

---

## 2. Naming & Domain Taxonomy

| Surface | Convention | Examples |
| --- | --- | --- |
| **Organization Display Name** | Two words, Title Case | `Enhanced Heuristics` |
| **GitHub Organization Handle** | PascalCase, no spaces | `EnhancedHeuristics` |
| **Primary Hub Domain** | `.ca` canonical (`.com` `301` redirect) | `enhancedheuristics.ca` (`enhancedheuristics.com` -> `301` `.ca`) |
| **Operations Subdomain** | `ops.<canonical>` | `ops.enhancedheuristics.ca` (`ops.enhancedheuristics.com` -> `301` `.ca`) |
| **Eh Family Repositories** | `Eh`, `Eh-Ops`, `Eh-<vendor>` / formal-verification suites | `Eh`, `Eh-Ops`, `GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`, `Eh-synology`, `Eh-level`, `Eh-unifi` |
| **Plugin / Python / Worker IDs** | Strictly lowercase kebab-case (`^[a-z0-9]+(?:-[a-z0-9]+)*$`) | `eh-ops`, `eh-ops-db`, `eh-hopper`, `eh-crucible`, `eh-flowmatic`, `eh-synology`, `eh-level`, `eh-unifi` |
| **EyeEh Family Repositories** | `EyeEh`, `EyeEh-<Surface>` | `EyeEh`, `EyeEh-Android`, `EyeEh-deep`, `EyeEh-GovData` |
| **Security Contact** | Role mailbox on `.ca` (mirrored on `.com`) | `security@enhancedheuristics.ca` (`.com` forwards identically) |

**Segregation rule:** Never mix `TitanHold` branding, URLs, handles, or `titanhold-*` prefixes into `EnhancedHeuristics` assets, documentation, or package metadata.

---

## 3. Color Palette & Design Tokens

The primary **Arctic Heuristic Grid + Verification Beacon** palette is engineered for high-contrast dark-first readability with dedicated light-surface equivalents:

| Token | Name | Dark Mode Hex | Light Mode Hex | Usage |
| --- | --- | --- | --- | --- |
| `--bg` | Deep Arctic Slate | `#071117` | `#f8fafc` | Page background, dark mark chassis |
| `--bg-raised` | Raised Arctic | `#0c1922` | `#f1f5f9` | Sticky headers, footer bands |
| `--surface` | Slate Panel | `#10212d` | `#ffffff` | Cards, callouts, swatch containers |
| `--surface-hi` | Elevated Panel | `#152b3b` | `#e2e8f0` | Card hover surface |
| `--border` | Grid Hairline | `#1e3a4c` | `#cbd5e1` | Card borders, subtle `60px` grid lines |
| `--border-hi` | Active Border | `#2d5670` | `#94a3b8` | Hover/focus container borders |
| `--text` | Ice White / Ink | `#eaf6fa` | `#0f172a` | Primary headings and body copy |
| `--muted` | Frost Slate | `#98b4c4` | `#475569` | Secondary copy, metadata, captions |
| `--accent` | Heuristic Cyan | `#22d3ee` | `#0e7490` | Links, brand `EH` crossbar, active indicators |
| `--accent-strong` | Deep Cyan | `#06b6d4` | `#155e75` | Primary buttons and skip links |
| `--emerald` | Verification Emerald | `#34d399` | `#059669` | Verification beacon dot, live/passing status |
| `--eyeeh-crimson` | Sovereign Crimson | `#b91c1c` | `#b91c1c` | Exclusive to the **EyeEh** Canadian public pillar |
| `--warn-bg` / `--warn-text` | Alpha Amber | `#2a2010` / `#fbbf24` | `#fef3c7` / `#92400e` | Alpha / active development status banners |

---

## 4. Typography

All public web properties use self-hosted or system fonts only — **zero Google Fonts CDN or external font requests**:

- **Display / Headings:** `Space Grotesk` (self-hosted variable WOFF2 `assets/fonts/space-grotesk-latin-wght.woff2`, SIL OFL 1.1), fallback `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`.
- **Body Copy:** System sans-serif stack (`system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`), `line-height: 1.6`.
- **Monospace / Hashes / Identifiers:** `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace` for 64-char SHA-256 commit OIDs, package IDs, CLI commands, and DNS records.

---

## 5. Vector Marks, Product Badges & Clear Space

All canonical SVGs live in [`brand/`](../brand/) (BOM-free UTF-8, LF line endings, explicit `role="img"` and `aria-label`):

| Asset | Dimensions | File | Purpose |
| --- | --- | --- | --- |
| Primary Dark Mark | `64x64` | [`brand/mark-dark.svg`](../brand/mark-dark.svg) / [`profile/assets/mark.svg`](../profile/assets/mark.svg) | Dark backgrounds, favicons, avatars |
| Primary Light Mark | `64x64` | [`brand/mark-light.svg`](../brand/mark-light.svg) | Light documentation, print, light GitHub theme |
| Horizontal Wordmark (Dark) | `420x72` | [`brand/wordmark-dark.svg`](../brand/wordmark-dark.svg) | GitHub dark theme header, dark slides |
| Horizontal Wordmark (Light) | `420x72` | [`brand/wordmark-light.svg`](../brand/wordmark-light.svg) | GitHub light theme header, PDFs |
| `Eh` Pillar Emblem | `128x128` | [`brand/pillar-eh.svg`](../brand/pillar-eh.svg) | Regulated IT Pillar lockup |
| `EyeEh` Pillar Emblem | `128x128` | [`brand/pillar-eyeeh.svg`](../brand/pillar-eyeeh.svg) | Canadian Public Observability Pillar (Maple-Iris) |
| `Eh Core` Badge | `128x128` | [`brand/eh-core.svg`](../brand/eh-core.svg) | Core appliance & mTLS control plane |
| `Eh-Ops` Badge | `128x128` | [`brand/eh-ops.svg`](../brand/eh-ops.svg) | Zero-Trust posture radar & ops hub |
| `Eh-synology` Badge | `128x128` | [`brand/eh-synology.svg`](../brand/eh-synology.svg) | Synced to `Eh-synology/assets/logo.svg` |
| `Eh-level` Badge | `128x128` | [`brand/eh-level.svg`](../brand/eh-level.svg) | Synced to `Eh-level/assets/logo.svg` |
| `Eh-unifi` Badge | `128x128` | [`brand/eh-unifi.svg`](../brand/eh-unifi.svg) | Synced to `Eh-unifi/assets/logo.svg` |
| Formal-Verification Suite Badges | `128x128` | `GraceHopper/assets/logo.svg`, `Eh-Crucible/assets/logo.svg`, `Eh-FlowMatic/assets/logo.svg` | Private high-assurance Rust &amp; Core Lean 4 badges on the Unified Chassis (`eh-core.svg` used on public org overview) |

**Unified Chassis Rule:** Every `Eh` family badge shares the identical `16,16 96x96 rx="22"` chassis geometry, `#22d3ee` stroke (`width="5"`), `#071117` fill, and upper-right `#34d399` verification beacon dot (`cx="94" cy="34"`).

**Clear Space & Minimum Size:** Maintain at least `0.25x` icon width clear space around every mark. Minimum display size: `20px` (favicon/mark), `180px` wide (wordmark). Never stretch, rotate, add drop shadows, or recolor the `EH` crossbar bridge off Cyan/Teal.

### GitHub README Dark/Light Wordmark Snippet

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/wordmark-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/wordmark-light.svg">
  <img alt="Enhanced Heuristics" src="https://raw.githubusercontent.com/EnhancedHeuristics/.github/main/brand/wordmark-dark.svg" width="380">
</picture>
```

---

## 6. Social Cards & Store Assets

- **Open Graph / Social Card (`1200x630` PNG):** Published at `https://enhancedheuristics.ca/assets/img/og-card.png`. Generated deterministically via offline Python/Pillow (never from generative image models for logo/wordmark text). Keep critical text inside a `40px` safe margin.
- **Android / Play Store (`EyeEh-Android`):** `512x512` icon and `1024x500` feature graphic using the **EyeEh** Sovereign Crimson maple-iris emblem with zero third-party vendor logos or misleading government seals.

---

## 7. Voice, Tone, Disclosures & Attribution

- **Tone:** Calm, factual, precise, and honest about operational status. Prefer plain statements of what is verified and tested over marketing superlatives.
- **Alpha Status Banner:** State clearly when a project is in active Alpha development (targeting Beta milestones in Q1 2027).
- **Bilingual Support (`EyeEh` Suite):** Public Canadian-facing **EyeEh** properties maintain parallel `en-CA` and `fr-CA` copy with idiomatic Canadian French terminology.
- **Independent Non-Affiliation Notice:** Every public site footer must note that Enhanced Heuristics and EyeEh are independent and not affiliated with any government agency or monitored vendor.
- **Protected Title Attribution Rule:** Never refer to founder Andrew D. Paolucci using the legally protected title (`e`+`ngineer`, including compound titles such as "systems" or "software" variants) in websites, documentation, metadata, commit messages, or press copy. Use plain functional descriptions such as "founder", "maintainer", "author", or "developer".
