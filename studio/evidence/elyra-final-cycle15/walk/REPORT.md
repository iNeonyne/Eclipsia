# Elyra walk cycle — cycle15 lane3 (candidate)

Status: **CANDIDATE only.** Procedural cutout/warp animation from the three
locked refs. Not hand-authored final art, not integrated, no git/commit/push,
no workflows touched. Look/identity verdict is Neonyne's.

## Inputs (locked refs, 512x768, 128c, black bg)
- S (front): `~/workspace/elyra-res/front-fixed-512x768-128c.png`
- N (back): `~/workspace/elyra-res/back-fixed-512x768-128c.png`
- W (side, facing left): `~/workspace/elyra-res/side-nocore-512x768-128c.png`
- E: horizontal mirror of W (scarf side flips — standard mirror pair caveat).
- SHA-256 of each ref is recorded in `metrics.json`.

## No crystals
The refs contain detached white shards around the figure. Only the largest
connected component (the figure) was kept; all detached shards/specks were
removed (S 11,107px / N 9,066px / W 6,959px removed, plus a white shard tip
touching the side scarf tail erased separately). No crystal/shard layer was
authored. The gold halo remains (it is part of the figure in the refs; in
W/E it is a detached ring component by design).

## Method
Each ref is split into three layers by colour+geometry zones:
`body` (underlay; interior holes where scarf/skirt sat are nearest-filled),
`skirt` (side skirt panels incl. purple lining), `scarf` (neck wrap + tail).
Per frame (8 per direction, phase θ=2πf/8) each layer is warped by a smooth
displacement field with nearest-neighbour sampling (source palette preserved,
127 opaque colours/frame), composited skirt → body → scarf:
- S/N: alternating leg lift (10px master), arm counter-swing, hip sway vs
  shoulder counter-sway, 2 bobs/cycle, skirt hem sway lagging 0.7rad,
  scarf tail sway lagging 1.0rad, halo lag.
- W/E: stride shear (shin ±36px, thigh ±15px), foot lift during forward
  swing, arm counter-swing, forward lean, skirt hem trailing sway,
  scarf tail trailing + lagging sway (1.2rad).
Runtime 256x384 frames are a 2x2 average-of-opaque downsample snapped to the
master palette, binary alpha.

## Outputs (this directory)
- `frames/{S,N,W,E}/elyra_walk_<dir>_f<0-7>_512x768.png` — master frames
- `frames/{S,N,W,E}/elyra_walk_<dir>_f<0-7>_256x384.png` — runtime frames
- `layers/{S,N,W,E}/elyra_walk_<dir>_f<0-7>_{body,skirt,scarf}_512x768.png`
  — per-frame sway layers (composite order skirt → body → scarf)
- `preview_walk_{S,N,W,E}.gif` — 8f @120ms, 256x384 on dark bg
- `contact_sheet_walk.png` — all built directions x frames
- `contact_sheet_layers.png` — body / skirt / scarf / composite (f2)
- `plan_8dir.png` — 8-direction plan diagram
- `build_walk_cycle15.py`, `metrics.json` (per-frame bbox/opaque/components)

## 8-direction plan
Built now: S, N, W, E (8f each). Diagonals SE/SW/NE/NW are **plan only**:
they need a diagonal/3-4 reference or an authoring pass — squashing/blending
cardinals was deliberately not faked. The rig transfers directly: same phase
table and layer split, scarf trails opposite travel direction, skirt hem
lags 0.7rad, near leg lifts on the passing phase, far leg occluded by skirt
panel. Suggested order: SE/SW from front 3/4, then NE/NW from back 3/4,
reusing S/N leg phase so direction changes don't pop.

## Honest verdicts
| Item | Verdict |
|---|---|
| S/N/W/E walk cycles, 8f each, master+runtime | PASS (built, files above) |
| Scarf + skirt sway as separate per-frame layers | PASS |
| GIF previews + contact sheets + 8-dir plan diagram | PASS |
| No crystals/shards in output | PASS (removed; see above) |
| Diagonal cycles SE/SW/NE/NW | NOT RUN (plan only, needs refs/authoring) |
| Hand-authored final animation quality | FAIL / not claimed — procedural warp of a single static pose per view; leg/arm motion is displacement, not redrawn poses; underlay fill may show at extreme sway |
| In-engine (Blazium) integration / playback | NOT RUN (lane scope: no integration) |
| Device / playtest / listening | NOT RUN |
| Sprite validator (`tools/studio/sprite_validator.py --tier elyra`) | NOT RUN in this lane |
| Neonyne look/identity verdict | PENDING |

Known candidate artefacts to judge in the GIFs: front/back leg lift reads as
a stepping bob rather than a full stride (single-pose source); side stride is
shear-based so the boot shape stretches at extremes; scarf tail can separate
from the shoulder by a few px at max sway in N; E is a mirror (asymmetric
scarf/spine details flip).
