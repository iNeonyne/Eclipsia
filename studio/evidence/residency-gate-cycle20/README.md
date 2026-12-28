# Residency / Gate 1A — cycle 20 — 2026-12-28

Re-read `studio/CURRENT.md` (cycle-19 sync) at lane start.
No `workflows/` touched, no git, no push, no APK, no asset
deleted or repainted. Maker lane; independent code QC owed
(makers never self-QC).

## Duplicate waste: FIXED (audit hard check now PASS)

Before (log 01, this lane): audit **14/15 hard PASS**, guide
3/5, `duplicate_shipped_waste` **FAIL 12.54 MiB RGBA**
(50 groups, 3.36 MiB file bytes), static worst 959.23 MiB
WARN vs D27 ~512 guide. Note static/split grew since
cycle18 (731.23 MiB, 88 split pages) to 959.23 / 120 split
pages with cycle-19 cast integration — recorded, not this
lane's change; S2 bound unchanged 163.47.

Duplicate breakdown (enumerated this lane, shipped set):
- **30 groups / 11.25 MiB**: detailed-NPC walk frame 3
  byte-identical to frame 1 (6 NPCs x 5 authored dirs
  s/se/e/ne/n, 256x384 each).
- 14 groups / 0.875 MiB: `tex_briar_*_128` in both
  `assets/models/buildings/shared/` and
  `assets/models/registry/shared/` — both copies are
  GLB-uri referenced (buildings GLBs vs registry GLBs);
  fixing needs GLB uri rewrite, not done here.
- 5 groups / 0.35 MiB: UI `button_primary_*` =
  `button_secondary_*` (manifest-referenced convention).
- 1 group / 0.06 MiB: `icon_skill_locked` =
  `icon_ult_locked` (manifest/atlas-referenced).

Fix (zero pixel change, zero deletion):
- 6 detailed-NPC SpriteFrames
  (`game/assets/npc_detailed_ch1/spriteframes_y368/*.tres`):
  walk frame 3 now aliases the byte-identical frame-1
  texture (hash-verified per pair before aliasing; frame
  count/timing unchanged, 34 -> 29 ext_resources per set).
- `game/export_presets.cfg`: appended exclude
  `*assets/npc_detailed_ch1/sprites_y368/*_walk_*_3.png`
  so the 30 unreferenced copies no longer ship. Files stay
  on disk; if art authors a distinct frame 3, re-point the
  tres and drop the exclude.
- New test `test_residency_dup_cycle20` **PASS 3 tests /
  158 asserts** (log 03): f3 aliases f1 texture in all
  30 walk anims, no tres references `*_walk_*_3.png`,
  exclude present, frame 1 still ships.
- `test_npc_lazybind_cycle4` detailed pins updated for
  this change (204 -> 174 pages, 78.75 -> 67.5 MiB;
  measured delta exactly +174 pages / +67.500 MiB).

After (log 05): audit **15/15 hard PASS, exit 0**, guide
3/5, duplicate waste **PASS 1.29 MiB** (20 groups,
0.14 MiB file bytes; remaining = briar/UI groups above),
static worst **947.98 MiB WARN** vs ~512 guide (D27 guide,
not a hard gate; static prices every split page resident),
S2 bound 163.47 within guide, runtime credit PASS
(lossless adoption arithmetic; device proof owed).

## Frozen audit

Frozen-window method: manifest of all audit inputs
(5,452 entries: every file under `game/assets/` with
size+mtime, plus export presets, project.godot, model
catalog, and the residency/loader/authoring scripts the
audit parses) taken before (log 04) and after (log 06)
the audit rerun — **identical, 0 diff lines** (log 07).
So log 05 is a frozen-tree audit for its input set during
the audit window. This is not a whole-repo freeze and not
the Q-1 truth ladder: full Autowork suite, import,
playthrough, FPS-equivalence, device — **NOT RUN** by
this lane.

## Targeted tests (headless, maker)

- `test_residency_dup_cycle20`: **PASS 3/158** (log 03).
- `test_residency_adopt_cycle18`: **PASS 4/38** (log 02).
- `test_cast_residency_cycle12`: **PASS 9/51** (log 02).
- `test_gate_softgate_cycle18`: **PASS 4/45** (log 02) —
  D28 soft gating still green.
