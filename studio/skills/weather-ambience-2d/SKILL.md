---
name: weather-ambience-2d
description: Weather and ambience system for Eclipsia 2D high top-down — rain, cloud shadows, wind, corruption ambience, Cainos-safe tint palettes, Android particle caps, audio layering links, and RED telegraph readability. Use when adding/changing weather states, ambience overlays, day/weather tints, or judging whether atmosphere hurts combat readability or POCO performance. Owns the weather system; particles-vfx owns emitters, audio-design owns sound, blazium-shaders owns shader code.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: ambience-system
  domain: chapter-1-2d
---

# Weather & Ambience 2D (Eclipsia)

## Purpose
One owner for *when/where/how strong* atmosphere is, so rain, cloud
shadow, wind and corruption read as mood — never as noise that hides
enemies, paths, pickups, or RED telegraphs, and never as a frame-rate
tax on the POCO X6 Pro 5G. This skill decides states, budgets, tints
and readability gates; it does not author emitter internals, audio
files, or shader code.

## When to use
- Adding a weather state (clear / overcast / rain / storm / corruption
  drift) or a transition between states in Chapter 1.
- Tinting a scene for time, weather, or corruption; checking a tint
  against the Cainos palette.
- Setting particle counts, overlay sizes, or update rates for Android.
- Reviewing a screenshot/video where atmosphere may hide gameplay.
- Wiring weather to audio layers (what layers, when — not the sounds).

## Owns / does not own
- **Owns:** weather state machine + schedule/triggers, intensity curves,
  tint palette selection, particle/overlay budgets, readability gate,
  audio-layer *cue sheet* (layer name, fade in/out, intensity mapping).
- **particles-vfx:** emitter nodes, particle textures, trails, bursts.
- **audio-design:** the actual sounds, mixes, buses, loudness.
- **blazium-shaders:** shader code (cloud-shadow noise, rain streaks,
  corruption pulse). This skill specifies uniforms/ranges only.
- **cainos-style-copy / tileset-style-matching:** base palette/style fit.
- **blazium-performance:** profiling method; this skill sets the caps
  that profiling must verify.

## Eclipsia locks (non-negotiable)
- Chapter 1 playable slice first; hook in first 5 minutes. Weather must
  serve the slice — no weather system scope beyond what Ch1 shows.
- Final game 2D high top-down, Cainos Pixel Art Top Down base style.
  Raw store PNGs stay out of the public repo.
- **RED telegraphs only, always readable.** No tint, rain, fog, cloud
  shadow, or corruption overlay may shift, dim, or occlude a telegraph
  below the readability gate below. If atmosphere and telegraph fight,
  atmosphere loses.
- One crystal blade in Ch1; shards on attack only; no idle floating
  crystals. Corruption ambience must not imply idle shard/crystal VFX.
- POCO X6 Pro 5G (12 GB RAM) is the target class; do not use it all.
  No hard RAM/residency cap — budget by measured frame time instead.
- Candidate != done. Done = validator PASS + independent QC PASS +
  integration + user verdict. Maker != QC. QC >= 70 to show, and
  nothing below that is sent/shown as a candidate.
- Device proof is **NOT RUN until actually run on device**. Headless/
  desktop FPS is never reported as device FPS.

## Weather states (Ch1 set — add only with a slice need)
| State | Visual | Particles | Audio layers (cue) |
|---|---|---|---|
| clear | base Cainos palette, soft cloud shadows slow | motes/pollen sparse | birds/wind bed low |
| overcast | desaturate ~10%, cool tint, cloud shadows stronger | motes off | wind bed up, birds down |
| rain | cool-blue tint, streaks + splash rings, puddle sheen optional | rain + splashes (capped) | rain bed, distant thunder rare |
| storm | rain + wind gusts (grass/tree sway cue), darker | rain + leaves/debris sparse | rain loud, wind gusts, thunder |
| corruption | purple/violet drift at edges, slow pulse, motes rising | corruption motes (capped, sparse) | low drone layer, wind thinned |

Transitions: crossfade tint + particle rate + audio gains over
3–8 s; never pop. One state at a time; corruption is an overlay
intensity (0–1) that can combine with clear/overcast, not with storm
in Ch1 (readability).

## Tint palettes (Cainos-safe)
- Tint by multiplying/lerping toward a *measured* Cainos-family colour,
  not by inventing new hues. Sample the anchor sheet; record hexes used.
