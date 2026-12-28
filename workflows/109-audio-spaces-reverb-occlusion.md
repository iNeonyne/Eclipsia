# 109 — Audio Spaces: Reverb, Occlusion & Ambience Layers

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: how places sound (reverb zones/occlusion/ambience layers). Neighbours: 14 music/SFX/buses, 43 interiors, 99 surface/footstep material response (pointer only), 72 atmosphere state. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 109 maker; unblock = body evidence.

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
- Footstep/surface material sounds = 99 (pointer only); 109
  only places them in a space (zone reverb/occlusion).
- **Numeric budgets [Proposal, prove on device]:** voices ≤24
  concurrent total (music ≤2 streams, ambience ≤4 layers,
  pooled SFX ≤16, critical telegraph/aggro reserved ≥2 and
  never stolen); reverb zones ≤8 per 64 m cell, ≤2 active
  presets crossfading; zone crossfade 0.8–1.5 s with ≥1 m
  hysteresis; occlusion step = low-pass 800 Hz + −6 dB
  (critical audio floor: ≥−3 dB, low-pass ≥2 kHz, always
  audible); emitter cull radius ≤18 m, full detail ≤9 m;
  audio CPU ≤1.0 ms/frame, resident audio ≤32 MB/cell ring
  (music/ambience streamed, SFX loaded, 48 kHz per 14 §14 owner rate); duck
  −6 dB under dialogue/transition (105), restore ≤0.5 s.
  Phone speaker first, headphones second; ffmpeg is the
  installed audio conversion tool (no Audacity/LMMS/sox).

## 2. Chapter 1 slice
Plaza, street, orchard, ford, shrine terrace (open structure,
43 — not an interior), battlefield sanctuary (the sole Ch1
sanctuary, 95), and one hero-interior signature reused across the
3 Ch1 hero interiors (43; every other house is a facade with no
interior zone): seven signatures, one walk demonstrates all.

## 3. Ticket checklist
Zone map + presets · budget profiler run · boundary crossfade
+ critical-audio test · state-layer table · listening pass.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
AS1 budgets in §1 held in profiler (voices/layers/CPU/memory) worst view · AS2 critical audio (telegraph/aggro) never occluded below audibility floor in zone-boundary test; no hard cuts (crossfade times logged) · AS3 Neonyne listening verdict, plaza corruption-free. Owner: 109 maker; AS1/AS2 independent code QC. NOT RUN.
