# HD-2D town/environment fit — code audit + EF9 prep (2026-12-28)

Lane scope: `game/scripts/hd2d/`, `game/scripts/world/`,
`game/scripts/characters/` (code only), related tests, this evidence
dir. No asset edits/creation, no commit/push/APK. Elyra look verdict
pending user — nothing here claims final art. Direction: detailed 2D
cast 256×384, 8-dir guaranteed / 16 stretch, iso 3D town ortho ~9 m,
128 px/m, 12 shards separate 2D sprites, Pixel Snapper banned /
Unfaker allowed. Sources: `studio/CURRENT.md` EF1–EF9 summary,
workflows 04 (EF1–EF9, SL1–SL8), 01 §11–§12, 05 §16D–§16E, 31 §7.12,
120 — via `workflows/find_playbook.py`.

## Verdicts

| Gate | Result |
|---|---|
| Headless code/metrics (this lane) | PASS — 153/153 asserts, 11 tests (`autowork-envfit.json`) |
| Autowork process exit | FAIL (environment) — 78 engine errors, all missing `.godot/imported/*.ctex` for Elyra body/shard PNGs in this checkout; PNGs exist on disk, import cache incomplete. Needs `--import` before any controller-load test is clean. Pre-existing, not caused by this lane |
| EF1–EF9 visual A/B | NOT RUN |
| SL1–SL8 lighting maps | NOT RUN |
| HD1–HD5 / G31-9–13 / A2D1–A2D6 | NOT RUN |
| POCO device leg | NOT RUN |
| User (Neonyne) look verdict | NOT RUN — pending |

## Audit findings (sprite-in-town integration)

### Sorting / occlusion
- Elyra shard layer had `render_priority = 1` on an alpha-scissor
  (opaque-queue) layer: ignored there, hides bugs (01 §12.4 rule 1).
  Body+shards are coplanar, so ordering was undefined. Fixed:
  priority 0 both, shard `sorting_offset = +0.03 m` tie-break,
  `sorting_use_aabb_center = false` explicit.
- **Merged shard sheet vs 01 §12.5**: 12 crystals are one
  AnimatedSprite3D layer, not 12 separate Sprite3D nodes with own
  origins. Whole-form sort pop / no per-crystal behind-body hiding
  remains until per-crystal art metadata exists (asset list below).
  `crystal_count() == 12` contract with main unchanged.
- Contact blob had no sorting band and floated at y=0.05. Fixed:
  material `render_priority = -5` (§12.4 blob band; note:
  MeshInstance3D has no node `render_priority` — first attempt
  errored, caught by test), depth-draw disabled, lift 0.025 m.
- OcclusionFade: camera-inside-roof AABB never faded (t=0 rejected);
  `unregister()` restored alpha silently (listeners stuck faded);
  no head-height target helper. All fixed + tested. Roof fade still
  applies alpha via `GeometryInstance3D.transparency` (blend) —
  §12.5/43 want Bayer/hash discard in opaque pass; that needs
  material work in the building lane, listed below.

### Contact shadow (EF7)
- Elyra blob was a fixed r=0.34 m **circle**: screen ratio
  sin(35.264°)=0.577, outside EF7 0.28–0.38, and did not rescale
  with `display_height_m` (EF9 scale arms would strand it). Fixed:
  ellipse radii derived from figure height
  (`EnvFit.contact_radii`, r=0.181H × depth squash 0.572 → screen
  ratio 0.33), yawed 45° to camera axes, pulse multiplies radii.
- **NPCs had no contact blob at all** (cast shadow only). Fixed:
  per-NPC ellipse sized from `figure_px`, freed in `unbind_all()`.
- Blob hue was pure black; now follows zone tint (EF7 tinted shadow).

### Lighting tint (EF8)
- Both Elyra and NPC sprites were `shaded=false` with **no zone
  tint API** — the "unlit sprite + lit town" combination 04 rejects.
  Added `set_zone_tint(zone, floor)` on controller + NPC layer:
  clamped modulate, readability floor 0.12–0.25 (default 0.18),
  daylight white unchanged. Default neutral = zero visual change
  until integrator wires per-map presets (main_3d is another lane).
  `set_shaded(bool)` hook added for the 01 §11 shaded A/B arm.
- Normal/spec/rim maps (04 SL gates): no code consumer yet —
  AnimatedSprite3D cannot take them; needs QuadMesh+shader or
  SubViewport route decision. NOT RUN, listed below.

### Scale vs doors/props (EF6) — measured, not fixed (decision)
- Figure H = 1.88 m at provisional cell 2.07 m → 20.9% of ortho-9
  screen (G31-9 upper arm 18–22%); authored density ≈185.5 px/m.
- EF1: ratio vs 128 px/m town = **1.45 (in 1.25–1.75 band)**; vs
  superseded 64 px/m = 2.90 (over 2:1 hard cap); vs 96 = 1.93
  (over band); vs 160 = 1.16 (under band). 128 is the only arm in
  band at current H — headless support for the proposal, not a lock.
- Greybox Briarford: door 1.7 m = **0.90H, below EF6 1.15–1.35H**
  (needs 2.16–2.54 m at H=1.88, i.e. +28–50% beyond proportional
  rescale); door width 0.48H ok; fence 0.48H ok (low end); stall
  counter 0.53H (table band 0.40–0.45, high); awning 1.06H — below
  figure head height, clearance risk; well wall 0.48H.
