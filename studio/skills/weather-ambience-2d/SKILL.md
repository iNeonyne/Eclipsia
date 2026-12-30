---
name: weather-ambience-2d
description: Rain/snow/weather system for Eclipsia iso Cainos — states, iso splash/puddle/wet specular, snow caps/autotile/footprints, accumulation/melt, anchors/masks, day/night grade, audio cue sheet, mobile budgets, RED/Elyra readability. Use when adding/changing weather, preparing assets for rain/snow, or judging weather proof. Owns weather decisions; particles-vfx owns emitters, laigter-2d-lighting owns normal/specular maps, autotile-terrain-transitions owns snow tile math, audio-design owns sound, blazium-shaders owns shader code.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "2.0"
  type: ambience-system
  domain: chapter-1-iso
---

# Weather — Rain & Snow, Iso Cainos (Eclipsia)

ISO LOCK 2026-12-30: true 2:1 iso, 64x32 diamond, Cainos style kept,
day/night + static lights. This v2 supersedes the v1 high top-down
weather skill (no snow, no iso geometry, QC70 — all stale).
QC >=75 move on (user 2026-12-30 03:18); **style-fit scored
separately /100, <75 = blocker FAIL regardless of total**.
Maker never self-QCs; user look verdict final; candidate != done.
Chapter 1 NOT READY, Gate 1A 0/18, final art 0 until verdicts land.
Device/FPS/listening NOT RUN until run on POCO X6 Pro 5G.

## Audit verdict (why expand, not new skill)
Covered already, do not duplicate:
- particles-vfx: GPUParticles2D emitters/materials/trails.
- laigter-2d-lighting: normal/specular/occlusion maps, <=8 real
  PointLight2D + fake pools, day/night grades.
- autotile-terrain-transitions: Wang/blob masks, diamond autotile.
- audio-design / blazium-audio: buses, ducking, layers.
- isometric-game-art / cainos-style-copy: projection, palette,
  density per plane, SE lit / SW shade / NW shadow.
Genuine gap this skill owns: weather state/intensity/accumulation
logic, iso rain/snow art rules, per-asset anchors+masks prepared
before mass-making, combined day/night x weather grade, weather
audio cue sheet, mobile weather budgets, readability gate.

## Prepare before mass-making (cheap now, rework later)
Every house/prop/tile manifest reserves, same file as moving-part
anchors (door/sign/smoke/laundry/lamp/window/chimney):
- `roof_cap_mask`: roof planes + ledges where snow sits. Snow is
  mask + shader, never a second house sprite.
- `wet_spec_mask`: roof planes, stone, cobble areas that shine wet.
  Wet is shader + mask, never a separate wet tile set.
- `eave_drip_points[]`: drip anchors under eaves/awnings/signs.
- `snow_ledge_lines[]`: fence rails, stall roofs, well rim, crates.
- Ground tiles: snow autotile variant per terrain + trodden-slush
  path variant (edit of own iso terrain, role-check first).
- Tiny particle atlas (custom, style-locked): rain streak, splash
  crown, ripple ring, snowflake x3 sizes, breath puff, drip.
No paid pack for weather. Antahonist free iso = method reference
only (palette clash). Cainos Basic has no weather assets; it is
style law only. Raw store PNGs never in repo / to M2 / to models.

## States and accumulation
- States CLEAR / RAIN / SNOW + intensity 0-1 (drizzle .35 /
  rain .7 / storm 1; light snow .35 / snow .7 / blizzard 1 only
  with story need). Blend state+intensity over ~12 s, never pop.
  Story pin allowed (first snow, storm beat).
- Wetness and snow-cover accumulate and decay **separately**:
  puddles linger after rain stops; roof caps melt last; trodden
  paths hold ~45% cover; melt order path -> ground -> roof.
- Corruption ambience is an overlay intensity 0-1, combinable with
  clear/overcast/light rain, never storm/blizzard (readability).
  Corruption purple != Elyra purple: edges/ground drift vs identity.
- No gameplay penalty by default (no slip/slow/visibility debuff)
  unless a design ruling says so. Combat frame data unchanged.
- Interiors: weather particles/grade off indoors; only roof patter
  audio + window rain/snow. Lightning: audio + brief grade lift
  only, no extra real light, never during telegraph final cue.
- NPC hooks: townsfolk seek awnings in rain, Market Green empties
  in storm, hearth busier at snow night — anchors, not new systems.

## Rain (iso rules)
- Two streak layers, wind-slanted, screen-space fall; streaks are
  thin pixel lines, Cainos-cool, never white vector rain.
- Splash crowns + ripples **only on ground diamonds**, ripple =
  2:1 ellipse matching tile geometry. Never on roofs (drips there),
  never inside/over RED telegraphs, never ring shapes that read as
  telegraphs (splash rings dim, small, short-lived).
- Puddles: pooled decals on low/flat ground (lane dips, Green edge),
  fake specular streak toward nearest static lamp/window. Puddle
  shape follows diamond edges, not circles.
- Wet shader: darken + saturate, hue kept (Cainos ramps stay
  recognisable), specular from wet_spec_mask + Laigter normals
  near lamps. Wet != glossy plastic; stone/cobble shine most,
  grass least, timber medium.
- Eave drips from drip anchors, splash where they land.
- Grade: cool/desaturate slightly; outlines #4F2913 stay visible.

