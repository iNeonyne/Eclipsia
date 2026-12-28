# Residency adoption prep — cycle16 — 2026-12-28

Lane scope: adoption plan + dry-run integrator only. No git
add/commit/push, `workflows/` untouched, **no shipped asset
adoption**: nothing copied into `game/assets/` (dest dir still
absent, log 00b), no `.import` written, `export_presets.cfg` /
`project.godot` / loaders read-only inputs, adapter flag still
default-off. Adoption itself needs Neonyne's explicit go.

## Verdict: adoption is ready to execute, residency still FAIL

Dry-run integrator **19/19 PASS** (log 02), its tests **9/9 PASS**
(log 01), cycle14 split re-verify **PASS 0 failures** (log 03),
sources unchanged since the split (36/36 hash-match — no re-split
needed today). Current audit unchanged: **15/20, worst resident
914.23 MiB vs 256 max-safe, oversize 36, duplicate waste 48.54,
credit inactive. G6 FAIL, Gate 1A 0/2, Chapter 1 NOT READY.**

Built: `game/tools/residency_adopt_dryrun.py` (+
`game/tools/tests/test_residency_adopt_dryrun.py`). It refuses
`--apply` and refuses `--json-out` inside `game/assets`; every
number below is parsed/computed from the cycle14 manifest,
planner/adapter source, `export_presets.cfg`, and
`residency_audit.collect()` rows — none restated by hand.
Machine-readable plan: `adoption_manifest.json` (placement map,
sidecars owed, exclude additions, gid registration map,
projection).

## Recommended adoption scope: cast + Elyra-body only

| Family | Groups | Split pages | Split MiB | Registerable today | Place? |
|---|---:|---:|---:|---|---|
| cast | 34 | 68 | 498.00 | yes (`cast:<set>:<state>`) | **yes** |
| elyra-body | 12 | 20 | 117.00 | yes (`elyra:<action>`) | **yes** |
| elyra-shards (baked) | 12 | 22 | 129.00 | **no gid in planner** | no — see below |
| boss-phases | 2 | 2 | 18.00 | **no gid in planner** | no — see below |
| **Recommended total** | **46** | **88 PNG + 46 .tres** | **615.00** | | |
| Full (all families) | 60 | 112 PNG + 60 .tres | 762.00 | 14 gids refused | |

Why not full: `register_group()` refuses unknown gids
(`group_rgba_mib() < 0`), and `boss-phase:*` / `elyra-shards:*`
have no planner rows — placing them ships pages the bound cannot
account. Boss phases are not bound today (`BOSS_PHASES_PATH`
recorded only); baked shards are the non-default fallback
(per-crystal is default) and their dir-halves are byte-identical
to each other, so adopting them re-imports duplicate waste
(full-scope dup 42.54 vs recommended 12.54 MiB, below). Both
families' sources still leave the shipped set via export
excludes; their split copies stay in cycle14 evidence until a
planner row + loader decision lands. **Decision owed from
Neonyne:** retire the baked-shard fallback (then exclude is
final) or keep it (then shards need planner gids + costs, and
the identical-halves waste needs a dedupe answer first).

## Audit credit projection vs 256 (log 02, computed)

Transform: 36 superseded whole pages (798.00 MiB shipped) out,
split pages in. S2 runtime bound 54 + 72 + 37.47 = **163.47 MiB,
headroom 92.53 vs 256** (ASTC4 arithmetic 40.87).

| Check (audit as coded) | Today | A: adopt, flag off | B: +flag on, lossless | C: +ASTC allowlist |
|---|---|---|---|---|
| `shipped_page_le_2048` | FAIL 36 | **PASS 0** | PASS | PASS |
| `worst_resident_le_hard/target` (static) | FAIL 914.23 | FAIL 731.23* | FAIL 731.23* | FAIL 731.23* |
| `duplicate_shipped_waste_le_2mib` | FAIL 48.54 | FAIL 12.54* | FAIL | FAIL |
| `runtime_bound_lossless_le_hard` | PASS 163.47 | PASS | PASS | PASS |
| `runtime_credit_active` | FAIL | FAIL | **FAIL** | PASS |