- H=1.88 is above EF6 cleanest band 1.7–1.8. Scale arms in probe:
  cell 1.80→H1.64/18.2%, cell 1.93→H1.75/19.4%, cell 2.90→H2.64/
  29.3% (density ratio 1.03, under band). No H lock made here.

### Direction handling
- Facing16 (16 sectors, 6° hysteresis, nearest-8 fallback, phase
  preserved) verified all 16 sectors + hysteresis boundary.
- Duplicate core `ElyraFacing` (characters/, currently unused)
  lean gain disagreed with Facing16 on fallback art (0.38 vs 0.55);
  aligned, now asserted identical for all sectors. Recommend
  integrator deletes one core once wiring is confirmed — not done
  here (unknown external references).
- NPC sector8/flip facing: `tick()` focus was computed in layer
  space but compared to staging-local grounds — only correct when
  both at origin. Fixed to staging-local via `to_local()`.
- Controller bugs fixed: repeated `tick(State.DASH)` restarted dash
  clip every frame (frame-0 freeze); shard frame index could exceed
  shard sheet frame count; `advance()` queried missing animations;
  `alpha_threshold` setter now applies live; texture filter set
  explicitly (linear+mipmaps, matching NPC layer).

## EF9 A/B harness (headless leg built, visual leg NOT RUN)

- `game/scripts/hd2d/env_fit.gd` — shared EF contract (density,
  EF6 ratios, EF7 ellipse, EF8 clamp, §12.4 bands). Pure logic.
- `game/scripts/hd2d/ef9_probe.gd` — 15-arm one-factor matrix
  (baseline; density 64/96/160; outline none/1px/3px; grounding
  none/blob/blob+cast; palette current; scale cell 1.80/1.93/2.90
  town-rescaled + wrong control) with derived metrics per arm.
  Every arm reports `visual_verdict/device/user = NOT RUN`.
- `game/scripts/hd2d/ef9_report_main.gd` — headless JSON entry:
  `blazium --headless --path game -s scripts/hd2d/ef9_report_main.gd`
- `ef9-headless-metrics.json` — generated report (this dir).
- Still needed for EF9 pass: real-renderer captures at pale plaza /
  dark wall-roof / busy market / shaded street (+dusk), time-to-
  locate, greyscale+silhouette ID, pasted-on 1–5, perimeter ΔL*,
  blind preference, POCO FPS/thermal, user verdict. **NOT RUN.**

## Asset / geometry changes needed — pending user approval

No asset was edited or created. Needed before EF9 visual leg /
density lock, in dependency order:

1. **Import cache**: run Blazium `--import` so Elyra body/shard
   SpriteFrames load (currently 78 engine errors; main falls back
   to 3D visual via `crystal_count` guard). Tooling step, no art.
2. **Town repaint to 128 px/m** painted clusters (EF1/EF2), value
   into EF3 band, saturation EF4, no uniform black outline (EF5).
   Current 64 px/m surfaces are superseded input. Repainted
   clusters for density arms 64/96/160 — never upscaled 64.
3. **Door/prop rescale** (EF6): doors to 1.15–1.35H, awning
   clearance >1.15H, counter toward 0.40–0.45H; or lock lower H
   first and derive. Geometry/art decision + user verdict.
4. **Per-crystal shard sprites + position metadata** (12 separate
   2D sprites, own origins) to replace merged shard sheet (§12.5).
5. **Selout variants** for outline arms (none/1px/2–3px selout/
   3px) and palette-compressed town variant (EF3/EF4 arm).
6. **Sprite lighting maps** (normal/spec/rim/AO, 04 SL1–SL8) +
   QuadMesh/shader or SubViewport consumer decision; cast tiers
   (named NPC half-mask, townsfolk none).
7. **Roof/wall fade materials**: Bayer/hash discard groups (43)
   replacing blend transparency; x-ray silhouette layer (+30).
8. **16-dir art rows** (stretch; 8-dir guaranteed set is the
   baseline) and mirroring identity check (scarf/halo asymmetry).
9. Grounding dressing: AO/contact language at building/prop bases,
   painted cobble/dirt/grass at 128 px/m, quiet play lane (EF2).
10. Per-map lighting presets (Briarford day/dusk, interior, cave,
    arena) to feed `set_zone_tint` — values are art direction.

## Files changed (this lane)

- New: `game/scripts/hd2d/env_fit.gd`, `ef9_probe.gd`,
  `ef9_report_main.gd`, `game/tests/gdscript/test_hd2d_envfit_lane.gd`
  (11 tests, 153 asserts), this evidence dir.
- Modified: `game/scripts/hd2d/elyra_hd2d_controller.gd`,
  `game/scripts/world/npc_sprite_layer.gd`,
  `game/scripts/world/occlusion_fade.gd`,
  `game/scripts/characters/elyra_facing.gd`.
- Untouched per brief: main_3d, elyra.gd, save_game, shard_forms,
  input_buffer, telegraph_marker_3d, .github, all assets.
- New scripts have no `.uid` yet; generated on next editor import.
