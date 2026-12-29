# Elyra integration prep — cycle21 (read-mostly, NO game edits)

Date: 2026-12-28. **Prep only.** Nothing in `game/` was edited, copied,
or deleted by this lane; no git/commit/push; `workflows/` untouched.
Candidate art remains candidate: Neonyne look/identity verdict owed,
strictly-final art = 0, asset adoption needs explicit go.

## Deliverables (this folder only)

- `integrate_elyra_cycle21.py` — audit + dry-run + staging packer.
  Default writes only this folder. `--stage staged` packs candidate
  cell composites into game-relative paths under `staged/` and
  pixel-verifies every staged cell. `--apply` is hard-gated (real
  cycle21 tree + look verdict + asset go + all-PASS criteria file)
  and was **refused** in testing (`logs/apply-refused.log`).
- `dry-run-report.md/.json` — wiring audit, per-state checks, frame/
  fps/duration/planner deltas, residency arithmetic, current-page
  hashes (rollback reference), verdicts.
- `REPLACE-LIST.md` — exact replace / regenerate / keep / code-edit
  list generated from the candidate tree actually scanned.
- `CRITERIA.md` — independent validator / artist / integrated gates.
- `REMAP.md` — QC frame-count remap (runtime walk4/hurt3/attack4 vs
  candidate 8/4/6 vs workflow 121 walk6/hurt2/attack5-6) + death
  conflict (runtime 8dir×4 vs workflow 121 §3 `s`-only+fade).
- `staged/` — packed proof set (whole atlas + dir-half pages + .tres).
- `logs/` — command logs.

**Candidate status at run time:** `../elyra-cycle21/` appeared during
this lane and the artist lane kept rebuilding it (builder spec:
idle 4 / walk 8 / attack 6 / hurt 4 × 8 dirs, cycle20 layout).
Proxy proof on cycle20: **42 PASS / 1 WARN (idle f3==f1) / 0 FAIL**,
staged 18 files pixel-verify PASS (`logs/dry-run-stage-proxy.log`).
Cycle21 snapshot: 43 PASS / 0 WARN / 0 FAIL **but frozen-window
FAIL** (348 PNGs changed during the run; staged walk cells raced
the rebuild) → dry-run verdict **NOT RUN** until re-run on the
settled tree (`logs/dry-run-stage-cycle21.log`). The packer now
hashes the candidate before/after and refuses to call a moving
tree PASS. `staged/` currently holds that raced cycle21 pack —
regenerate it in the frozen re-run, do not apply from it.

## How Elyra sprites are wired today (audit)

- Entry: `game/scripts/main_3d.gd` `_hook_elyra_hd2d()` dynamically
  loads `game/scripts/hd2d/elyra_hd2d_controller.gd`, sets
  `display_height_m` (2.07 m cell, NPC parity), `bind_player()`.
  The 2D `scripts/elyra.gd` PixelLab `.tres` path is legacy, not the
  main-scene visual; its PNGs are export-excluded.
- Body layer: ONE `AnimatedSprite3D` FIXED_Y billboard, alpha-scissor,
  feet pivot (128,368) on node origin, own clock (sprites paused,
  phase preserved across switches). SpriteFrames are **code-built**:
  resident actions merged at `build()` from per-action dir-half split
  `.tres` (`assets/characters/split/elyra_<action>_body_dirhalf_*`,
  half0 = s/se/e/ne, half1 = n/nw/w/sw, col=frame, row=dir), acquired
  as `elyra:<action>` groups through the residency adapter (default
  ON since cycle18). Streamed actions load on combat entry / on
  demand and release on exit.
- Actions (ACTION_SPEC frames/fps/loop): resident idle 4/6, walk 4/8,
  run 4/12, dash 3/14, hurt 3/10, talk 4/6, kneel 3/6; streamed
  attack_dual 4/14, attack_sword 4/11, attack_scythe 4/9 (both alias
  the dual pages, own `.tres` speeds), ultimate 6/10, death 4/6.
  12 actions × 8 dirs = 96 anims, cell 256×384.
- Shard layer: 12 per-crystal `Sprite3D` nodes (default ON) posed
  from `elyra_ch1/elyra_shard_forms.json` (376 entries × 12) +
  `crystal_shard_2d.png`, depth-sorted per crystal. Baked shard
  sheets are flag-off/dev fallback only.
