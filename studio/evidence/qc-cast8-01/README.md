# CAST8-01 EnemySpriteLayer — independent QC

Date: 2026-12-28. QC made none of this. Repo read-only except this
evidence file; no git add/commit/push, no code/asset edits.
Maker evidence: `studio/evidence/cast8-01-cycle4/README.md`;
ticket: `studio/evidence/cast8dir-cycle3/README.md` CAST8-01;
contract: `workflows/121-hd2d-sprite-cast-contract.md`.
Working tree is a multi-lane dirty tree (remnant_dummy/main_3d also
carry CAST8-06 HP-bar, windup-failsafe and displacement changes —
not CAST8-01 scope, not judged here).

## Verdict

**CAST8-01 maker scope: PASS (headless logic)** — ticket acceptance
met (anim per sector/state for a full set + partial-id fallback),
with P2/P3 findings below that do not block the ticket.
**Contract 121 §3/§8 completeness: FAIL / missing content** for
caster/bruiser/boss states and boss cell (art gaps, honestly
recorded by maker; see partial-set ruling).
**Full suite: FAIL — 2 asserts, both the known in-flight
`test_npc_lazybind_cycle4` smith weakref frees, zero cast8_01
fails** (separate lane, noted not counted against CAST8-01).
Look/device/playtest/listening/capture: **NOT RUN**, no visual
PASS claimed. SC1–SC3 remain NOT RUN.

## Verified (file:line)

- **Archetype map**: `enemy_sprite_layer.gd:76-109` catalogues all
  8 core8dir sets; `ARCHETYPE_SPRITE` covers all 5 archetypes
  (frontline→remnant_soldier, rusher→husk_runner full sets;
  caster→pool_acolyte, bruiser→battlefield_brute,
  boss→corrupted_remnant_boss namesake partials).
  banner_warden/grave_mite/standard_remnant reachable only via
  override; unknown override → `""` → capsule fallback with reason
  (`:140-146`), fail-loud rather than silently wearing archetype
  art. No spawn data uses `sprite_id` yet (grep: only
  `main_3d.gd:580` plumbing), so override path is test-proven only.
- **Validation/fallback**: `validate_frames` (`:194-218`) requires
  idle+walk complete 8-dir, frame-0 cell 256×384 (320-wide warned
  exception), mirroring `npc_sprite_layer.gd:558-590` exactly.
  `bind` (`:268-325`) validates before showing anything; caller
  `remnant_dummy.gd:265-281` hides capsule+dressing iff bound,
  reshows on fallback, HP bar rides cell height when bound.
  Precision note: `bind` calls `unbind()` first (`:272`), so a
  failed *rebind* drops the old sprite before validating the new
  one — end state is still consistent (synchronous, no rendered
  frame with neither body; capsule shown by caller), so
  "atomic" holds per-frame, just not "nothing touched before
  checks pass" on rebind.
- **Art census (QC-measured, .tres parse)**: 4 full sets
  (banner_warden/grave_mite/husk_runner/remnant_soldier) 40 anims
  idle4/walk6/attack7/hurt2/death5 ×8; 4 partial
  (battlefield_brute/pool_acolyte/standard_remnant/
  corrupted_remnant_boss) 16 anims idle/walk ×8. Every frame
  region in all 8 sets is exactly 256×384 (192/80 regions each).
  idle/walk loop; attack (7f@10fps=0.7 s), hurt, death non-loop —
  death corpse holds last frame, no loop-restart.
- **Sector freeze/hysteresis**: `sector_for` (`:152-166`) is
  byte-equivalent logic to NpcSpriteLayer (screen-relative,
  s=toward viewer) with hysteresis 5° past 22.5° per contract
  §2 (`121:38-40`), vs NPC layer's stale 7.5°. Wrap centres
  (nw/w/sw negative phi) correct. `update_visual:373` freezes
  sector through WINDUP/ACTIVE/RECOVERY/DEAD; state-change hooks
  (`remnant_dummy.gd:347,448`) route through the same freeze.
