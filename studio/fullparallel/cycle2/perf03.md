# PERF-03 shadow+UI draws (Studio Production) — 2026-12-28

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Maker proof only; independent QC owed. Ch1 NOT ready, Gate 1A 0/2.
Budget (BOUNDARIES): draws ≤120 design / >150 review / >300
ship-block incl. shadow/UI. Device/FPS NOT RUN (llvmpipe counts).

## Diagnosis (measured, plaza)
- UI 65 = CompactHud 41 + TouchLayer 24; every other CanvasLayer
  (pause/journal/screens/dialogue/front-end) already costs 0 when
  closed. Inside CompactHud the cooldown label alone cost 16
  draws: font outline = second text pass, and glyphs outside the
  default font (✓ ▸ ◆ ⚠) split labels into one draw per fallback
  run per pass. Form label 6, chip 5, buttons 3 each.
- Shadow: already one orthogonal cascade. There is no
  `directional_shadow_orthogonal_size` property in Blazium
  0.9.149 — setting it was the cycle1 script error; none remains
  in tree (0 SCRIPT ERROR in after run). A
  `directional_shadow_max_distance` sweep 20–50 m and pancake
  5–20 changed plaza draws by 0 in ortho mode, so 50 m stays
  (no far-edge shadow-pop risk for zero gain).

## Changes (allowed files only)
- `scripts/ui/compact_hud.gd`: plate/button labels lose the font
  outline (dark plate/box already gives contrast; free-floating
  message keeps its outline and is now hidden until shown);
  display text swaps fallback glyphs for ASCII with same meaning
  (cooldown ✓→OK display-only — `format_cooldowns()` API/test
  text unchanged; form ▸→>, ◇…→..., ! LOW; chip ◆ prefix
  dropped). Shard pips ◆/◇ kept (one run). `scripts/hud.gd`
  untouched: legacy, not instanced in main, 0 draws measured.
- `scripts/systems/perf_budget.gd`: caster classes
  `SHADOW_MIN_CASTER_SIZE` 0.35 m / `SHADOW_FLAT_CASTER_HEIGHT`
  0.12 m + `apply_shadow_caster_policy(root)`: Label3D/Sprite3D/
  particles, flat ground-height geometry (elevated slabs exempt),
  and sub-0.35 m props stop casting; SHADOWS_ONLY LOD proxies,
  buildings, actors, merged chunks untouched.
- `scripts/main_3d.gd` (shadow setup only): policy applied once
  after `_load_world()`; ortho-knob comment above. No slot/load/
  title logic touched.

## Proof (tools/perf_worst_view.gd, Xvfb/llvmpipe, 1280×720)
Before (my baseline, combined tree): plaza 276 = shadow 57 +
UI 65 + main 154; worst spawn 264.
After: plaza **183 = shadow 36 + UI 38 + main 109**; spawn 204
(worst), alba_door 172, ford 115. UI −27 is this lane's
(41→14 CompactHud, as predicted child-by-child); shadow policy
simulated −5 (flat greybox casters) before applying; the rest
of the shadow/main drop is the concurrent perf02 lane
(Merged_ shadow_est 24→0). Totals combined; frozen rerun owed.
Verdict: **FAIL vs ≤120 design and >150 review; PASS vs 300
ship-block** (was ship-block at 327–338 in cycle1). Remaining:
main 109 (perf02 lane) + TouchLayer 24 (outside touch map).

CHANGELOG: 2026-12-28 · PERF-03 · shadow+UI draws · plaza UI
65→38, shadow 57→36 combined (llvmpipe probe) · proof
tools/perf_worst_view.gd before/after above · rollback: revert
the three files' hunks listed under Changes (pre-edit copies
were in /tmp/perf03-before/, ephemeral — use VCS/diff of hunks).

QC owed: independent QC (maker ≠ QC), frozen-tree rerun,
Autowork, Neonyne look/readability verdict on outline/glyph
changes, visual shadow check at plaza, device/FPS NOT RUN.
