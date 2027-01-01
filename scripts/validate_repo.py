#!/usr/bin/env python3
"""Offline repository validator for EnhancedHeuristics/.github.

Enforces community health file completeness, BOM-free UTF-8 + Unix LF encoding,
protected-title compliance, cross-org segregation, Cloudflare/D1 raw-identifier
redaction, JSON/SVG/Python AST validity (including zero runtime `assert`
invariants), workflow-template metadata, and full SHA-1 / SHA-256 GitHub
Actions pinning. Safe under both standard `python3` and `python3 -O`.
"""

from __future__ import annotations

import ast
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

REQUIRED_FILES: tuple[str, ...] = (
    ".gitattributes",
    ".gitignore",
    "README.md",
    "LICENSE",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "scripts/validate_repo.py",
    "profile/README.md",
    "profile/assets/mark.svg",
    "profile/assets/hero-dark.svg",
    "profile/assets/hero-light.svg",
    "profile/assets/nav-hub.svg",
    "profile/assets/nav-brand.svg",
    "profile/assets/nav-eyeeh.svg",
    "profile/assets/nav-deep.svg",
    "profile/assets/nav-govdata.svg",
    "profile/assets/nav-security.svg",
    "docs/BRANDING_GUIDE.md",
    "docs/DEVELOPMENT_GUIDE.md",
    "docs/DEPLOYMENT_GUIDE.md",
    "docs/HARDENING_PLAYBOOK.md",
    "docs/LANGUAGE_STANDARDS.md",
    "docs/MULTI_FRONTIER_AUDIT_2027-01-01.md",
    "brand/mark-dark.svg",
    "brand/mark-light.svg",
    "brand/wordmark-dark.svg",
    "brand/wordmark-light.svg",
    "brand/pillar-eh.svg",
    "brand/pillar-eyeeh.svg",
    "brand/eh-core.svg",
    "brand/eh-ops.svg",
    "brand/eh-synology.svg",
    "brand/eh-level.svg",
    "brand/eh-unifi.svg",
    "ISSUE_TEMPLATE/config.yml",
    "ISSUE_TEMPLATE/bug_report.yml",
    "ISSUE_TEMPLATE/feature_request.yml",
    "PULL_REQUEST_TEMPLATE.md",
    ".github/CODEOWNERS",
    ".github/dependabot.yml",
    ".github/workflows/auto-assign-issue.yml",
    ".github/workflows/ci.yml",
    ".github/workflows/codeql.yml",
)

SCANNED_SUFFIXES: frozenset[str] = frozenset({
    ".yml",
    ".yaml",
    ".json",
    ".md",
    ".svg",
    ".py",
})

SCANNED_FILENAMES: frozenset[str] = frozenset({
    ".gitattributes",
    ".gitignore",
    ".mailmap",
    "CODEOWNERS",
    "LICENSE",
})

# Explicit negative-rule / historical audit exemptions for cross-org token checks.
CROSS_ORG_EXEMPT_PATHS: frozenset[str] = frozenset({
    "docs/BRANDING_GUIDE.md",
    "docs/DEVELOPMENT_GUIDE.md",
    "docs/MULTI_FRONTIER_AUDIT_2027-01-01.md",
})

RESTRICTED_ROLE_PATTERN = "eng" + "ineers?"
PROTECTED_TITLE_RE = re.compile(
    rf"(?:(?:andrew\b|paolucci).{{0,180}}\b{RESTRICTED_ROLE_PATTERN}\b"
    rf"|\b{RESTRICTED_ROLE_PATTERN}\b.{{0,180}}(?:andrew\b|paolucci))",
    re.IGNORECASE | re.DOTALL,
)

FORBIDDEN_ORG_TOKEN = "titan" + "hold"
FORBIDDEN_ORG_RE = re.compile(FORBIDDEN_ORG_TOKEN, re.IGNORECASE)
RAW_HEX32_RE = re.compile(r"\b[0-9a-f]{32}\b", re.IGNORECASE)
RAW_UUID_RE = re.compile(
    r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
    re.IGNORECASE,
)

USES_RE = re.compile(r"^\s*-?\s*uses:\s*([^\s#]+)", re.MULTILINE)
SHA1_PIN_RE = re.compile(r"@([0-9a-f]{40})$")
SHA256_PIN_RE = re.compile(r"@([0-9a-f]{64})$")