\* recommended scope; full scope: static 878.23, dup 42.54.

Three traps this projection exists to document:

1. **Static worst never passes by adoption.** The audit prices
   every shipped split page as always-resident (731.23 =
   914.23 − 798 + 615). Green requires an audit-semantics
   decision: credit the bounded runtime (S2) in place of the
   static sum once flag-on + frozen rerun + device proof exist.
   Until then max attainable is 17/20 (oversize + credit), with
   static×2 and duplicate still FAIL. Duplicate 12.54 remaining
   is shared-canonical/UI/detailed-NPC waste — separate tickets,
   not this adoption.
2. **Flag-on lossless does not credit as coded.**
   `runtime_credit_active` requires a non-empty
   `ASTC_ALLOWLIST_PREFIXES`. Under D23 lossless S2 already fits
   256, so the integrator must either (a) update the audit to
   credit lossless when split adopted + flag on + loaders
   rewired (recommended; ASTC stays a separate Q-10 device/look
   gate), or (b) flip ASTC allowlist + mode=2 imports — not
   recommended as a shortcut around the device gate.
3. **ProjectSettings flip alone is invisible to the audit.** It
   parses only `DEFAULT_ENABLED` in the adapter source. Flip
   the const (or teach the audit to read
   `eclipsia/cast_residency_enabled`) — a settings-only flip
   would run flag-on while the audit still reports credit
   inactive, or worse, mask a flag-off tree.

## Adoption steps (in order, after Neonyne go)

1. **Freeze + re-verify.** Frozen tree; rerun
   `residency_adopt_dryrun.py` (staleness check fails the lane
   if any source page moved since cycle14 — then re-split via
   `page_split.py`, never adopt stale pages) and
   `page_split.py verify`.
2. **Place files.** Copy recommended scope from
   `studio/evidence/residency-cycle14/split/` to
   `game/assets/characters/split/` (88 PNG + 46 .tres; exact
   map in `adoption_manifest.json:placement`). `.tres`
   ext_resources already point at `res://assets/characters/split/`
   (verified, log 02). No name collisions (dest dir absent).
3. **Generate `.import`.** `game/tools/run_blazium.sh import`
   (headless `--import`). 88 sidecars owed, params must read
   `compress/mode=0`, `mipmaps/generate=false` (manifest
   proposal; audit `pixel_lossless_mode0` /
   `pixel_mipmaps_off_2d` enforce). No importer defaults in
   `project.godot`, so verify every generated sidecar; fix
   `[params]` only + reimport on mismatch. **Never hand-write
   `uid=` / ctex paths** — engine-generated. Review the whole
   import diff: a cold import also generates sidecars/`.uid`
   tree-wide; only the split set is this lane's.
4. **Export excludes.** Append the 10 verified additions
   (`adoption_manifest.json:export_excludes_proposed_additions`)
   to `exclude_filter` in `game/export_presets.cfg`: cast
   `*_cast8dir/_core8dir` atlas+tres, boss phases atlas+tres,
   Elyra `atlas/elyra_*_body.png`, `shards/elyra_*_shards.png`,
   body/shards spriteframes. Proven: cover all 50 superseded
   files, match no split destination, match no unintended
   shipped texture, and spare `crystal_shard_2d.png`
   (per-crystal live page). idle8dir duplicates (22 files) are
   already excluded — no action. Excludes land **with** the
   loader rewire (step 5) in one integrator change: excluding
   first breaks flag-off legacy loads, rewiring first without
   excludes leaves residency unmoved.