- **State anims**: `visual_state` (`:221-236`) priority
  death > attack(windup/active/recovery) > stagger/hurt >
  walk(moving) > idle; movement sampled from parent position
  delta (`:365-372`) so main/arena external movement reads.
  Leash-return path verified: main moves/rotates returning enemy
  (`main_3d.gd:2538`) before the tick loop refreshes sprite
  (`main_3d.gd:2572` → `remnant_dummy.gd:599`), so return walks
  facing home. Dead tick refresh `remnant_dummy.gd:559`; death
  fall skipped when bound (`:454-457`); revive resets phase +
  refresh (`:530-531`), sprite persists (no rebind needed).
  Attack timing: full-set archetypes' telegraphs (frontline
  0.65 s, rusher 0.5 s) are ≤ the 0.7 s attack anim, so the swing
  completes at/after ACTIVE and holds its last frame through
  RECOVERY — sector-frozen, not a restarted loop. Acceptable;
  a held windup *pose* (vs swing start) is a look call, NOT RUN.
- **Counter-scale/pivot/blob**: layer counter-scales
  `1/parent_scale` (`:292`) so world `pixel_size =
  display_height_m/384` is shared across archetype scale
  0.9–1.9; feet offset 176·ps (`:309`, baseline 368 per
  `121:18`) lands the baseline on the ground point; FIXED_Y
  billboard, alpha-scissor 0.5, priority body band,
  `sorting_use_aabb_center=false`, cast shadow, cull range
  (`:296-310`). Blob radii grow by archetype scale in world
  space (`:316` inside counter-scaled layer ⇒ net ×parent),
  lift nets to CONTACT_LIFT_M. Boss/bruiser therefore read
  same cell height as frontline (size from figure-in-cell,
  unverified) with bigger blob/HP-bar — maker-recorded, and
  boss 256×384 ≠ contract boss cell 384×512 (`121:164`).
- **remnant_dummy/main_3d wiring**: bind at end of
  `_build_presentation` (`remnant_dummy.gd:258,265`), so
  `configure()` swaps rebind incl. main's frontline→boss naming
  beat (`main_3d.gd:2193`, test-proven). Main passes
  `NPC_CELL_M` + spawn `sprite_id` before `configure()`
  (`main_3d.gd:579-581`); arena path uses layer default 2.07
  (same value). State-int mirror parity test-guarded.
- **Boss phase honesty**: PASS. `set_phase` (`:348-349`) records
  only; `_check_boss_phase` (`remnant_dummy.gd:482`) forwards
  66/33% phase, core8dir set stays bound; test proves phases
  .tres has p2/p3 single-dir anims and zero `idle_<dir>`, and
  sprite_frames identity unchanged across both thresholds. No
  fake swap, no damage-tier selection claimed (CAST8-03).

## Partial-set binding vs contract 121 — ruling: ACCEPTABLE (interim)

Maker decision: idle+walk-complete sets bind; absent
attack/hurt/death fall back to `idle_<dir>` (hurt-while-moving →
`walk_<dir>`), status `bound:<id>:missing=attack,hurt,death`
(`enemy_sprite_layer.gd:240-254,321-324`).

Contract text: "No state ships with fewer directions than its
tier row. Missing state = missing content, not a fallback to `s`
from all angles" (`121:71-72`); §3 tier rows require
attack/hurt/death for standard enemy and a larger boss set
(`121:65-69`). The maker's fallback is to the *correct-direction*
locomotion anim, never to `s`, and every state that plays is
complete 8-dir — the direction rule is honoured. The contract
nowhere mandates whole-set capsule fallback for a missing state;
that reading was the audit ticket's ("all 8 dirs per state or
whole-fallback"), and the same ticket's acceptance explicitly
anticipated "fallback for one partial id (standard_remnant
attack missing)" without specifying capsule. Whole-capsule would
also fail §3 while discarding correct 8-dir locomotion and
popping bodies mid-fight.