- `test_npc_lazybind_cycle4`: **FAIL 4 tests, 67 passing /
  24 failing asserts** (logs 02/03) — **pre-existing
  cycle-19 defect, not this lane**: far residency is
  8 pages / 48.0 MiB vs stale pin 6 / 36.0 (millow bound
  as 4th named NPC; detailed sets are unbound far, so the
  alias cannot affect the far report), and
  `ford_trader_idle_dirhalf0.png` fails to load
  (missing `.godot/imported/*.ctex`, ford stays kit body
  `residency_threaded_null`). Detailed delta itself now
  matches updated pins exactly. Fix owed by cast/
  integrator lane: re-import ford split pages + update
  named pins to 5 named NPCs. Until then NPC residency
  proof is **FAIL as stated** and no gate upgrades.

## Gate 1A criteria evidence (honest; source: doc06 §5,
## GATE-MAP, CURRENT cycle-19, this lane)

**Gate 1A: 0/2 (0/11 G1A-G, 0/7 G1A-P PASS).
Chapter 1 NOT READY. Strictly-final art: 0.**

| ID | Verdict | Evidence / blocker |
|---|---|---|
| G1 | NOT RUN | Headless route PASS 35/35 scripted (cycle10); human fresh-save + any-order NOT RUN |
| G2 | NOT PASS | D28 soft-gate test PASS 4/45 re-run this lane; POI p90 6.20 s headless (cycle16); marker-off human/open-scale cadence NOT RUN |
| G3 | NOT PASS | Every-prop matrix headless PASS (cycle16); vista fallback = G3 collision debt; device camera/frozen/QC NOT RUN |
| G4 | NOT RUN | Dual-only scope + ult floor/buffer code PASS headless; phone telegraph readability NOT RUN |
| G5 | NOT PASS | S-10 separation+UI PASS headless; S-12 reachable but no allocations/integrity pool; throttle/combat gating owed |
| G6 | NOT PASS | **This lane: residency audit 15/15 hard PASS frozen-window, duplicate fixed 12.54 -> 1.29 MiB, S2 163.47 within D27 guide; static 947.98 WARN.** Still NOT PASS: Q-1 truth ladder on frozen tree NOT RUN, FPS-equivalence NOT RUN, full suite NOT RUN this lane, ford ctex load FAIL above, device VRAM NOT RUN, independent QC owed |
| G7 | NOT RUN | APK BUILT sub-leg PASS local (cycle9, not sent); frozen export/read-back + install/smoke NOT RUN |
| G8 | NOT RUN | dp audit PASS headless simulated (cycle16); device touch/rotation NOT RUN |
| G9 | NOT PASS | Placeholder inventory PH-01..PH-20 (cycle16, QC owed); uncoached diary NOT RUN; final art 0 |
| G10 | NOT PASS | D28 soft-gating register + test PASS headless; any-order human/uncoached probe NOT RUN |
| G11 | NOT PASS | Q-14 corpus candidate (D4 ruling owed); Signature ring + cue candidate headless; unique pose missing, listening/phone NOT RUN |
| G1A-P 1 | FAIL | Placeholder-zero not met; all art candidate, strictly-final 0 |
| G1A-P 2 | NOT RUN | Production audio listening (POCO) NOT RUN |
| G1A-P 3 | NOT RUN | Phone-size readability / EF9 look verdict NOT RUN (capture PASS cycle16) |
| G1A-P 4 | NOT RUN | Device proof §9 (thermal/FPS/streaming/touch) NOT RUN |
| G1A-P 5 | NOT RUN | Q-9 final/Q-10 ASTC decision/Q-11 device residency/Q-12 Android streaming/Q-14 corpus device legs NOT RUN |
| G1A-P 6 | BLOCKED | Q-13 lower-tier; claim is 12 GB-class-first (D27), itself NOT RUN |
| G1A-P 7 | NOT RUN | Neonyne POCO playtest verdict NOT RUN |

## PASS / FAIL / NOT RUN summary

- Duplicate-waste fix + frozen-window residency audit:
  **PASS** (15/15 hard, exit 0; guide WARN static only).
- Gate 1A / G6 / Chapter 1: **NOT PASS / NOT READY**
  (0/11 G, 0/7 P) — this lane passes no criterion.
- `test_npc_lazybind_cycle4`: **FAIL** (pre-existing
  cycle-19 ford import + stale named pins, above).
- Full suite, independent QC, device/FPS/thermal/touch,
  listening, playtest, Neonyne look verdict, APK:
  **NOT RUN**.
- Owed: ford re-import + named-pin update (cast/
  integrator), briar/UI duplicate remainder (1.29 MiB,
  GLB-uri/manifest referenced — optional, under the
  2 MiB check), baked-shard retire/keep, ASTC Q-10,
  spawn-idle cap hole, damage-overlay accounting,
  Q-1 frozen truth ladder.
