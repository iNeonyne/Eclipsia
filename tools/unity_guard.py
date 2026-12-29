#!/usr/bin/env python3
"""Eclipsia Unity guard: flag outdated Unity API in C# edits.

Original Eclipsia tool, idea adapted from Danm72/ai-gamedev-kit
(MIT, https://github.com/Danm72/ai-gamedev-kit) guard hooks;
no code copied. Rules are ours, tuned for Unity 6.7 LTS / 7 beta:
look it up in the pinned version, do not guess (Playbook 146).

Usage: unity_guard.py [--strict] FILE.cs [...]
  exit 0 clean (warnings allowed unless --strict), 1 findings, 2 usage.
Hand-editing Unity YAML (.unity/.prefab/.meta/.asset) is an error:
those files are editor-owned; change them via editor/MCP/bridge.
"""
import re
import sys
from pathlib import Path

# (pattern, level, message) level: error = outdated/broken, warn = check
RULES = [
    (r"\bFindObjectsOfType\s*(<|\()", "error",
     "FindObjectsOfType is obsolete in Unity 6; use FindObjectsByType"),
    (r"\bFindObjectOfType\s*(<|\()", "error",
     "FindObjectOfType is obsolete in Unity 6; use FindAnyObjectByType/FindFirstObjectByType"),
    (r"\.velocity\b(?!\s*//)", "warn",
     "Rigidbody.velocity renamed linearVelocity in Unity 6; verify receiver type in pinned docs"),
    (r"\bApplication\.LoadLevel\b", "error",
     "Application.LoadLevel removed long ago; use SceneManager.LoadScene"),
    (r"\bnew\s+WWW\s*\(", "error",
     "WWW removed; use UnityWebRequest"),
    (r"\bInput\.(GetKey|GetAxis|GetButton|mousePosition)\b", "warn",
     "Old Input Manager API; Eclipsia uses Input System actions (touch-first)"),
    (r"\?\.\s*\w+\s*;", "warn",
     "Null-conditional on a possible UnityEngine.Object bypasses Unity fake-null; verify type"),
    (r"\bResources\.Load\b", "warn",
     "Resources.Load bypasses Addressables; content must be addressable (146 s4)"),
    (r"\bPlayerPrefs\.", "warn",
     "PlayerPrefs is not the save system; use Eclipsia save schema/migration"),
    (r"\bDebug\.Log\b", "warn",
     "Debug.Log in shipped code: gate behind dev-build/bridge flag"),
]
YAML_EXT = {".unity", ".prefab", ".meta", ".asset", ".controller", ".anim"}


def check(path: Path):
    findings = []
    if path.suffix in YAML_EXT:
        return [(0, "error",
                 f"{path.name}: Unity YAML is editor-owned, do not hand-edit; "
                 "use editor/MCP/bridge so GUIDs stay intact")]
    if path.suffix != ".cs":
        return findings
    text = path.read_text(encoding="utf-8", errors="ignore")
    # strip line comments so mentions in comments do not fire
    lines = [re.sub(r"//.*$", "", ln) for ln in text.splitlines()]
    for i, ln in enumerate(lines, 1):
        for pat, level, msg in RULES:
            if re.search(pat, ln):
                findings.append((i, level, f"{path}:{i}: {msg}"))
    return findings


def main(argv):
    strict = "--strict" in argv
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    worst = 0
    for f in files:
        if not f.is_file():
            print(f"missing: {f}")
            worst = max(worst, 1)
            continue
        for _line, level, msg in check(f):
            print(f"{level.upper()}: {msg}")
            if level == "error" or strict:
                worst = max(worst, 1)
    return worst


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
