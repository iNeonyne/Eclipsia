"""Run Framework V2 validators; exit non-zero on any failure.

Usage: python3 run_validators.py [greybox.json]   # 5 core validators
       python3 run_validators.py --all            # + every other validator
                                                  # script in Tools/ (QC-09:
                                                  # one command is the gate)

Isolation contract: every validator -- core (in-process) and extra
(subprocess) -- runs isolated. An import error, crash, timeout or
missing script in one validator becomes a [FAIL] line for that
validator and never masks the results of the others. (Previously a
KeyError in validate_audio aborted the whole core run, hiding the
greybox/collision/camera/combat verdicts entirely.)
"""
from __future__ import annotations

import importlib
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from validator_common import Reporter, load_data

CORE_VALIDATORS = [
    "validate_audio",
    "validate_greybox",
    "validate_collision_sorting",
    "validate_camera",
    "validate_combat",
]


# Standalone validators (own data sources, run as subprocesses so a crash
# in one cannot mask the rest). Keep in sync when adding a validator.
EXTRA_VALIDATORS = [
    "validate_dialogue.py",
    "validate_world_text.py",
    "validate_difficulty_chapter1.py",
    "validate_gate1a_geometry.py",
    "validate_level_walk.py",
    "validate_shrine.py",
    "validate_west_map.py",
    "validate_west_placeholder.py",
    "validate_candidate_integration.py",
    "validate_material_env.py",
    "validate_architecture_kit.py",
    "validate_modular_walls.py",
    "validate_no_placeholders.py",
    "validate_iso_tiles.py",
    "validate_pixel_perfect_camera.py",
    "validate_asset_naming.py",
    "validate_tiled_map.py",
    "validate_ch1_art256.py",
    "validate_env_vfx_256.py",
]

NOTABLE = re.compile(r"\[FAIL\]|\[WARN\]|\bGAP\b|Traceback|Error")


def crash_report(name: str, exc: BaseException) -> Reporter:
    report = Reporter(name)
    report.check(f"{name} validator completed without crash", False,
                 f"{type(exc).__name__}: {exc}")
    return report


def run_core(data) -> list[Reporter]:
    reports = []
    for name in CORE_VALIDATORS:
        try:
            module = importlib.import_module(name)
            reports.append(module.validate(data))
        except Exception as exc:  # import or run crash: FAIL, keep going
            reports.append(crash_report(name, exc))
    return reports


def run_extra() -> list[tuple[str, bool]]:
    here = pathlib.Path(__file__).resolve().parent
    results = []
    for name in EXTRA_VALIDATORS:
        print(f"== {name} ==")
        script = here / name
        if not script.is_file():
            print(f"  [FAIL] {name}: script missing (check not run)")
            results.append((name, False))
            continue
        try:
            proc = subprocess.run([sys.executable, str(script)],
                                  capture_output=True, text=True,
                                  timeout=300)
            output, code = proc.stdout + proc.stderr, proc.returncode
        except subprocess.TimeoutExpired as exc:
            out = exc.stdout or ""
            if isinstance(out, bytes):
                out = out.decode(errors="replace")
            output, code = out + f"\n[FAIL] {name}: TIMEOUT after 300s", 124
        except Exception as exc:
            output, code = f"[FAIL] {name}: {type(exc).__name__}: {exc}", 1
        lines = output.strip().splitlines()
        # Never truncate a FAIL/WARN/GAP/Traceback/Error line away
        # (the old last-2-lines tail hid exactly those); always show
        # the final summary line too. A FAILING validator shows its
        # full output (bounded, truncation named): several print
        # failure details without a [FAIL] tag (canvas-cap lists,
        # ASTC drift), and notable-only filtering hid the reasons.
        if code != 0:
            shown = lines[:200]
            if len(lines) > 200:
                shown.append(f"... [{len(lines) - 200} more lines "
                             f"from {name}; run it directly]")
        else:
            shown = [line for line in lines if NOTABLE.search(line)]
            if lines and lines[-1] not in shown:
                shown.append(lines[-1])
        for line in shown:
            print("  " + line)
        results.append((name, code == 0))
    return results


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--help" in argv or "-h" in argv:
        print(__doc__)
        return 0
    unknown = [a for a in argv if a.startswith("-") and a != "--all"]
    if unknown:
        # A typo'd flag must not be silently treated as a data path
        # (that ran the whole suite against a missing file).
        print(f"run_validators: unknown argument(s): "
              f"{' '.join(unknown)}", file=sys.stderr)
        print("usage: python3 run_validators.py [--all] [greybox.json]",
              file=sys.stderr)
        return 64
    run_all = "--all" in argv
    argv = [a for a in argv if a != "--all"]
    data, data_ok = None, True
    try:
        data = load_data(argv[0] if argv else None)
    except Exception as exc:  # data load failure must not mask validators
        data_ok = False
        print(f"[FAIL] greybox data load: {type(exc).__name__}: {exc}")
    reports = run_core(data)
    for report in reports:
        print(report.render())
        print()
    total = sum(len(r.checks) for r in reports)
    passed = sum(c.ok for r in reports for c in r.checks)
    ok = data_ok and all(r.ok for r in reports)
    print(f"RESULT: {'PASS' if ok else 'FAIL'} ({passed}/{total} checks, "
          f"{len(reports)} validators)")
    if run_all:
        extra = run_extra()
        for name, passed_extra in extra:
            print(f"{'PASS' if passed_extra else 'FAIL'} {name}")
        ok = ok and all(p for _, p in extra)
        print(f"ALL VALIDATORS: {'PASS' if ok else 'FAIL'} "
              f"({len(reports) + len(extra)} validators)")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
