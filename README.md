# EnhancedHeuristics/.github

Organization profile, community health defaults, canonical brand SVG assets, operational handbooks, and SHA-256 GitHub Actions workflows for **[Enhanced Heuristics](https://github.com/EnhancedHeuristics)** ([enhancedheuristics.ca](https://enhancedheuristics.ca/)).

## Repository Map

| Path | Role |
| :--- | :--- |
| [`profile/README.md`](profile/README.md) | Public GitHub organization overview rendered at `https://github.com/EnhancedHeuristics` |
| [`profile/assets/`](profile/assets/) | Theme-adaptive dark/light SVG hero banners, primary mark, and self-hosted quick-nav pills |
| [`brand/`](brand/) | Official SVG marks, wordmarks, pillar emblems, and product badges (`Eh` &amp; `EyeEh`) |
| [`docs/`](docs/) | Canonical [`HARDENING_PLAYBOOK.md`](docs/HARDENING_PLAYBOOK.md), [`LANGUAGE_STANDARDS.md`](docs/LANGUAGE_STANDARDS.md), [`BRANDING_GUIDE.md`](docs/BRANDING_GUIDE.md), [`DEVELOPMENT_GUIDE.md`](docs/DEVELOPMENT_GUIDE.md), [`DEPLOYMENT_GUIDE.md`](docs/DEPLOYMENT_GUIDE.md), and [`MULTI_FRONTIER_AUDIT_2027-01-01.md`](docs/MULTI_FRONTIER_AUDIT_2027-01-01.md) |
| [`scripts/validate_repo.py`](scripts/validate_repo.py) | Standalone offline validator for community health files, BOM/LF encoding, cross-org/ID redaction, JSON/SVG/AST checks, and action SHA pins |
| [`workflow-templates/`](workflow-templates/) | SHA-pinned, `zizmor`-audited starter CI templates for Rust/Lean 4, Python/Shell, and pure-static web repositories |
| [`ISSUE_TEMPLATE/`](ISSUE_TEMPLATE/) &amp; [`PULL_REQUEST_TEMPLATE.md`](PULL_REQUEST_TEMPLATE.md) | Organization-wide issue forms and pull request checklist |
| [`SECURITY.md`](SECURITY.md), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | Default community health and coordinated vulnerability disclosure policies (`security@enhancedheuristics.ca`) |
| [`.github/workflows/`](.github/workflows/) | SHA-256 validated `Org Config CI`, `CodeQL`, and reusable issue auto-assignment workflows |

## Standards

- **64-character SHA-256 Git:** This repository uses Git's SHA-256 object format (`Git 2.41+`), BOM-free UTF-8 encoding, and Unix LF (`\n`) line endings.
- **Strict XML SVGs:** Every `.svg` under `brand/` and `profile/assets/` is validated with `xml.etree.ElementTree` in CI with zero external font or tracker references.

## License & Organization Licensing Boundary

- **This Repository (`.github`) & Open Vendor Toolkits (`Eh-synology`, `Eh-level`, `Eh-unifi`):** MIT License — Copyright (c) 2026-2027 Andrew D. Paolucci / EnhancedHeuristics.ca. See [`LICENSE`](LICENSE).
- **Platform, Hub, Formal-Verification & Public Observability Repositories (`EnhancedHeuristics.ca`, `Eh`, `Eh-Ops`, `GraceHopper`, `Eh-Crucible`, `Eh-FlowMatic`, `EyeEh`, `EyeEh-Android`, `EyeEh-deep`, `EyeEh-GovData`):** Apache License 2.0 (with repository-local `LICENSE` and `NOTICE` files).
