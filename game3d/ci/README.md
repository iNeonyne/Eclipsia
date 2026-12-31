# game3d local CI (one command)

```bash
bash game3d/ci/local_ci.sh
```

Steps: engine 0.9.149 pin check → manifest/upload gate on
changed+untracked `game3d/` files → headless import + SCRIPT ERROR
scrape → gdparse own scripts + gdlint changed files → gdUnit4 suite via
`studio/tools/gdunit4_zero_test_guard.sh` (zero tests = FAIL) → boot
smoke (main scene, 90 frames) → input-replay smoke
(`tests/smoke/replay_briarford.json` against the real demo scene).
Logs/reports land in `game3d/ci-out/` (gitignored). Exit 1 if any step
FAILs; every step reports PASS / FAIL / NOT RUN.

Vendored, free/open-source ($0): gdUnit4 6.2.3 (MIT,
`addons/gdUnit4/`, dev/CI only, excluded from Android export) and
Dialogue Manager 4.3.0 (MIT, `addons/dialogue_manager/`). See
`vendor-license/ATTRIBUTION.md`.

Headless PASS = logic only. NOT RUN here: POCO install/FPS/touch/
thermal, Android export with addons, fresh-player playtest, GitHub
Actions (workflow-scope token blocker, `studio/CI-BLAZIUM.md`),
independent QC. Chapter 1 NOT READY, Slice Proof NOT PASSED.
