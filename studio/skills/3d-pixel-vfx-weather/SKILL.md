---
name: 3d-pixel-vfx-weather
description: Day/night, weather, water, foliage, godrays and combat VFX for 3D pixel art in Blazium Mobile renderer — fake vs light-space godrays, rain/snow budgets, toon water, wind, cloud shadows, palette/LUT/dither, telegraph readability. Use for atmosphere/VFX in pixel direction.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

> REBASED 2026-12-31: Sunset style pipeline is authority
> (studio/PROPS-ENV-PIPELINE.md): clear/rain/snow prepared in every
> kit, pivots/moving parts as manifest data, fake radial lamp pools,
> fog/fake tilt-shift, QC85+85, money excluded, POCO NOT RUN.
> 640/iso budgets below are starting guardrails/history.

# 3D Pixel VFX & Weather (Eclipsia, candidate)

## Renderer truth
Mobile renderer default for POCO. No normal/roughness buffer (Forward+
only); depth/screen texture OK but breaks sub-pass optimisation — budget
reads. Forward+ on mobile = supported but poorly optimized (Godot docs).

## Day/night + lights
- One DirectionalLight3D sun/moon, hard shadows, colour/angle by clock;
  grades dawn/day/dusk/night, never pure black. Ambient/sky per phase.
- Static lights: fake emissive + light pools first; real OmniLight3D
  budget small (iso lock max 8 real), test on device.
- Lit windows/lanterns emissive blocks read well at 640x360.

## Godrays
- Fake additive quads (Robert-K method) = default, label fake.
- Real t3ssel8r method: sample light-space shadow map on parallel
  planes along light direction (shell texturing) — costlier, later step,
  needs depth-fade at intersections. Screen radial blur = cheap alt,
  breaks when sun off-screen. Modulate by time/weather, off at night/rain.

## Weather/water/foliage
- Rain/snow: GPUParticles3D/CPUParticles, pixel-sized streaks/flakes,
  budgets from iso weather work as starting point (rain ~700/snow ~450
  particles claimed) — re-prove on device. Splash/ripple decals small.
- Water: flat toon bands + scrolling foam lines + depth fade shoreline;
  moving water mandatory (iso lock). Refraction = screen read, budget it.
- Foliage wind: vertex shader sway stepped to animation fps; grass
  MultiMesh chunks, alpha-scissor, tight quads (overdraw is the cost).
- Cloud shadows: scrolling noise in toon shader / light cookie; cheap,
  big mood win. Dither: Bayer in shadow bands only, world-anchored so
  it doesn't swim; palette LUT grade at display upscale stage.

## Combat VFX
- RED telegraphs thick + outline, readable at 640x360, never under
  godray/weather wash. Shards attack-only (A-114). Hit flash 1-2 frames
  stepped. Particles pixel-sized, Nearest, no soft alpha blobs.
