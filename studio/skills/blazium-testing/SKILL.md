---
name: blazium-testing
description: >
  Testing Eclipsia on Blazium 0.9.149 (Godot 4.8 fork): gdUnit4 +
  zero-test guard, plain SceneTree headless tests, deterministic smoke
  scene, stderr scraping (never trust exit code alone), what to test
  vs leave to QC/device proof. Use when writing/running tests, wiring
  CI gates, or claiming a system works. Free/open/our-built only.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-31"}
---

# Blazium testing (Eclipsia)

Truth order: owner word > studio TRUTH.md > this skill. Chapter 1
NOT READY, Slice Proof NOT PASSED until evidence says otherwise.
A green run with 0 tests is FAIL, not PASS. Candidate ≠ done.

## State checked 2026-12-31 (re-verify, don't assume)
- `game3d/tests/` has exactly one plain test (`test_save_system.gd`,
  `extends SceneTree`). No `game3d/addons/` — gdUnit4 is **not merged**
  yet (proven in a selftest lane per CI doc; merge is coding lane's
  job, not this skill's). Check disk before claiming either exists.
- Zero-test guard exists: `Eclipsia/studio/tools/gdunit4_zero_test_guard.sh`.
- Blazium binary: `~/workspace/tools/bin/blazium` (0.9.149).

## The three layers (all three, in this order)
1. **Unit/logic tests** — save round-trip + migration, flag/quest
   evaluation, frame-data sums (startup+active+recovery vs anim
   length), dialogue choice → flag. Fast, headless, deterministic.
2. **Smoke scene** — boots → walks scripted path → interacts/dialogue
   → ATK → save → load → quit, node-state asserts, screenshot at a
   fixed camera (proof-preset tool). Catches softlocks/wiring no
   still can show. Deterministic input replay, fixed seed.
3. **Device + human** — POCO FPS/touch/thermal (perf-logger tool),
   fresh-player hook, owner verdict. Tests never substitute for
   these; report them NOT RUN until run.

## gdUnit4 rules (when merged; MIT, free)
- Tests in `game3d/tests/`, `test_*.gd`, one system per file, named
  for behaviour (`test_save_migration_v1_to_v2`), not implementation.
- Assert state, not internals: flags after dialogue, position after
  load, HP after hit — not private variable values.
- Isolated `user://test_<lane>/` dirs, wiped before/after; never
  touch the real save slot. Seeded RNG only; no wall-clock asserts.
- Scene tests: instantiate, await physics frames explicitly, free
  in teardown. No `sleep`-style waits — await signals/frames.
- Every bug fix lands with a regression test that failed first.

## Plain SceneTree tests (works today, no addon)
Pattern from `test_save_system.gd`: `extends SceneTree`, `check(name,
cond, detail)` counter, print `PASS/FAIL name`, `quit(0|1)`.
Run: `blazium --headless --path game3d --script res://tests/test_x.gd`

## Headless run rules (the traps)
- **Scrape stderr**: `SCRIPT ERROR`, `ERROR:`, `Parse Error` in output
  = FAIL even if exit code is 0. Godot headless exit codes lie.
- Headless = dummy renderer: screenshots are blank. Visual proof
  needs a real renderer (device, editor, or xvfb + OpenGL) — the
  proof-preset capture script refuses blank frames for this reason.
- Import first on clean checkout: `blazium --headless --editor --quit
  --path game3d`, then tests; missing `.godot/imported` fakes failures.
- gdlint changed files (`~/workspace/tools/bin/gdlint`); lint-clean
  is part of the gate, not cosmetics.

## CI gate chain (local-first; Actions activation is owner decision)
headless import → gdlint → gdUnit4 **with test count > 0** (zero-test
guard) → smoke scene + stderr scrape → export-debug APK → hash +
report. Each step PASS/FAIL/NOT RUN in the report; a skipped step is
NOT RUN, never silently green. QC reports pass `qc-lint` tool.

## What NOT to test here
- Look/style/feel: independent QC (≥85 visual + ≥85 style to lock,
  70–84 usable candidate, <70 redo; owner verdict final) + proof
  stills at judging size. No pixel-assert unit tests.
- FPS on desktop: llvmpipe/editor numbers are not POCO numbers.
- Third-party addon internals: test our contract with it, once,
  in the integration proof (e.g. one dialogue → flag → save/load).

## Reporting
State test count, command run, and stderr result. "Tests pass"
without a count and a command is not evidence. Maker never self-QC:
independent rerun by Mue3/non-maker before a gate moves.