5. **Loader rewire (the real work — not a registration one-liner).**
   - Enemy (`enemy_sprite_layer.gd`): today one
     `page:full8dir/core8dir:<id>` group + one SpriteFrames
     holding all states; `validate_frames()` requires idle+walk
     in the same frames, so a per-state `.tres` fails
     validation as-is. Rewire to state-aware bind: acquire
     `cast:<set>:idle` at bind, swap acquire/release on visual
     state change (walk/attack/hurt/death), prefetch on
     aggro/windup; per-state validation replaces whole-set.
   - NPC (`npc_sprite_layer.gd`): same shape — named cast
     idle/talk swap (`cast:<id>:idle|talk`); `_validate_frames`
     sector8 branch expects idle+talk together today.
     Detailed-NPC sets have no split/planner state rows yet
     (hole unchanged; `page:detailed_npc` 12 MiB stands).
   - Elyra (`elyra_hd2d_controller.gd`): `_page()` acquires a
     `Texture2D` per action; split output is SpriteFrames over
     two half textures — type mismatch. Route anims from the
     split `.tres` (or register halves under one gid with an
     adapter multi-path extension); attack_sword/scythe alias
     `.tres` keep their speeds over canonical dual pages.
   - Damage-overlay pages still have no planner cost (flag-on
     skip + flag stands until costed).
6. **Flag flip.** `DEFAULT_ENABLED := true` in
   `cast_residency_adapter.gd` (see trap 3), plus `main_3d.gd`
   call sites owed since cycle12: `prefetch_residency()` on
   spawn/aggro, `request_encounter()` at encounter composition,
   adapter `poll()` tick. Rollback = const back to false
   (legacy whole-page path must stay intact until excludes
   land — after excludes, rollback also reverts step 4).
7. **Audit credit update** per trap 1/2 decision, then
   frozen-tree audit rerun: expect oversize PASS, credit PASS
   (lossless path), static/duplicate FAIL until their own
   decisions/tickets. Report the count honestly; do not claim
   G6 on projection.
8. **Proof.** Targeted residency suites + full Autowork,
   independent code QC (makers never self-QC), device
   VRAM/FPS/thermal/touch, Neonyne look verdict. ASTC Q-10
   remains its own gate if pursued for headroom.

## Addendum: budget moved mid-lane (D27, 512 MiB)

During this lane a parallel lane landed D27: max-safe raised
256 → **512 MiB** in `residency_audit.py` + planner
`cast_residency.gd` (caps 54/72/37.47 unchanged). This plan's
projection was tasked vs 256 and stands as computed; vs 512
every conclusion is unchanged: static worst 731.23
(recommended) / 878.23 (full) still FAIL, S2 163.47 headroom
348.53, oversize/dup/credit traps identical, audit rerun at
512 still **15/20 FAIL** (log 05). The dry-run integrator's
`MAX_SAFE_MIB = 256` is the tasked projection anchor — update
it to parse the planner const when the integrator next touches
it, so the two cannot drift silently again.

## PASS / FAIL / NOT RUN

- Dry-run integrator 19/19, tests 9/9, split verify PASS:
  **PASS** (logs 01–03). Loader reference inventory: log 04
  (16 sites; cast tres in enemy/NPC layers, crystal shard page
  live, boss phases unbound).
- Residency audit today: **FAIL 15/20** (914.23 vs 256,
  oversize 36, dup 48.54, credit inactive). **G6 FAIL.**
- Adoption, `.import` generation, export excludes, loader
  rewire, flag flip, audit-semantics change, frozen rerun,
  device/APK/playthrough/listening/look verdict: **NOT RUN** —
  all gated on Neonyne go + scope decision above. Independent
  code QC: **owed**.

## Logs

`logs/00-porcelain-count-before.txt`,
`00b-split-dest-absent.txt`, `01-tests.txt`, `02-dryrun.txt`,
`03-page-split-verify.txt`, `04-loader-references.txt`,
`05-residency-audit-current.txt` (15/20 at D27 512),
`adoption_manifest.json`. Nothing staged/committed/pushed by
this lane; porcelain 601 → 624 under parallel lanes
(`export_presets.cfg`/`project.godot` modifications are
theirs, not this lane's).
