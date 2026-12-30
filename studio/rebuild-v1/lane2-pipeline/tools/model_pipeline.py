#!/usr/bin/env python3
"""Model pipeline interface stub — Eclipsia 3D-pixel lane (candidate).

One interface, three offline routes. Python never runs in-game; this is
pipeline-only tooling. Default is --dry-run: validate + print the exact
command, run nothing. --execute runs it (still no commit/push/spend).

Routes / input -> output / tool:
  blender : generators/<name>.py (bpy)   -> assets/models/<name>.glb
            Blender CLI headless. Hero/organic + careful low-poly.
  marmor  : generators/<name>.pipe       -> assets/models/<name>.glb
            Marmor strict eval. Single props, exact dimensions.
            (GPL tool: binary use/output fine, don't copy its code in.)
  python  : generators/<name>.py emits .pipe per seed -> seeded GLB family
            Variant families (trees/rocks). Seed recorded in ledger.

Every output must then: (1) land beside its source, (2) get a QC ledger
row (qc/qc_ledger.csv), (3) appear in the proof scene at game size,
(4) pass independent QC >=75 (style-fit <75 blocks), (5) user verdict.
Candidate != done. Budgets: see ../README.md.
"""
import argparse, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "project"
ROUTES = {
    "blender": {"src_ext": ".py", "tool_candidates": ["blender", str(Path.home() / "workspace/tools/bin/blender")]},
    "marmor": {"src_ext": ".pipe", "tool_candidates": ["marmor", str(Path.home() / "workspace/tools/bin/marmor")]},
    "python": {"src_ext": ".py", "tool_candidates": [sys.executable]},
}

def find_tool(candidates):
    for c in candidates:
        p = shutil.which(c) or (c if Path(c).exists() else None)
        if p:
            return p
    return None

def build_command(route, src, out, seed):
    tool = find_tool(ROUTES[route]["tool_candidates"])
    if route == "blender":
        return tool, [tool or "blender", "-b", "--factory-startup", "-noaudio",
                      "--python", str(src), "--", "--out", str(out), "--seed", str(seed)]
    if route == "marmor":
        return tool, [tool or "marmor", "eval", "--strict", str(src), "--out", str(out)]
    return tool, [tool or sys.executable, str(src), "--seed", str(seed),
                  "--out-dir", str(out.parent), "--emit", "pipe+glb"]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--route", required=True, choices=sorted(ROUTES))
    ap.add_argument("--input", required=True, help="generator source (.py/.pipe)")
    ap.add_argument("--output", required=True, help="target .glb under project/assets/models/")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--execute", action="store_true", help="actually run (default: dry-run)")
    a = ap.parse_args()

    src, out = Path(a.input), Path(a.output)
    errors = []
    if src.suffix != ROUTES[a.route]["src_ext"]:
        errors.append(f"route {a.route} expects {ROUTES[a.route]['src_ext']} source, got {src.suffix}")
    if out.suffix != ".glb":
        errors.append(f"output must be .glb, got {out.suffix}")
    if a.execute and not src.exists():
        errors.append(f"source not found: {src}")
    tool, cmd = build_command(a.route, src, out, a.seed)
    print(f"route={a.route} seed={a.seed} tool={tool or 'NOT FOUND (install/check PATH)'}")
    print("command:", " ".join(cmd))
    print(f"source exists: {src.exists()}  output: {out}")
    if errors:
        print("FAIL:", "; ".join(errors)); return 1
    if not a.execute:
        print("DRY-RUN PASS (nothing run). Add --execute to generate, then QC-ledger + proof it.")
        return 0
    if not tool:
        print("FAIL: tool not found"); return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(cmd)
    ok = r.returncode == 0 and out.exists() and out.stat().st_size > 0
    print("PASS" if ok else "FAIL", f"exit={r.returncode} output_exists={out.exists()}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
