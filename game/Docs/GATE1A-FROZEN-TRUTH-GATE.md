# Gate 1A frozen-tree truth gate — checklist (QA, 2026-12-26)

Purpose: one repeatable procedure whose result can be quoted as gate
evidence. Anything run on a moving tree is a snapshot, not a verdict.
Skills: `game_making_workflow` (QA team, maker ≠ checker, frozen
revision review), `eclipsia_game_dev` (Gate 1A split, candidate ≠
final, POCO budgets). No APK/publish/GitHub/delete in this procedure;
APK/device steps need Neonyne's explicit go.

## Current snapshot (NOT a gate verdict)

2026-12-26 ~14:56 UTC, tree stamp `cb1fbbc8faef5a1e` (3,055 files),
`python3 Tools/run_gate.py --fast`: **RED (partial)** — validators
**21/22** (only `validate_asset_naming.py` 8/9: 10 unregistered
cast256 sheets), benchmark **27 PASS / 10 WARN / 4 FAIL**, negative
tests PASS, self-tests skipped (`--fast`). Stamp held during that run,
but parallel teams were editing before/after, so this is not frozen
evidence. Prior QA round (`QA-CH1-VERDICT-20261226.md`): self-tests
26/27 (`VisualKeySelfTests` regression), texture-memory FAIL,
accessibility text FAILs. **Gate 1A (1A-Greybox and 1A-Production):
not passed.**

## Freeze protocol (coordinator owns)

1. Announce freeze window; all implementer/art/level tickets stop
   writing `Assets/`, `Tools/`, `ProjectSettings/`, `Packages/`,
   `Maps/`. Docs-only edits may continue but are recorded.
2. Record stamp: `python3 Tools/run_gate.py --stamp-only`.
   Known stamp blind spots (do not over-claim): `Docs/`, `Maps/`,
   `ArtSource256/` and handoff doc 04/06 (read by the benchmark) are
   outside the stamp. Freeze them by instruction; note their mtimes
   in the gate report. Ticket: extend stamp scope (QA-owned).
3. Run the full gate, never `--fast`, for a verdict:
   `python3 Tools/run_gate.py --json` (validators `--all` 22 +
   benchmark + negative unittest + Roslyn/Mono self-tests).
   Exit 0 GREEN / 2 GREEN-WITH-GAPS / 1 RED / 3 UNFROZEN.
   Exit 3 = discard as evidence, re-freeze, rerun. `--fast` can
   never produce plain GREEN by design.
4. Mutation spot-check (per workflow §5): `run_gate.py --self-test`,
   `validate_pixel_perfect_camera.py --self-test`,
   `validate_material_env.py --self-test`, naming prune self-test —
   a green suite that cannot go red proves nothing.
5. Independent reviewer (≠ makers) reads the JSON + notable lines;
   WARN/GAP lines are never truncated away. Verdict recorded with
   stamp, date/time, suite counts in PROGRESS/CHANGELOG + doc 06.

## Gate 1A acceptance checklist (all must hold)

Static/headless (truth gate):
- [ ] Full `run_gate.py` exit 0 on a frozen tree (stamp before=after)
- [ ] Validators 22/22 (naming: cast256 registered/renamed to standard)
- [ ] Benchmark 0 FAIL (8-dir cast, Elyra/cast final, VFX final, POCO)
- [ ] Self-tests all suites green (VisualKey regression fixed)
- [ ] Placeholder inventory zero for 1A-Production
      (`validate_no_placeholders.py` in `--all` since 2026-12-26)

In-engine / playtest (script pass ≠ feel):
- [ ] Unity EditMode/PlayMode actually run in-engine (today compile-only)
- [ ] Independent QC: cast side-by-side (white/marble/dark/battlefield,
      phone size), sorting/collision walk-test, telegraph measurement
- [ ] Uncoached/blind playtest of Ch.1 spine + branches, diary filed
- [ ] Accessibility: HUD/dialogue text ≥ floors, colour-blind simulation

Device (Neonyne APK go required; POCO X6 Pro is test target):
- [ ] Fresh packaging proof on the frozen tree (no stale proof APK)
- [ ] Texture-memory/compression decision landed + residency measured
      (today: 1,790 MiB RGBA32 if all Resources resident — FAIL)
- [ ] 15–20 min thermal soak, sustained 120 FPS render / 60 Hz sim
- [ ] Touch/HUD verdict, audio speaker/headphone mix, streaming hitch

Release identity (prepare-only until Neonyne gates):
- [ ] Icon pick + Unity slots, package-id confirm, keystore plan,
      debug-console removal, credits/privacy/changelog artefacts
      (`RELEASE-PLAN-CH1.md`)

## Ranked blockers → next tickets (owner / acceptance)

1. **POCO proof absent + texture memory** (Release/QA; needs Neonyne
   APK go). Ticket A: texture trim/pack/ASTC decision + residency
   proof. Ticket B (after go): frozen packaging + soak/touch/audio.
2. **cast256 unregistered (naming red) + benchmark blind to it**
   (Art/Integrator + QA). Rename/register 10 sheets to CHAR_256
   standard with real metas, integrate, independent QC; QA then
   extends benchmark directional scan — presence ≠ pass.
3. **Elyra/cast + VFX final grading FAIL** (Art/VFX + independent QC).
   Full action sets, cast side-by-side, VFX re-QC + telegraphs.
4. **VisualKeySelfTests regression 26/27** (Level/Visual). Fix lane
   tiles at 54,19 / Veywatch ridge; rerun full self-tests frozen.
5. **No in-engine PlayMode / uncoached playtest** (QA/Playtester).
6. **Accessibility text sizes + colour-blind sim** (UI).
7. **Release identity** (Release; Neonyne gates: icon, package id,
   keystore, publish). Iso-tile transition GAP (20/pair) and
   architecture-kit 15 art_needed ride with art tickets, not blockers
   to a greybox verdict but block 1A-Production polish claims.
