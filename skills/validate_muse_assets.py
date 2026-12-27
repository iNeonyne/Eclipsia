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

def unconditional_disable_approval(script: str) -> bool:
    """True if --disable-approval appears outside an approval opt-in conditional.

    Allowed only behind an explicit opt-in, e.g.
      if [[ "${MUSE_DISABLE_APPROVAL:-0}" == "1" ]]; then ARGS+=(--disable-approval); fi
      ${MUSE_DISABLE_APPROVAL:+--disable-approval}
    A bare flag in the muse exec invocation (the old default) fails.
    """
    cond_stack: list[str] = []  # conditions of enclosing if/case blocks
    for raw in script.splitlines():
        line = raw.split("#", 1)[0] if not raw.lstrip().startswith("#") else ""
        stripped = line.strip()
        if re.match(r"(fi|esac)\b", stripped) and cond_stack:
            cond_stack.pop()
        if "--disable-approval" in line and not re.match(r"(echo|printf)\b", stripped):
            same_line_optin = bool(
                re.search(r"(?i)(approval[^\n]*(:\+|==|!=|=)|:\+[^\n]*--disable-approval|\bif\b[^\n]*approval)", line)
            )
            enclosing_optin = any("approval" in c.casefold() for c in cond_stack)
            if not (same_line_optin or enclosing_optin):
                return True
        # Track block entry after handling the line (one-liners handled above).
        m = re.match(r"\s*(?:if|elif)\s+(.*?)\s*;?\s*then\s*$", line)
        if m:
            cond_stack.append(m.group(1))
        elif re.match(r"\s*case\s+.*\bin\s*$", line):
            cond_stack.append(line)
    return False


try:
    runner = RUNNER.read_text(encoding="utf-8")
    for flag in ("--trust-workspace", "--sandbox-network", "--max-model-steps", "--agents"):
        if flag not in runner:
            fail(f"Muse launcher is missing required flag: {flag}")
    # Approval bypass is opt-in only: never required, never unconditional.
    if unconditional_disable_approval(runner):
        fail("Muse launcher must not pass --disable-approval unconditionally; gate it behind an explicit approval opt-in")
    for unsafe in ("--yolo", "--disable-sandbox"):
        if unsafe in runner:
            fail(f"Muse launcher must not use unsafe flag: {unsafe}")
    if "verify-local.sh" not in runner or "muse exec" not in runner:
        fail("Muse launcher must run Muse and the local validation pipeline")
    for remote_operation in ("git fetch", "git push", "gh pr create", "gh release"):
        if remote_operation in runner:
            fail(f"routine Muse launcher must not contact GitHub: {remote_operation}")
    # Behavioural hooks: stop-flag, lockfile, modest defaults.
    if ".eclipsia-stop" not in runner and "eclipsia/STOP" not in runner:
        fail("Muse launcher must honour a stop flag (.eclipsia-stop / ~/.config/eclipsia/STOP) and refuse to resume after an explicit stop")
    if "flock" not in runner:
        fail("Muse launcher must take a flock lockfile so runs cannot overlap")
    if not re.search(r"(CAPACITY\s*=\s*16\b|CAPACITY[^\n]*[:=]-?16\b|MUSE_EXECUTION_CAPACITY[^\n]*[:=]-?16\b)", runner):
        fail("Muse launcher default capacity must be 16 (escalate per task, not max by default)")
    if not re.search(r"(NETWORK\s*=\s*proxy-only|NETWORK[^\n]*[:=]-?proxy-only|MUSE_SANDBOX_NETWORK[^\n]*[:=]-?proxy-only)", runner):
        fail("Muse launcher default network must be proxy-only")
    if not re.search(r"(MAX_STEPS\s*=\s*60\b|MAX_STEPS[^\n]*[:=]-?60\b|MUSE_MAX_MODEL_STEPS[^\n]*[:=]-?60\b)", runner):
        fail("Muse launcher default max model steps must be 60")
except OSError as exc:
    fail(f"cannot read Muse launcher: {exc}")

