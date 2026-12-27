#!/usr/bin/env python3
"""Validate Eclipsia's local Muse studio, research team, hooks and milestone mirror."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / "tools/muse/agents.json"
SKILL = ROOT / ".agents/skills/eclipsia-autonomous-studio/SKILL.md"
HOOKS = ROOT / ".muse/hooks.json"
RUNNER = ROOT / "tools/muse/run-studio.sh"
MIRROR = ROOT / "tools/muse/mirror-milestone.sh"
AUTOPILOT = ROOT / "tools/muse/install-autopilot.sh"
AUTOPILOT_DOC = ROOT / "tools/muse/AUTOPILOT.md"
DOC = ROOT / "docs/MUSE_AUTONOMOUS_STUDIO.md"
AGENTS_DOC = ROOT / "AGENTS.md"

errors: list[str] = []

def fail(message: str) -> None:
    errors.append(message)

try:
    agents = json.loads(AGENTS.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as exc:
    fail(f"cannot parse tools/muse/agents.json: {exc}")
    agents = {}

allowed_keys = {"description", "prompt", "model", "effort", "tools", "disallowedTools"}
for name, spec in agents.items():
    if not re.fullmatch(r"[a-z]+(?:-[a-z]+)*", name):
        fail(f"invalid Muse agent name: {name}")
    if not isinstance(spec, dict):
        fail(f"{name}: agent definition must be an object")
        continue
    unknown = set(spec) - allowed_keys
    if unknown:
        fail(f"{name}: unsupported Muse agent keys: {sorted(unknown)}")
    for field in ("description", "prompt"):
        if not isinstance(spec.get(field), str) or not spec[field].strip():
            fail(f"{name}: missing non-empty {field}")
    for field in ("model", "effort"):
        if field in spec and not isinstance(spec[field], str):
            fail(f"{name}: {field} must be a string")
    for field in ("tools", "disallowedTools"):
        if field in spec and (
            not isinstance(spec[field], list)
            or not all(isinstance(item, str) for item in spec[field])
        ):
            fail(f"{name}: {field} must be an array of strings")

required_agents = {
    "general-purpose", "workflow-subagent", "studio-planner", "research-scout",
    "level-designer", "pixel-art-director", "gameplay-designer", "unity-engineer",
    "test-engineer", "visual-qa", "code-reviewer", "performance-engineer",
    "continuity-editor", "improvement-scout", "integrator",
    "game-benchmark-researcher", "benchmark-critic",
}
missing = required_agents - set(agents)
if missing:
    fail(f"missing required agent definitions: {sorted(missing)}")

if "game-benchmark-researcher" not in agents or "benchmark-critic" not in agents:
    fail("similar-game research and independent critic agents are required")
if not (ROOT / "docs/REFERENCE_GAME_STUDIES.md").is_file():
    fail("missing similar-game evidence/implementation ledger")
if not (ROOT / "skills/eclipsia_game_dev/reference-game-benchmarking.md").is_file():
    fail("missing reference-game benchmarking skill")


try:
    hooks = json.loads(HOOKS.read_text(encoding="utf-8"))
    session_hooks = hooks["hooks"]["SessionStart"]
    if not isinstance(session_hooks, list) or not session_hooks:
        fail("SessionStart must contain at least one hook group")
    for group in session_hooks:
        for item in group.get("hooks", []):
            if item.get("type") != "command" or not item.get("command"):
                fail("SessionStart hook must be a non-empty command hook")
            command = item.get("command", "")
            if any(token in command for token in ("curl ", "wget ", "python ", "python3 ")):
                fail("SessionStart hook must remain a small read-only inline command")
except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
    fail(f"invalid .muse/hooks.json: {exc}")

try:
    skill = SKILL.read_text(encoding="utf-8")
    if not re.search(r"(?m)^name:\s*eclipsia-autonomous-studio\s*$", skill):
        fail("Muse project skill has the wrong name or missing frontmatter")
    if not re.search(r"(?m)^description:\s*\S", skill):
        fail("Muse project skill has no description")
except OSError as exc:
    fail(f"cannot read Muse project skill: {exc}")

try:
    runner = RUNNER.read_text(encoding="utf-8")
    for flag in ("--trust-workspace", "--disable-approval", "--sandbox-network", "--max-model-steps", "--agents"):
        if flag not in runner:
            fail(f"Muse launcher is missing required flag: {flag}")
    for unsafe in ("--yolo", "--disable-sandbox"):
        if unsafe in runner:
            fail(f"Muse launcher must not use unsafe flag: {unsafe}")
    if "verify-local.sh" not in runner or "muse exec" not in runner:
        fail("Muse launcher must run Muse and the local validation pipeline")
    for remote_operation in ("git fetch", "git push", "gh pr create", "gh release"):
        if remote_operation in runner:
            fail(f"routine Muse launcher must not contact GitHub: {remote_operation}")
except OSError as exc:
    fail(f"cannot read Muse launcher: {exc}")

try:
    mirror = MIRROR.read_text(encoding="utf-8")
    for required in ('if [[ $# -ne 2 ]]', 'apksigner verify --verbose', 'gitleaks', '--draft', 'gh release create', 'refs/tags/$TAG'):
        if required not in mirror:
            fail(f"milestone mirror is missing required safety gate: {required}")
    for unsafe in ("git push --force", "git push -f "):
        if unsafe in mirror:
            fail(f"milestone mirror must never rewrite history: {unsafe}")
    if "git fetch --no-tags" not in mirror or "git merge-base --is-ancestor" not in mirror:
        fail("milestone mirror must check fast-forward ancestry before pushing")
except OSError as exc:
    fail(f"cannot read milestone mirror script: {exc}")

try:
    installer = AUTOPILOT.read_text(encoding="utf-8")
    if "Type YES to install" not in installer:
        fail("autopilot installer must ask for explicit confirmation")
    if "--uninstall" not in installer or "systemctl --user disable --now" not in installer:
        fail("autopilot installer must provide a working uninstall path")
    for unsafe in ("--yolo", "--disable-sandbox"):
        if unsafe in installer:
            fail(f"autopilot installer must not use unsafe flag: {unsafe}")
    if not AUTOPILOT_DOC.is_file():
        fail("missing tools/muse/AUTOPILOT.md")
except OSError as exc:
    fail(f"cannot read Muse autopilot installer: {exc}")

try:
    doc = DOC.read_text(encoding="utf-8")
    for phrase in ("1–64 agents", "including the lead", "1,000 child-task", "capped at 16", "shares that pool"):
        if phrase.casefold() not in doc.casefold():
            fail(f"Muse documentation missing capacity fact: {phrase}")
except OSError as exc:
    fail(f"cannot read Muse documentation: {exc}")

try:
    project_rules = AGENTS_DOC.read_text(encoding="utf-8")
    for phrase in ("Ordinary development never fetches/pushes GitHub", "launcher explicitly requests 64", "required signed APK"):
        if phrase.casefold() not in project_rules.casefold():
            fail(f"AGENTS.md missing local-first studio rule: {phrase}")
except OSError as exc:
    fail(f"cannot read AGENTS.md: {exc}")

for error in errors:
    print(f"ERROR: {error}")
print(f"{'FAIL' if errors else 'PASS'}: Muse asset validation ({len(errors)} errors)")
sys.exit(1 if errors else 0)
