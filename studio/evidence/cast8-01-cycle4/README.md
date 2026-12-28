# CAST8-01 EnemySpriteLayer — cycle4 (maker lane)

Date: 2026-12-28. HEAD `123a049`, cycle-2/3 + Playbook wave
uncommitted. **No git add/commit/push, no workflows/ edits, no
asset creation/edits** — existing cast_ch1 core8dir sets wired
only. Maker only; **independent QC owed** (makers never self-QC).
Ticket: `studio/evidence/cast8dir-cycle3/README.md` CAST8-01.

## What was built

- NEW `game/scripts/combat3d/enemy_sprite_layer.gd` (+`.uid` from
  import): `EnemySpriteLayer` (Node3D child of the dummy).
  - `SPRITE_SETS`: all 8 enemy core8dir sets catalogued
    (banner_warden, grave_mite, husk_runner, remnant_soldier,
    battlefield_brute, pool_acolyte, standard_remnant,
    corrupted_remnant_boss).
  - `ARCHETYPE_SPRITE` (decision recorded in code): frontline→
    remnant_soldier, rusher→husk_runner (full sets, first-fight
    attack/hurt/death read), caster→pool_acolyte, bruiser→
    battlefield_brute, boss→corrupted_remnant_boss (namesake
    idle/walk sets). banner_warden/grave_mite/standard_remnant
    reachable via per-spawn `sprite_id` override.
  - Bind validation mirrors NpcSpriteLayer: idle+walk complete
    8-dir at 256×384 (320-wide warned exception) or whole-set
    capsule fallback with `capsule_fallback:<reason>` status;
    atomic (nothing hidden before all checks pass).
  - Billboard `BILLBOARD_FIXED_Y`, alpha-scissor discard,
    priority 0, `sorting_use_aabb_center=false`, cast shadow,
    cull range, contact blob (EnvFit EF7), feet pivot (128,368)
    → node y = 176·pixel_size, ONE shared
    `pixel_size = display_height_m/384`. Layer counter-scales
    by 1/archetype-scale (dummy scale 0.9–1.9) so world
    pixel_size is shared; figure size comes from cell art.
  - Sector8 screen-relative (s=toward viewer, e=screen-right,
    parity with NpcSpriteLayer centres), 5° hysteresis past the
    22.5° boundary (contract 121 §2). Sector frozen through
    WINDUP/ACTIVE/RECOVERY/DEAD so the attack pose holds
    through the telegraph.
  - State→anim: DEAD→death, WINDUP/ACTIVE/RECOVERY→attack,
    STAGGERED/hurt-flash→hurt, moving locomotion→walk (ground
    speed sampled from dummy position delta, since main/arena
    move the dummy outside its tick), else idle. Hurt tint
    while `hurt_left > 0`.
- `game/scripts/combat3d/remnant_dummy.gd` (surgical, on top of
  cycle-2 dirty diff — checked first): `_bind_sprite()` at end
  of `_build_presentation()` (so `configure()` archetype swaps,
  incl. main's frontline→boss naming beat, rebind); capsule
  mesh + crystal dressing hidden when bound, shown on fallback;
  HP bar height rides the sprite cell when bound;
  `_refresh_sprite()` hooked into `_set_state`, hurt, revive,
  tick (incl. dead tick); death-fall rotation/raise skipped
  when bound (death anim owns the corpse); boss
  `phase_changed` → `layer.set_phase()`. New vars `sprite_id`
  (override), `sprite_display_height_m`, `sprite_status`,
  `sprite_bound()`.
- `game/scripts/main_3d.gd` (4 lines in `_spawn_enemy`): passes
  `NPC_CELL_M` (= ELYRA_DISPLAY_CELL_M 2.07 provisional) as
  `sprite_display_height_m` and optional spawn `sprite_id`
  before `configure()`. Arena path uses the layer default
  (same 2.07).
- NEW `game/tests/gdscript/test_cast8_01_enemy_sprite.gd`
  (+`.uid`): 12 tests — map coverage, all-8-sets validation +
  missing-state reporting, full-set frame counts
  (idle4/walk6/attack7/hurt2/death5 × 8 dirs, 256×384 cell),
  sector centres + hysteresis + NPC parity, dummy State-int
  parity, visual-state/anim selection incl. ticket acceptance
  (standard_remnant attack missing → idle fallback), partial
  core rejected whole, bind hides capsule/dressing + shared
  pixel_size/feet pivot/counter-scale per archetype, live
  drive through 8 sectors + walk/attack-held/hurt/death/
  revive, partial caster no-capsule-pop, capsule fallback +
  override, boss phase no-fake-swap, archetype-swap rebind.

## Decisions / honest limits

- **Partial sets bind, optional states fall back to locomotion
  anim** (attack/hurt/death absent → idle, hurt-while-moving →
  walk), recorded as `bound:<id>:missing=attack,hurt,death`.
  Rationale: audit ticket's whole-fallback reading would leave
  caster/bruiser/boss as capsules despite complete idle/walk
  8-dir art; per-state capsule pop mid-fight is worse. QC may
  overrule — status string makes the gap visible either way.
- **Boss phase visual swap: NOT done, deliberately.**
  `corrupted_remnant_boss_phases_spriteframes.tres` p2/p3 sets
  are single-direction (test asserts no `idle_<dir>` anims);
  swapping would break 8-dir facing. Phase is recorded on the
  layer; core8dir set stays bound all phases. Needs 8-dir
  phase art (CAST8-03).
- Feet baseline 368 assumed for cast_ch1 enemy atlases
  (unverified per audit); display height 2.07 provisional
  (open A/B, not locked). Boss/bruiser no longer read 1.9×/
  1.5× capsule scale — size now comes from figure-in-cell
  (unverified) + larger contact blob + HP bar placement.
- No damage-tier (≤50/≤25%) variant selection (CAST8-03),
  no telegraph-band/roof work (CAST8-06).

## Verification (maker-run, QC owed)

- `run_blazium.sh import` PASS (registers new class_name +
  .uid files; first autotest attempt without import failed to
  resolve `EnemySpriteLayer` — import-first is required after
  adding a class_name script).
- `--check-only` parse clean: enemy_sprite_layer, remnant_dummy,
  main_3d, test_cast8_01.
- Full suite `run_blazium.sh autotest` (runner save-slot
  isolation prefix active; ran parallel with other lanes):
  - Run 1: 4 FAIL — 2 mine (recovery sector not frozen →
    attack_w; revive facing expectation), 2 other-lane
    (`test_npc_lazybind_cycle4` smith weakref frees).
  - Fixed both mine (freeze sector through RECOVERY; test
    asserts revive reset facing). Run 2: **2 FAIL, both the
    same `test_npc_lazybind_cycle4` smith asserts** (in-flight
    NPC lane, untouched by this lane); **zero cast8_01 FAILs**,
    152 test scripts run, exit 1 solely from those 2.
- NOT RUN: engine capture / look verdict, device, playtest,
  listening, sprite_validator batch, overdraw profiling
  (SC1–SC3 remain NOT RUN). No visual PASS claimed.

## Verdict

CAST8-01 maker scope: **PASS (headless logic)** — enemies/boss
bind 8-dir sprites with sector/state selection and capsule
fallback; partial-state and boss-phase art gaps recorded, not
faked. Full-suite verdict: **FAIL (2 unrelated in-flight
npc_lazybind asserts)**. Independent QC: **owed / NOT RUN**.