## Snow (iso rules)
- Two flake layers, slow drift, flakes pixel clusters not dots of
  pure white. Snow colour warm off-white family (#E8E4D8 anchor),
  never pure white, never blue-white; SE/SW plane shading kept on
  caps (lit cap plane brighter, shade plane 1-2 steps darker).
- Ground: snow autotile crossfade by cover value; transitions via
  autotile skill math, no hand-placed edge tiles, no checker
  diamonds, no green holes at corners.
- Roof/ledge caps via masks, accumulation grows from ridge/ledge
  lines, speckle alone is not a cap. Chimney/warm windows melt
  small clear patches first (story detail, cheap mask holes).
- Footprints: pooled decal ring on lanes/snow ground, iso-aligned
  pairs, fade by cover; Elyra + NPCs same system, no per-character
  code. Breath puffs at mouth anchor in cold states.
- Grade: ambient bounce lift capped vs glare; night snow brighter
  than clear night but lamps/windows still warm focal points.

## Day/night x weather grade (combined, one owner)
- Order: baked day art -> day/night CanvasModulate grade ->
  weather grade. HUD/UI on own CanvasLayer, never tinted.
- Luminance floor: combined grade never crushes RED telegraph or
  Elyra silhouette; check worst case rain-night and snow-night at
  game size + greyscale. Night never pure black.
- Weather adds **zero real lights**: <=8 culled PointLight2D lock
  stands; rain specular and snow bounce are fake mask/grade work.
- Lit windows/lamps on at dusk in all weather; rain halos slightly
  larger/softer, snow halos tighter/brighter — pool ellipse y=0.5.

## Mobile budgets (POCO class, ceilings to prove on device)
Starting caps at intensity 1, quality-scaled by amount_ratio:
| Budget | LOW | MEDIUM | HIGH |
|---|---:|---:|---:|
| Rain particles | 350 | 700 | 1200 |
| Snow particles | 220 | 450 | 800 |
| Splashes | <=70 | <=140 | <=140 |
| Ripples | <=40 | <=80 | <=80 |
Pools, zero live allocation: puddles 48, footprints 96 ring,
drips 32 near-camera only. Ambient emitters fixed_fps 30,
visibility_rect set, off-screen culled/paused, pause in menus/
dialogue close-ups. Two canvas_item shaders max (wet, snow),
no screen texture, no trails, no per-particle lights, no blur/
refraction. Ambience logic 4-10 Hz timer, not per-frame script.
Target: weather <= ~2 ms/frame measured on device; desktop/
headless numbers are never reported as device proof.

## Audio cue sheet (audio-design owns the sounds)
- Rain bed gain by intensity (-26 -> -10 dB), roof patter +6 dB
  near buildings, wind bed under storm, thunder rare/distant.
- Snow: ambience lowpass 18k -> 4.2 kHz (muffled world), footsteps
  switch dry/wet/snow by wetness/cover, breath audible only close.
- Duck ambience under dialogue/combat cues; never mask telegraph
  audio. Crossfade 3-8 s with state blend; no kind-switch snaps.
- Listening NOT RUN until actually listened on target output.

## Readability gate (PASS/FAIL, worst case)
At game size, storm and snow-night, same camera:
1. RED diamond telegraph hue/edge unchanged, renders above ground
   weather and above rain/snow particles (fixed z-order: ground
   decals < telegraph < characters < foreground particles).
2. Elyra + enemy silhouettes readable, incl. greyscale shot.
3. Door/path/stairs/exit findable by fresh eye <= 3 s.
4. No weather particle/decal reads as attack, pickup, or telegraph.
5. 1px outlines + Cainos density survive; style-fit >=75 or FAIL.
Any fail: cut intensity/tint/particles — never recolour telegraph.

## Proof / QC format
Same street clear/rain/snow x day/night 1280x720 + numbered sheet;
beside Cainos top-down reference for palette/density style check only (iso geometry judged separately); particle
counts vs caps; grade floors; audio cue sheet + listening status;
device FPS/frame-ms or NOT RUN; independent QC total + style-fit,
maker != QC. Weather on a style-failed house stays candidate —
house/terrain must pass QC>=75 style first, weather does not
upgrade base art. Overlay simulation != integrated scene; say so.

## Pitfalls
- Vector-flat puddles/splashes, circular ripples on diamond ground.
- Snow speckle instead of cap-mask accumulation; pure-white snow.
- Wet everything equally (plastic world); hue-shifting wet shader.
- Checker-diamond snow lane, hand-placed snow edges, corner holes.
- Stacked transparent overlays (fill-rate) instead of grade+shader.
- Counts tuned on desktop; POCO fill-rate/thermal differs.
- Weather popping on area change; persist + crossfade state.
- Mass-making houses/tiles before anchors/masks are in manifests.

## Teach M2 (summary to send, no raw art)
Rain/snow: prepare anchors+masks now (roof cap, wet spec, eave
drips, snow ledges), mass weather art after house/terrain QC>=75
style + user verdict. Iso: splash/ripple 2:1 ellipse ground only,
puddles diamond-shaped with lamp specular, wet shader darken+
saturate hue-kept, snow warm off-white #E8E4D8 caps via mask with
SE/SW shading, snow autotile + trodden slush, footprints pooled,
accumulation/melt separate wet vs cover, roof melts last. Grade
after day/night, RED/Elyra floor, zero extra real lights (<=8).
Budgets MEDIUM rain700/snow450, pools puddle48/footprint96/drip32.
Audio rain bed+patter, snow muffle lowpass, duck under dialogue.
QC>=75, style-fit <75 blocker, proof clear/rain/snow x day/night
same street. Candidate only, Gate 0/18, device/listening NOT RUN.
