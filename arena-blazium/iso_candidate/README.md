# ISO candidate — code lane (2026-12-30)

User ISO LOCK: move to isometric, keep Cainos art style adapted iso, remake art
to work iso, add day/night + static ("still") lights. Candidate only.
Chapter 1 NOT READY, Gate 1A 0/18, final art 0, device NOT RUN.

## Design rule
Gameplay lives in **grid space** (x east, y south, z elevation level); only
rendering converts to screen. Tile diamond 64×32 (true 2:1), 1 level = 32px up.
Combat/telegraphs/collision therefore stay exact; art remake is a rendering
problem, not a logic rewrite.

## Modules
- `iso_math.gd` — grid↔screen, screen-stick→grid dir, 8-dir facing (author 5 +
  mirror), Y-sort depth key `(x+y)*100 + z*10`, diamond + cliff-face polygons.
- `iso_world.gd` — elevation/collision cells (ground/stair/ramp/bridge/cliff/
  water/blocked). Step rules: same level OK; ±1 only via stair/ramp/bridge;
  cliff up/down blocked (no falling Ch1); axis-separated sliding; stair z
  interpolates. Bridge = deck-level cell over water.
- `iso_telegraph.gd` — diamond telegraph (grid square → screen diamond,
  Chebyshev contains = damage volume), lane telegraph, RED shape+colour,
  pulse with solid final 15%.
- `day_night.gd` — 8-min cycle default, CanvasModulate keyframes (night
  blue-dark never black, dawn/dusk warm), darkness→lamp intensity, phase
  names, story pin, deterministic torch flicker.
- `static_lights.gd` — still-light registry (lamps/torches/windows/braziers).
  **Mobile budget: max 8 real PointLight2D** (perf lock lights≤8), nearest +
  priority culled per frame; rest = fake emissive window + glow, zero cost.
- `iso_camera.gd` — follow lerp (frame-rate independent), velocity lookahead,
  bounds clamp, capped shake, integer zoom tiers 1/2/3 (pixel art).
- `briarford_iso_greybox.gd/.tscn` — greybox proof: river+bridge west, Market
  Green, east terrace + stairs, iso houses (2 walls + 2 roof planes, Cainos
  palette), trees, lamps + lit windows, Elyra marker, red diamond telegraph.
  Arrows move (screen-dir→grid), T scrubs time.

## Proof
- Tests: `tests/test_iso_candidate.gd` — 46 checks, headless.
  `~/workspace/tools/bin/blazium --headless --path . --script res://iso_candidate/tests/test_iso_candidate.gd`
- Screenshots: `tests/shot_iso_greybox.gd` under xvfb →
  `~/workspace/your_files/iso-code/proof_briarford_iso_{dusk,day}_1280x720.png`

## Honest defects / not done
- Greybox flat shapes only — no iso art integrated (art lanes remaking).
- Terrace cliff edge subtle behind houses; stairs small; bridge has no rails.
- Y-sort is depth-key based, not yet scene-tree YSort with real sprites;
  occlusion fade for tall houses NOT RUN.
- Touch joystick mapping uses screen-dir conversion (tested math), device
  touch/FPS NOT RUN. PointLight2D cost on POCO NOT RUN (budget enforced in code).
- Tiled iso map import path not wired yet (Tiled supports isometric; exporter
  must emit elevation/kind per cell into IsoWorld).

## Slice integration (2026-12-30, candidate)
- `briarford_iso_slice.gd/.tscn` — greybox ground/elevation/stairs/bridge +
  art slots (`iso_art_slot.gd`: footprint, anchor, reserved moving-part
  anchors) with candidate house/Elyra sprites, Laigter normal+specular
  CanvasTexture (`assets/house_iso*.png`, `elyra_iso_se*.png`; Laigter CLI
  generated house maps then hung on exit — maps verified on disk, process
  killed; Elyra maps reused from laigter-lighting proof, same sprite).
- Occlusion fade `iso_occlusion.gd`: house alpha -> 0.32 when actor behind
  footprint, smooth approach, unit-tested.
- Static lights: hysteresis + range cap added (`static_lights.gd`), max 8
  real PointLight2D enforced in scene test.
- HUD `iso_hud.gd` on CanvasLayer layer 10, unshaded shader material
  (CanvasModulate/lights don't tint it), HP/clock/touch joystick/ATK/DASH.
- RED diamond telegraph pulsing on Market Green; camera velocity lookahead.
- Tests: `test_iso_candidate.gd` 54/54 + `test_iso_slice.gd` 24/24 headless.
- Screenshots `~/workspace/your_files/iso-slice/proof_slice_{day,night,occlusion}_1280x720.png`.
- Honest defects: same house sprite x4 (art variety pending, style QC74<80),
  flat polygon trees, checker greybox ground, terrace/bridge read weak at
  this camera, Elyra normals SE only, device FPS/touch NOT RUN.

## Slice v2 fix (2026-12-30, candidate, maker not QC)
Terrain tiles+autotile ground (static sprites, no checker/per-frame redraw),
retaining/cliff faces all edges, bridge/stairs sprites, QC74 house variants
(tint/awning/sign/flip, flipped normals R-inverted), image-gen trees, Elyra
idle 8-dir authored + Laigter normals all dirs, ATK/DASH act+reset+cooldown
+arc/dash-afterimage, viewport-relative camera/HUD, night lit windows +
fake pools (max 8 real lights), occlusion kept (houses+trees).
Tests: candidate 54/54 + slice 24/24 + slice_v2 51/51 headless.
Screenshots: `~/workspace/your_files/iso-slice-v2/proof_slice_{day,night,occlusion,attack}_1280x720.png` + README with honest defects.

## Slice v3 blocker fix (2026-12-30, candidate, maker not QC)
Props-v3 padded/shrunk trees off Market Green, image-gen crystal arc frames,
Cainos palette pass + baked lantern/sign/props + night soften, terrace
retaining strip + far bank + apron ring + farmland rows, people scale family
(Elyra v3 palette lift 1.05). Tests candidate 54 + slice 24 + v2 51 + v3 17
PASS. Screenshots `~/workspace/your_files/iso-slice-v3/`. Gate 0/18, device NOT RUN.
