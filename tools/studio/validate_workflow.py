#!/usr/bin/env python3
"""Validate Eclipsia's studio entry points and their local Markdown links."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

REQUIRED_FILES = (
    "AGENTS.md", "README.md",
    "docs/docs/00_MASTER_GDD.md", "docs/docs/01_LORE_WORLD_BIBLE.md",
    "docs/docs/02_STORY_BIBLE.md", "docs/docs/03_GAMEPLAY_SPEC.md",
    "docs/docs/04_ART_ASSET_BIBLE.md", "docs/docs/05_TECHNICAL_DESIGN_UNITY.md",
    "docs/docs/06_ROADMAP_AND_ACCEPTANCE.md",
    "studio/00-CHARTER.md", "studio/01-ORG-AND-LEADS.md",
    "studio/02-OPERATING-LOOP.md", "studio/04-GATES-AND-QC.md",
    "studio/05-TICKET-SYSTEM.md", "studio/WORKFLOW-INDEX.md",
    "studio/WORKFLOW-ARCHITECTURE.md", "studio/CURRENT.md",
    "studio/STATUS.md", "studio/CHANGELOG.md",
    "workflows/README.md", "workflows/ROUTER.md",
    "workflows/BOUNDARIES.md", "workflows/find_playbook.py",
    "workflows/roles/README.md", "workflows/tools/README.md",
)
LINK_CHECK_FILES = (
    "AGENTS.md", "README.md",
    "studio/WORKFLOW-INDEX.md", "studio/WORKFLOW-ARCHITECTURE.md",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def collect_required_file_errors(root: Path, required=REQUIRED_FILES) -> list[str]:
    return [f"Missing required file: {p}" for p in required if not (root / p).is_file()]


def _local_target(root: Path, source: Path, raw_target: str) -> Path | None:
    target_text = raw_target.strip().split(maxsplit=1)[0].strip("<>")
    parsed = urlsplit(target_text)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    return (source.parent / unquote(parsed.path)).resolve()


def collect_markdown_link_errors(root: Path, relative_paths) -> list[str]:
    errors: list[str] = []
    resolved_root = root.resolve()
    for relative in relative_paths:
        source = (root / relative).resolve()
        if not source.is_file():
            continue
        if resolved_root not in source.parents:
            errors.append(f"{relative}: source escapes repository root")
            continue
        content = source.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(content):
            raw_target = match.group(1).strip()
            target = _local_target(root, source, raw_target)
            if target is None:
                continue
            if resolved_root not in target.parents and target != resolved_root:
                errors.append(f"{relative}: link escapes repository: {raw_target}")
            elif not target.exists():
                errors.append(f"{relative}: broken local link: {raw_target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--links", action="store_true", help="check local links in entry-point files")
    args = parser.parse_args()
    root = args.root.resolve()
    errors = collect_required_file_errors(root)
    if args.links:
        errors.extend(collect_markdown_link_errors(root, LINK_CHECK_FILES))
    if errors:
        print(f"Studio workflow validation: FAIL ({len(errors)} issue(s))")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Studio workflow validation: PASS ({len(REQUIRED_FILES)} required files)")
    if args.links:
        print(f"Local Markdown links: PASS ({len(LINK_CHECK_FILES)} entry-point files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