try:
    mirror = MIRROR.read_text(encoding="utf-8")
    for required in ('apksigner verify', 'gitleaks', '--draft', 'gh release create', 'refs/tags/$TAG'):
        if required not in mirror:
            fail(f"milestone mirror is missing required safety gate: {required}")
    # Owner-go gate: explicit confirmation (typed milestone / owner-go token).
    if not re.search(r"(?i)(owner[-_ ]?go|ECLIPSIA_OWNER|type[^\n]*milestone|read\s+-r[^\n]*(confirm|answer|go|milestone))", mirror):
        fail("milestone mirror must require an explicit owner-go confirmation before pushing/uploading")
    # APK is optional: source-only milestones must be possible.
    if not re.search(r"(?i)(--no-apk|apk[^\n]*optional|optional[^\n]*apk)", mirror):
        fail("milestone mirror must support an optional APK (--no-apk / source-only milestone)")
    if not re.search(r"(--dry-run|DRY_RUN)", mirror):
        fail("milestone mirror must support --dry-run (no push/release calls)")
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
    if "Persistent=false" not in installer or "Persistent=true" in installer:
        fail("autopilot timer must use Persistent=false (no catch-up run after a missed day / explicit stop)")
    if "ExecStartPre" not in installer or ".eclipsia-stop" not in installer or "eclipsia/STOP" not in installer:
        fail("autopilot service must ExecStartPre-check stop flags (.eclipsia-stop and ~/.config/eclipsia/STOP)")
    for env_default in ("MUSE_EXECUTION_CAPACITY=16", "MUSE_MAX_MODEL_STEPS=60",
                        "MUSE_REASONING_EFFORT=high", "MUSE_SANDBOX_NETWORK=proxy-only"):
        if env_default not in installer:
            fail(f"autopilot service default missing: {env_default}")
    if "flock" not in installer or "digest" not in installer.casefold():
        fail("autopilot installer must mention the runner flock lockfile and digest log")
    if not AUTOPILOT_DOC.is_file():
        fail("missing tools/muse/AUTOPILOT.md")
except OSError as exc:
    fail(f"cannot read Muse autopilot installer: {exc}")

try:
    verify = (ROOT / "tools/muse/verify-local.sh").read_text(encoding="utf-8")
    if "NOT RUN" not in verify or "INCOMPLETE" not in verify or "exit 4" not in verify:
        fail("verify-local must report NOT RUN as INCOMPLETE with exit 4 (NOT RUN is not PASS)")
    if "ECLIPSIA_GAME_DIR" not in verify or "workspace/Eclipsia" not in verify:
        fail("verify-local must detect the game project in repo (game/), $ECLIPSIA_GAME_DIR and live (~/workspace/Eclipsia) layouts")
    if "verify-local.sh" not in verify.split("bash -n", 1)[-1]:
        fail("verify-local bash -n must include verify-local.sh itself")
    if "POCO" in verify or "real-device" not in verify:
        fail("verify-local must say real-device (not POCO) for device evidence gates")
    if not (ROOT / "tools/muse/tests/test-scripts.sh").is_file():
        fail("missing behavioural script tests tools/muse/tests/test-scripts.sh")
except OSError as exc:
    fail(f"cannot read verify-local: {exc}")

try:
    doc = DOC.read_text(encoding="utf-8")
    # Capacity facts: pool size + workflow cap, wording-tolerant.
    for label, pattern in (
        ("1-64 agent pool", r"1\s*[\u2013-]\s*64 agents"),
        ("including the lead", r"including the lead"),
        ("1,000 child-task workflow ceiling", r"1,?000 child-task"),
        ("workflow concurrency capped at 16", r"(capped at 16|cap of 16|16 active)"),
        ("shared pool", r"(shares that pool|share[sd]? (the|that|one) pool|shared pool)"),
        ("launcher default capacity 16", r"(default[^.\n]*\b16\b|\b16\b[^.\n]*default|launcher[^.\n]*\b16\b)"),
        ("APK optional wording", r"(?i)(--no-apk|apk[^.\n]*optional|optional[^.\n]*apk|source-only)"),
    ):
        if not re.search(pattern, doc, re.IGNORECASE):
            fail(f"Muse documentation missing capacity/APK fact: {label}")
except OSError as exc:
    fail(f"cannot read Muse documentation: {exc}")

try:
    project_rules = AGENTS_DOC.read_text(encoding="utf-8")
    for label, pattern in (
        ("ordinary development never fetches/pushes GitHub",
         r"(?i)ordinary development never (fetches/pushes|fetches|pushes)"),
        ("launcher default capacity 16",
         r"(?i)(launcher[^.\n]*default[^.\n]*\b16\b|default[^.\n]*capacity[^.\n]*\b16\b|capacity[^.\n]*default[^.\n]*\b16\b|launcher[^.\n]*\b16\b)"),
        ("APK optional wording",
         r"(?i)(--no-apk|apk[^.\n]*optional|optional[^.\n]*apk|source-only milestone)"),
    ):
        if not re.search(pattern, project_rules):
            fail(f"AGENTS.md missing local-first studio rule: {label}")
except OSError as exc:
    fail(f"cannot read AGENTS.md: {exc}")
for error in errors:
    print(f"ERROR: {error}")
print(f"{'FAIL' if errors else 'PASS'}: Muse asset validation ({len(errors)} errors)")
sys.exit(1 if errors else 0)
