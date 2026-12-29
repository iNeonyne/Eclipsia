# 109 — Audio Spaces: Reverb, Occlusion & Ambience Layers

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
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
  Acoustic zones are presentation only — never a traversal
  border or story-flag load gate (LEDGER D28); a sealed gate's
  far side sounds like the open region it is.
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
  pooled SFX ≤16 **including** critical telegraph/aggro reserved
  ≥2 inside that cap, never stolen — component maxima sum to 22,
  leaving 2 voices of headroom under the ≤24 total); reverb zones ≤8 per 64 m cell, ≤2 active
  presets crossfading; zone crossfade 0.8–1.5 s with ≥1 m
  hysteresis; occlusion step = low-pass 800 Hz + −6 dB
  (critical audio floor: ≥−3 dB, low-pass ≥2 kHz, always
  audible); emitter cull radius ≤18 m, full detail ≤9 m;
  audio CPU ≤1.0 ms/frame, resident audio ≤32 MB/cell ring as a
  **planning guide inside the D27 no-hard-RAM-cap guides**
  (BOUNDARIES; over-guide = WARN debt to optimise/stream, not a
  hard-cap FAIL by itself)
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

## 5. Worked examples [Proposal — NOT RUN]
### 5.1 Seven-signature walk (AS1/AS3)
Walk plaza → street → orchard → ford → shrine terrace →
battlefield sanctuary → hero interior (§2) in one pass,
logging zone, preset and ambience stack per leg (14 buses).
Pass reading: each space is recognisable by ear (§0), plaza
stays corruption-free [Canon], sanctuary reads as quiet
safety (95). The shrine terrace is an open structure, not an
interior zone (43); facade houses carry no interior zone.
### 5.2 Boundary crossfade (AS2)
Cross a zone boundary back and forth across the hysteresis
band (§1): crossfade runs its §1 course, no hard cut, no
flapping between presets when standing on the boundary
(43 enter/exit states). Log crossfade times (§4); a cut or
a flap is AS2 FAIL even if each preset sounds right alone.
### 5.3 Occluded emitter, critical floor (AS2)
Place a non-critical emitter behind a building/wall: it
takes the authored §1 occlusion step. Trigger a telegraph/
aggro cue from the same occluded position: it stays at or
above the §1 critical-audio floor, always audible
(07 fairness). Footstep material choice itself is 99's;
109 only places it in the zone (§1).

## 6. Failure modes
| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Hard cut at boundary | Ambience/music snaps between zones | Crossfade/hysteresis not applied (43) | AS2 |
| Boundary flapping | Presets oscillate standing on an edge | Hysteresis band missing or ignored (§1) | AS2 |
| Critical cue buried | Telegraph/aggro inaudible behind wall | Occlusion applied below the §1 floor (07) | AS2 |
| Voice/layer overrun | Dropouts, stolen critical voices | §1 budgets exceeded; reserved voices not protected | AS1 |
| Corruption in plaza | Corruption layer audible in plaza | State-layer table (73) breach [Canon] | AS3 |
| Facade interior zone | Facade house sounds like an interior | Zone map ignores 43 hero-interior slice (§2) | AS1 |
| Budget claimed unmeasured | §1 numbers cited with no profiler run | No device profiler capture (§3) | AS1 |

## 7. Evidence template (copy per ticket)
```text
109 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>  Device/build: <device, dev build id; speaker/headphones>
  Zone map: <seven Ch1 signatures (§2), preset + layer stack each>
AS1 profiler: <worst-view voices/layers/CPU/memory vs §1 budgets>
AS2 boundary/occlusion: <crossfade times logged; boundary-flap test;
  occluded critical-cue audibility vs §1 floor; hard cuts Y/N>
AS3 listening: <Neonyne verdict ref; plaza corruption-free Y/N>
Verdicts: AS1 <PASS|FAIL|NOT RUN> AS2 < > AS3 < >
  (NOT RUN until profiler + listening evidence exist on device;
  editor playback closes neither AS1 nor AS3)
```