def validate_repo(root: pathlib.Path) -> list[str]:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        target = root / rel
        if not target.is_file():
            errors.append(f"Missing required file: {rel}")
        elif target.stat().st_size == 0:
            errors.append(f"Empty required file: {rel}")

    scanned_count = 0
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts or "__pycache__" in path.parts or not path.is_file():
            continue
        if path.suffix.lower() in {".pyc", ".pyo"}:
            continue

        rel_posix = path.relative_to(root).as_posix()
        should_scan = (
            path.suffix.lower() in SCANNED_SUFFIXES or path.name in SCANNED_FILENAMES
        )
        if not should_scan:
            continue

        scanned_count += 1
        raw = path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"UTF-8 BOM detected in {rel_posix}")
        if b"\r\n" in raw or b"\r" in raw:
            errors.append(f"CR/CRLF line endings detected in {rel_posix}")
        if len(raw) > 0 and not raw.endswith(b"\n"):
            errors.append(f"Missing trailing LF newline in {rel_posix}")

        try:
            text_val = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"Invalid UTF-8 in {rel_posix}: {exc}")
            continue

        if PROTECTED_TITLE_RE.search(text_val):
            errors.append(f"Protected title violation detected in {rel_posix}")

        if RAW_HEX32_RE.search(text_val):
            errors.append(
                f"Unredacted 32-char hex identifier (Cloudflare Account/KV ID) in {rel_posix}"
            )

        if RAW_UUID_RE.search(text_val):
            errors.append(f"Unredacted UUID identifier (D1/resource ID) in {rel_posix}")

        if rel_posix not in CROSS_ORG_EXEMPT_PATHS and FORBIDDEN_ORG_RE.search(text_val):
            errors.append(f"Unauthorized cross-org reference detected in {rel_posix}")

        suffix = path.suffix.lower()
        if suffix == ".json":
            try:
                json.loads(text_val)
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON in {rel_posix}: {exc}")
        elif suffix == ".svg":
            try:
                ET.fromstring(text_val)
            except ET.ParseError as exc:
                errors.append(f"Invalid XML/SVG in {rel_posix}: {exc}")
        elif suffix == ".py":
            try:
                tree = ast.parse(text_val, filename=rel_posix)
            except SyntaxError as exc:
                errors.append(f"Invalid Python syntax in {rel_posix}: {exc}")
            else:
                for node in ast.walk(tree):
                    if isinstance(node, ast.Assert):
                        errors.append(
                            f"Forbidden runtime `assert` statement in {rel_posix}:{node.lineno}"
                        )

    wt_dir = root / "workflow-templates"
    props_files = sorted(wt_dir.glob("*.properties.json")) if wt_dir.is_dir() else []
    if len(props_files) == 0:
        errors.append("Expected at least one workflow template in workflow-templates/")

    for pfile in props_files:
        rel_pfile = pfile.relative_to(root).as_posix()
        try:
            meta = json.loads(pfile.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"Failed to read {rel_pfile}: {exc}")
            continue

        name_val = meta.get("name")
        if not isinstance(name_val, str) or not name_val.strip():
            errors.append(f"Missing or empty 'name' in {rel_pfile}")
        desc_val = meta.get("description")
        if not isinstance(desc_val, str) or not desc_val.strip():
            errors.append(f"Missing or empty 'description' in {rel_pfile}")

        slug = pfile.name[: -len(".properties.json")]
        yml_path = wt_dir / f"{slug}.yml"
        if not yml_path.is_file():
            errors.append(
                f"Missing workflow template YAML workflow-templates/{slug}.yml"
            )

    wf_dir = root / ".github" / "workflows"
    workflow_files = sorted(wf_dir.glob("*.yml")) if wf_dir.is_dir() else []
    if wt_dir.is_dir():
        workflow_files.extend(sorted(wt_dir.glob("*.yml")))

    if len(workflow_files) == 0:
        errors.append("No GitHub Actions workflow files found")

    for wf in workflow_files:
        rel_wf = wf.relative_to(root).as_posix()
        text = wf.read_text(encoding="utf-8")
        if FORBIDDEN_ORG_RE.search(text):
            errors.append(f"Cross-org reference detected in workflow {rel_wf}")

        for match in USES_RE.finditer(text):
            ref = match.group(1).strip("'\"")
            if FORBIDDEN_ORG_RE.search(ref):
                errors.append(f"Cross-org action reference in {rel_wf}: {ref}")
            if ref.startswith("EnhancedHeuristics/.github/"):
                if not SHA256_PIN_RE.search(ref):
                    errors.append(
                        f"Org reusable workflow must pin 64-char SHA-256 in {rel_wf}: {ref}"
                    )
            else:
                if not SHA1_PIN_RE.search(ref):
                    errors.append(
                        f"Third-party action must pin 40-char SHA-1 in {rel_wf}: {ref}"
                    )

    if not errors:
        print(
            f"All EnhancedHeuristics/.github checks passed "
            f"({len(REQUIRED_FILES)} required files, {scanned_count} text files, "
            f"{len(props_files)} workflow templates, {len(workflow_files)} workflows)."
        )
    return errors


def main() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    errors = validate_repo(repo_root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(
            f"Validation FAILED with {len(errors)} error(s).",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