- Export: whole body atlas pages, baked shard pages, and both
  `elyra_ch1/*.tres` spec mirrors are export-excluded; split halves
  ship. `.import` today: lossless, `mipmaps/generate=false`.
- Layers: runtime has body + crystals + contact blob only. There is
  **no** scarf/halo/core/weapon runtime layer, no halo-stage (H0–H4)
  resolver, and D1/D2 damage pages don't exist (fallback to base).
  Candidate 5-layer split is authoring evidence; composite-first is
  the integration route. Layered runtime would be a new decision
  (5 billboards, sorting offsets, 5× residency groups, alpha-scissor
  seams) — not prepped here beyond naming it.

## What cycle21 (idle4/walk8/attack6/hurt4) changes

| action | frames | planner MiB | class | duration @kept fps |
|---|---|---|---|---|
| idle | 4→4 | 12→12 | resident | 0.667→0.667 s |
| walk | 4→8 | 12→24 | resident | 0.500→1.000 s |
| hurt | 3→4 | 9→12 | resident | 0.300→0.400 s |
| attack_dual (+sword/scythe alias) | 4→6 | 12→18 | streamed | 0.286→0.429 s |

- Resident body RGBA 75→90 MiB; all-loaded body 117→138 MiB;
  baked-fallback resident 138→153 MiB (shard pages unchanged, hurt
  shard sheet still 3f and clamps). Dir-half pages stay ≤2048
  (walk half 2048×1536 is the widest). Masters/layers never ship.
- Planner: loco idle+walk+run = 48, +ultimate 18 = 66 vs
  `ELYRA_CAP_RGBA_MIB` 54 — cap/S2 arithmetic decision owed
  (D27 ~512 MiB guide is not a hard gate; S2 would rise
  163.47→175.47 if cap follows). `ELYRA_ACTION_RGBA_MIB` walk/hurt/
  attack entries must move with the pages or the audit prices lies.
- Shard metadata: 376 entries encode old frame counts; walk/attack/
  hurt poses must be re-authored/extended or explicitly clamped
  (controller clamps idx to ACTION_SPEC, so stale metadata silently
  reuses early poses on new frames — visible, not an error).
- No candidate states for run/dash/talk/kneel/death/ultimate (and
  sword/scythe share dual): those pages stay, mixed look accepted
  explicitly or sets owed. Talk→idle baked-shard alias unchanged.
- Decisions owed before apply (CRITERIA.md §2): D24 idle crystals=0
  vs 12 runtime crystals in idle; baked attack daggers vs crystal
  assembly; baked H0 halo vs H0–H4 overlay; fps for walk/attack/hurt.

## QC conflicts that block a naive drop-in (REMAP.md)

- Frame counts: runtime walk4/hurt3/attack4 ≠ candidate 8/4/6 ≠
  workflow 121 §3 proposal walk6/hurt2/attack-light5/heavy6.
  Integrator must remap (options A adopt / B downsample / C 121,
  with frame-index tables + fps decisions) — not silently stretch.
- Death: runtime `death_<dir>` 8dir×4 (validator cycle19: no
  exception) vs workflow 121 §3/120 §6.2 `s`-only+fade subset.
  Candidate has no death; current art stays; s-only death must
  never be dropped in without the code/planner/validator remap.

## Verdicts (honest)

- Wiring/residency/page-split audit vs on-disk tree: **PASS**
  (parsed from controller/planner/adapter/export presets, not restated)
- Dry-run checks + staged pack pixel-verify (cycle20 PROXY):
  **PASS** 42/1 WARN/0 FAIL — pipeline proof only
- Dry-run against finished cycle21 tree: **NOT RUN** (snapshot
  43 PASS but candidate not frozen; re-run owed on settled tree)
- Frame-count remap + death-direction conflict: **FAIL as-is /
  decision owed** (REMAP.md; integrator must remap, death excluded)
- Validator `--tier elyra` on cycle21: **NOT RUN** by this lane
- Artist look/identity (Neonyne): **NOT RUN / owed**
- Integrated in-engine, device, playtest, listening: **NOT RUN**
- Independent code QC of this script: **NOT RUN** (owed; maker ≠ QC)
- Apply into `game/`: **NOT RUN** (refusal path tested, PASS)
