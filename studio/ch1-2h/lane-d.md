# Lane D — HD-2D cast/enemy staging (candidate)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Scope kept disjoint: new `art/ (historical your_files/hd2d-cast-staging/` +
this file only. No existing file edited (`npc_staging.gd`/`main_3d.gd`
untouched; Briarford positions copied read-only). Playbooks 31 §7.12,
04, 05 §16D.3/§16E, 17. No publish/spend.

## Built
- `cast_staging.gd` (`Hd2dCastStaging`): `build_actor(id)` → ground-origin
  Node3D / blob shadow ellipse / Visual (layered legs-torso-head for 17,
  whole-sprite for 8 variants) / emissive overlay (9 enemy+boss);
  fixed-Y billboard, alpha-cut discard, nearest-with-mipmaps, unshaded
  start, cast-shadow off, foot pivot lift `448×pixel_size` (foot row 960).
  `tick_actor`, `set_boss_phase(0..2)`, pure `motion_at`/`resolve_direction`.
- `cast_staging_data.gd` + `staging.json` generated from cast manifest by
  `build_staging_data.py`: all 25 entries with world heights (adults
  1.95–2.10, Nia 1.85, child 1.25, husk 1.20, rusher 1.45, bruiser 2.25,
  boss 2.45 all phases), pixel_size, bbox, shadow rx/rz, emissive strength
  (enemy 1.15 / boss 1.45), nameplate h, motion profile, direction tier.
- Slots: 8 Briarford NPCs at exact npc_staging STAGED positions + named
  nameplates; 8 variant plaza-ring proposal slots; 6-enemy encounter-arc
  proposal (≤6, PB17) + boss arena slot, 3 phases on one actor.
- Direction fallback: exact → mirror flip → nearest cardinal → S + westward
  travel flip, 6° hysteresis, flip never labelled authored. Tiers: variants
  4-dir, named/enemy/boss 8-dir (5 unique + 3 mirror). Authoring order in README.
- Motion spec: idle breath (NPC 0.012 m/3.6 s, enemy 0.016/2.4 s + emissive
  pulse, boss 0.008/4.8 s, caster hover 0.06 m), walk bob 0.035 m @2× step
  freq w/ stride guard, telegraph squash 0.94 + emissive ×1.5 (≥0.45 s
  wind-up owned by AI), hurt/death integrator modulate/sink. Squash/offset,
  never rotate billboard. Per-id hash phase.
- Standalone Blazium capture project in-dir (`capture.tscn`), sprites
  referenced not copied → `capture_lineup.png` (1920×1080, iso ortho,
  all 25 at world scale, shadows + emissive visible, maker-inspected).

## Proof
- PASS `validate_staging.py` 16/16: manifest/staging 25, kind counts
  3/2/3/6/3/8, slots 8+8+7, boss phases 3, all ids slotted, files exist,
  cells 768×1024, binary alpha, emissive non-empty (9), layered 17,
  pixel_size/foot-lift/S-only consistent.
- PASS `selftest.gd` headless Blazium 0.9.149, 12/12 (counts, direction
  fallback S/W/N, motion determinism/telegraph).
- PASS capture render (xvfb, gl_compatibility): 16 NPC + 9 foe actors built
  and ticked, pic inspected — grounded feet, blob shadows, scale hierarchy
  reads, purple emissive on enemies/boss phases.
- FAIL (known, by design): N/E/W directions do not exist — S-only fallback,
  N-heading back-read wrong until direction art lands.
- NOT RUN: integration into game/Briarford scene, roof occlusion, shaded
  A/B, gameplay-camera/phone readability, device FPS, playtest, Neonyne verdict.

## Integrator hook
Copy `cast_staging.gd` + `cast_staging_data.gd` in, set `pack_root` to the
imported pack, `build_actor` per STAGED id replacing kit bodies, drive
`tick_actor` from existing `tick_animation`, spawn from
`enemy_slots()`/`boss_phases()`. Candidate only, not final/integrated.
