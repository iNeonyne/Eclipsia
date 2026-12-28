# Real-arena telegraph proof shot list (R9, review P0-5)

S6 board exists and reads in colour; re-review still partial:
no in-world combat/telegraph proof, grayscale fills wash out over
cobble, dark enemies lose silhouette on saturated purple, pool
rectangles compete. This list proves telegraphs in real arenas.
Note parallel telegraph-QC finding (agent 4/16): drawn shape ≠
strike shape for cone/line/ring/boss pool — if that fix has not
landed, capture as-is and let the reviewer score it; do not stage
around it.

## Rules

- Real Unity captures, canonical camera 2400×1080 ortho 6.0,
  gameplay HUD state as in play (state it in sidecar).
- Each shot: colour + grayscale + 50% (1200×540). Telegraph must
  read by shape+edge at 50% grayscale on every material — fill
  alone washing out over cobble/marble is a recorded defect.
- Freeze telegraph at lock moment (≥0.85 lock) and one mid-windup
  frame per shape; state windup tier (light .45 / standard .60 /
  heavy .85 / signature 1.05 s) in sidecar.
- Elyra + at least one enemy silhouette in frame; enemy must stay
  separable from ground (esp. on corruption/ash).

## Shots

| ID | Arena / ground | Telegraph | Proves |
|---|---|---|---|
| T1 | Battlefield clearing (0,27) ash/dirt, band 2 | Boss slam circle | Arena read on quiet ash; pool rectangles absent/not competing |
| T2 | Battlefield clearing | Boss sweep cone, rotated to facing | Cone direction truth (known P0 if unfixed) |
| T3 | Battlefield clearing | Boss pool | Ring vs filled-circle truth (known P0 if unfixed) |
| T4 | Crater approach (7,1) ash/grass | FrontLine cone + Swarm circle (2 telegraphs) | Multi-telegraph cap read, enemy silhouette on ash |
| T5 | Corruption front (-44,40) | Standard circle over corruption soil | Dark enemy + telegraph on saturated purple; pool fix |
| T6 | Briarford market (42,-32) cobble (staged, labelled staged) | Standard circle + line | Grayscale fill washout over cobble (re-review defect) |
| T7 | Sanctuary court (16,13) marble (staged, labelled) | Heavy ring | Telegraph + actor separation on brightest ground |
| T8 | Banner road (42,-16) cobble/dirt shoulder | Rusher line | Line lane width/tip truth over road edge |
| T9 | Briar marsh (50.6,-51) marsh/mud | Standard circle | Read over marsh checker fix; wet ground quietness |
| T10 | S6 board (rebuilt) | Circle/cone/line/ring over grass/dirt/cobble/corruption | Board regression vs fix-round-1 S6, same framing |

Staged shots (T6/T7) must be labelled `staged` in filename/sidecar —
they prove material read, not encounter design.

## Sidecar fields

Arena, ground materials under telegraph, shape, tier, windup
fraction, lock state, enemy types in frame, magenta px,
per-view renderer count. Plus reviewer prompt per shot:
"Can you tell where it is safe to stand, at 50% grayscale,
in under a second?" — yes/no recorded on scoring sheet.

## Fail conditions

- Safe area not identifiable at 50% grayscale on any material.
- Drawn shape ≠ strike volume (cone behind enemy marked, ring
  centre filled, pool centre empty-looking).
- Enemy silhouette lost on corruption/ash; pool rectangle or
  frame line is the loudest element in frame.
- Telegraph edge sorted under decorative ground decals.
