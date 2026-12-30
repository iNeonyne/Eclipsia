---
name: laigter-2d-lighting
description: Laigter normal/specular/occlusion maps for Eclipsia iso sprites — CLI generation, Blazium CanvasTexture + PointLight2D static lamps, day/night, fake-pool comparison, mobile light budget. Use when lighting 2D/iso sprites or adding lamps/windows/torches.
license: GPL-3.0 tool; generated maps usable in game, do not redistribute modified tool
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: tool-workflow
  domain: chapter-1-iso
---

# Laigter 2D Lighting (Eclipsia iso)

## Tool
- Laigter (azagaya/laigter), GPL-3.0, continuous AppImage at
  `~/workspace/tools/laigter/Laigter-x86_64.AppImage`, wrapper
  `~/workspace/tools/bin/laigter` (xvfb + extract-and-run).
  `--version` reports 1.10.5-beta (continuous build naming).
- Generated maps are game assets; never ship/redistribute the tool itself.

## Generate maps (CLI, verified 2026-12-30)
```sh
~/workspace/tools/bin/laigter -g -d sprite.png -n -c -o -p
# -g no GUI, -n normal, -c specular, -o occlusion, -p parallax
# outputs beside input: sprite_n.png sprite_s.png sprite_o.png sprite_p.png
```
Input: final diffuse sprite, binary alpha, native size. Generate AFTER
palette-lock/cleanup; regenerate if diffuse changes. Keep maps same size,
nearest filter, no compression artifacts (lossless import).

## Blazium wiring
- `CanvasTexture`: diffuse_texture + normal_texture + specular_texture,
  specular_color warm, shininess ~0.4. Import project once
  (`blazium --headless --editor --path . --quit`) before running, else
  "No loader found" for PNGs.
- Day/night: `CanvasModulate` grade (night blue-dark, never black);
  HUD on own CanvasLayer so it is not tinted.
- Static lights: `PointLight2D` radial gradient texture, warm
  `#FFD28C`-ish, energy 0 day → ~1.6 night. Budget max 8 real lights
  nearest+priority culled; rest fake additive pools/emissive.
- Proof: `~/workspace/your_files/laigter-lighting/` day/night 1280x720,
  fake pool left vs Laigter normal right, same house+Elyra.

## Verdict (proof 2026-12-30)
Normal-map side relights roof planes, door, timber and Elyra from lamp
position; fake pool only brightens ground ellipse, sprites stay flat.
Use Laigter normals for houses/cast/landmarks near static lights;
fake pools for distant/cheap ground glow. Watch specular blowout on
pale hair/roof at close lamp range; tune energy/shininess per asset.
Device FPS/touch NOT RUN until POCO proof.

## Day/night cycle + static lights (expanded 2026-12-30)
- Grades: dawn warm-low, day neutral, dusk warm-dim, night blue-dark
  never pure black. CanvasModulate keyframes lerped over cycle
  (8-min default candidate); story scenes may pin time.
- Static light registry: lantern/window/hearth/forge/shrine/beacon with
  position, radius, colour, priority, flicker (forge/torch only, subtle).
  On at dusk, off at dawn; emissive window texture swap with grade.
- Budget: max 8 real PointLight2D nearest+priority culled with hysteresis
  (no pop), rest fake additive 2:1 pools. HUD own CanvasLayer un-tinted.
- Normal-map assets near lights only (houses/cast/landmarks); terrain/props
  distant get pools. Regenerate maps after any diffuse change; record preset.
- QC: same-light normals on/off A/B, RED telegraph + Elyra read all grades,
  specular blowout check, POCO FPS with 8 lights before production lock.
- Light pool ellipse: PointLight2D scale y=0.5 for 2:1 ground pool.
  Shadows off by default (mobile cost); enable only hero lamps, profile.
- Baked SE sun + normal relight: keep diffuse sun subtle; night lamp
  relight wins, do not double-shade SW plane to black.
- CanvasModulate exemptions: HUD, RED telegraphs, emissive windows,
  fake pools on un-tinted CanvasLayers/materials.
- Mirrored sprites: flip normal-map R channel for mirrored directions.
- Invert-Y: verify Godot/Blazium normal Y on proof sprite before batch.
- Normal maps on Node2D sprites (houses/cast), not TileMap terrain tiles.

## Shadows (iso, added 2026-12-30, proof `your_files/shadow-help/`)
Three fake layers, no shadow pass; real occluders are the exception.
1. Contact: shared ~2.6:1 ellipse under footprint, `#38170D` ~25% day,
   scaled per footprint, child sprite `show_behind_parent`, Y-sort by
   footprint anchor. Everything grounded; no contact = floating = FAIL.
2. Baked NW cast: footprint diamond extruded NW iso axis, length
   ~0.34× sprite height, `#39160A` ~32%, far end faded. Separate layer,
   never baked into diffuse (cycle/weather fade it). Script-generated
   from alpha/footprint (`make_shadow_proof.py`); regenerate on diffuse
   or footprint change. Footprint = bottom-band width (trunk/feet/walls,
   never canopy/sprite width). Alpha BAKED in mask PNG; `modulate.a`
   relative factor day=1.0 — never re-multiply absolute alpha. Positions
   from manifest offsets from anchor. Direction stays NW (SE plane lock): dawn/dusk
   lengthen 0.50–0.55× + lighter/warmer, night fade ~13%, rain ~15%
   softer/wider, snow blue-grey `#4A4E63` ~20% crisp (snow ground only).
3. Night lamp wedge: soft dark wedge from actor/prop away from nearest
   lamp inside fake pool; houses keep contact+AO. Zero extra lights.
- AO: Laigter `_o` map = sprite-internal AO (eaves/door/timber); script
  AO strip hugging base on ground; tile-edge AO baked at map paint
  (autotile bitmask). Normal relight is not a shadow; don't double-shade.
- Reject: skew-silhouette cast for houses/cast (reads as 2nd sprite,
  per-frame), DirectionalLight2D sun shadows (infinitely long, fights
  NW lock), black/grey day shadows.
- Real shadows: PointLight2D `shadow_enabled` + LightOccluder2D
  footprint-diamond polygon (manifest), hero lamps only ≤2,
  `shadow_filter` none/fast (hard pixel edges), item cull mask +
  max distance, shadows OFF on the ≤8 budget lights by default.
  POCO FPS proof before any production use; device NOT RUN.
- RED telegraphs above shadows, never dimmed. Teach M2: contact+NW
  cast+wedges, colours/alphas above, no directional sun, hero-only
  occluders.
