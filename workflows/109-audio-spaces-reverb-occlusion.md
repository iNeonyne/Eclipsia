# 109 — Audio Spaces: Reverb, Occlusion & Ambience Layers

> Owner (BOUNDARIES): how places sound — reverb zones, audio
> occlusion, ambience layering, interior/exterior transitions.
> 14 music/SFX/buses, 43 interiors, 99 surface response,
> 102/72 atmosphere state. Scout gap 2026-12-28: "occlusion
> audio" in 0 files. [Canon] [Proposal]. Listening verdict
> is Neonyne's gate.

## 0. Verdict
[Proposal] Every space has an acoustic signature Elyra can
learn: plaza open, shrine stone-quiet, ford water-forward.
Few zones, authored, crossfaded — no per-wall simulation.

## 1. Rules
- Closed zone set per area (interior stone/wood, street,
  plaza, orchard/field, water edge, ruin, sanctuary): one
  reverb preset + ambience layer stack each (14 buses own mix).
- Transitions crossfade on zone boundaries with hysteresis
  (43 enter/exit states); never hard-cut ambience or music.
- Occlusion is authored simplification: behind-building/wall
  = low-pass + level step for emitters, not raycast-per-source;
  gameplay-critical audio (telegraphs, aggro) never occluded
  below audibility (07 fairness).
- Ambience layers follow state: day/night/weather (72, later),
  corruption presence (73), town life (47); sanctuary ambience
  is quiet safety (95), corruption never in plaza [Canon].
- Budget: pooled emitters, distance culling (08/14); phone
  speaker first, headphones second.

## 2. Chapter 1 slice
Plaza, street, orchard, ford, shrine interior, sanctuary:
six signatures, one walk demonstrates all.

## 3. Ticket checklist
Zone map + presets · boundary crossfade audit · critical-audio
occlusion test · state-layer table · Neonyne listening pass.

## 4. Gates (NOT RUN)
AS1 zone signatures distinct · AS2 no hard cuts · AS3 critical
audio audible · AS4 budget pooled/culled · AS5 plaza law ·
AS6 Neonyne listening verdict.