**Ruling: acceptable wiring decision; not contract-complete.**
Caster/bruiser/boss attack/hurt/death and boss phase/cell remain
missing content (CAST8-03/art), visible in every status string,
and must not be reported as §3 PASS. Revisit only if Neonyne
prefers capsule-until-complete as a look call.

## Findings (follow-ups, none blocking ticket acceptance)

- **F1 P2 — contact blob rotates with enemy facing.**
  Blob is a child of the layer under the rotating dummy
  (`remnant_dummy.gd:267-269`) with local `rotation.y=45°`
  (`enemy_sprite_layer.gd:400`) and elliptical radii
  (rx, 0.57·rx); world orientation = dummy facing + 45°, so the
  EF7 screen-ratio ellipse swings as the enemy turns instead of
  staying iso-aligned like Elyra/NPC blobs. Fix: counter-rotate
  blob by -parent rotation in `update_visual`, or hoist blob out
  of the rotating subtree. Untested; look impact NOT RUN.
- **F2 P2 — main stationary facing can go stale.**
  Main rotates the enemy only while closing distance
  (`main_3d.gd:2632-2634`); windup grant (`:2638`) does not
  re-face. If the player circles a stationary in-range enemy,
  sprite sector (from `rotation.y`) can disagree with the
  telegraph snapshot direction. Pre-existing facing ownership
  (capsule had it too, less readable); arena path always rotates
  (`remnant_dummy.gd:632`). Fix in main: face player when aggroed
  and can_windup, before grant.
- **F3 P2 — validation is frame-0-only; optional states
  unvalidated.** `validate_frames:203-217` checks only frame 0
  size/null per core anim; `has_state:170-178` checks optional
  states for presence/count only — a wrong-cell or null-texture
  attack frame would bind and play. Mirrors NpcSpriteLayer, and
  QC census confirms current art is clean, so hardening only:
  validate all frames of core + any present optional state.
- **F4 P3 — override survives archetype swap.** `configure("boss")`
  rebinds with the dummy's existing `sprite_id` override
  (`remnant_dummy.gd:270`); a frontline spawn override would
  dress the boss. Latent (no spawn uses `sprite_id` today).
  Clear/ignore override on archetype change, or document.
- **F5 P3 — minor anim-drive nits.** Repeated hurt while the
  non-loop hurt anim is finished same-sector does not replay
  (only tint refreshes, `enemy_sprite_layer.gd:377-380` play-on-
  change only); STAGGERED sector is unfrozen, so hurt dir can
  switch/restart mid-stagger. Cosmetic.
- **F6 P3 — maker README says 12 tests; file has 13.** Count
  only; coverage as described. Test gaps worth adding with F1/F2
  fixes: blob orientation/scale, HP-bar height, wrong-cell
  validation, partial optional state (7-dir attack), failed
  rebind reshowing capsule, main spawn plumbing.

## Re-runs (QC-run)

- Targeted: `Blazium --headless --aw-file=res://tests/gdscript/
  test_cast8_01_enemy_sprite.gd` (save-slot prefix set):
  **exit 0, 13 tests, 362 passing asserts, 0 failing.**
- Full suite: `game/tools/run_blazium.sh autotest`:
  **exit 1, 553 tests, 38,867 passing, 2 failing** — both
  `test_npc_lazybind_cycle4::test_proximity_bind_hysteresis_
  unbind_page_delta` smith SpriteFrames/page weakref frees
  (in-flight NPC lane, untouched by CAST8-01, same 2 as maker's
  run). Zero cast8_01 fails in full suite.
- NOT RUN: engine capture/look, device, playtest, listening,
  sprite_validator batch, overdraw/atlas profiling (SC1–SC3).
  Feet baseline 368 and display height 2.07 remain unverified/
  provisional as maker recorded.