- Keep value separation: ground vs path vs obstacle vs character must
  survive in greyscale at game size under every tint (check, don't assume).
- Saturation: weather may desaturate; it may not push any gameplay
  colour toward telegraph RED or toward Elyra's vivid purple identity
  colours (false signals).
- Corruption purple is ambience, Elyra purple is identity — keep them
  separable by value/placement (edges/ground drift vs character).
- Cap tint strength so 1px outlines stay visible at game size; if
  outlines vanish, tint is too strong regardless of mood.
- Record per state: tint hex, strength %, desaturation %, measured
  off-palette count introduced (target 0 new gameplay hues).

## Particle caps (Android / POCO — starting caps, verify by profiling)
Caps are ceilings to prove on device, not promises. Start here, lower
if frame time says so; raising a cap needs measured headroom.
- Total live ambience particles on screen: **<= 600** (all emitters).
- Rain streaks <= 350; splash rings <= 120; motes <= 80;
  corruption motes <= 80; leaves/debris <= 40.
- One full-screen overlay quad max (tint/vignette); cloud shadows are
  one shader layer, not stacked transparent sprites.
- No per-particle lights, no screen-space blur/refraction in Ch1.
- Particle textures tiny (<= 64x64), nearest-neighbour, no mip shimmer.
- Update: ambience logic on a timer (4–10 Hz), not per-frame script;
  emitters GPU/CPU choice per particles-vfx + measured cost.
- Off-screen emitters culled/paused; weather pauses in menus/dialogue
  close-ups if it competes with text.
- Frame budget: ambience must not cost > ~2 ms/frame on device at
  target FPS; report measured ms, not "feels fine".

## Audio layering link (cue sheet only)
For each state give audio-design: layer list, target gain relative to
music/dialogue, fade times, intensity mapping (e.g. rain gain follows
particle rate), and ducking rule (dialogue/combat cue ducks ambience).
Ambience never masks combat telegraph audio cues. Listening check is
NOT RUN until a human/agent actually listened on target output.

## Readability gate (RED telegraph preserved — PASS/FAIL)
Under worst-case state (storm or max corruption) at game size:
1. Telegraph RED hue/value unchanged within tolerance; telegraph edge
   visible against ground, path, and shadowed ground.
2. Enemy silhouettes + Elyra readable in greyscale screenshot.
3. Path/exit/pickup still findable by a fresh eye in <= 3 s.
4. Rain/corruption particles never form shapes that read as attacks,
   pickups, or telegraphs (no red/orange particles, no ring bursts
   that mimic telegraph rings except dim splash rings).
5. Text/UI unaffected (ambience under UI layer, always).
Any fail = reduce intensity/tint/particles and re-check; do not
"fix" by changing telegraph colour.

## Workflow
1. State the slice need: which Ch1 beat/area, which state, why.
2. Pick tint from measured Cainos hexes; record values (above).
3. Set particle counts under caps; hand emitter build to particles-vfx,
   shader uniforms to blazium-shaders, cue sheet to audio-design.
4. Integrate behind a single weather controller (state + intensity +
   corruption 0–1); areas request states, they don't hand-roll overlays.
5. Proof: same-camera screenshots per state at game size + greyscale +
   telegraph-under-weather shot (blazium-visual-proof method).
6. Independent QC (maker != QC) scores readability, palette, caps;
   QC >= 70 to show user; below = redo, don't send.
7. Device run on POCO for FPS/frame-time + touch readability; until
   then report device = NOT RUN. User verdict closes it.

## Pitfalls
- Pretty rain that hides telegraphs/enemies — the classic fail; gate first.
- Tinting by eye with new hues -> off-palette drift from Cainos anchor.
- Stacking transparent overlays (fill-rate) instead of one tint + one
  cloud-shadow layer.
- Particle counts tuned on desktop; POCO fill-rate/thermal differs.
- Corruption purple swallowing Elyra's purple identity.
- Weather popping on area change; always crossfade, persist state.
- Ambience audio masking dialogue/combat cues; duck, don't just lower all.
- Reporting desktop/headless FPS as device proof. NOT RUN until run.

## Proof / report format
State(s) + area · tint hex/strength/desat + off-palette count ·
particle counts vs caps (per emitter + total) · readability gate
PASS/FAIL per item with game-size + greyscale image paths ·
audio cue sheet handed off (listening PASS/FAIL/NOT RUN) ·
device FPS/frame-ms PASS/FAIL/NOT RUN (POCO named when run) ·
independent QC score + maker/QC names · candidate status (never
"done" without user verdict).
