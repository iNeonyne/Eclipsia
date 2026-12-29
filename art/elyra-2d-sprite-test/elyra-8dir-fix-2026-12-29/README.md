# Elyra 8-direction sprite fix — candidate, 2026-12-29

Candidate only. Not final art, not integrated, user look verdict owed.
Gate 1A 0/18, strictly-final art 0.

## Source
- Canonical front: cell 1 of `workspace/user/files/1000536769_20_409g.png`
  (user final design; 2D characters/mobs, 3D world).
- Redraw 1 (superseded): `../media-generation-redraw-the-character-in-the-fi-0-541c51a6-0f40-450d-954e-837164bf4951.webp`
  — both profiles faced screen-left, rejected for direction coverage.
- Redraw 2 (used): `../media-generation-redraw-the-character-in-the-fi-0-08d347a6-d81c-4791-9539-0fbc87f8692c.webp`
- Prototype poses: `../media-generation-using-the-top-left-front-figur-0-c779f2a0-1a4f-4f8f-9772-a15e1342aab2.webp`
- Build script: `../build_elyra_8dir_fix.py` (border flood-fill background
  removal protecting white hair/halo, purple-ringed white lining gaps filled,
  fixed baseline y=700 in 512x768 cells, one scale for all 8 directions).

## Outputs
- `elyra_8dir_numbered.png` — numbered, 384x576 cells on dark.
- `elyra_8dir_numbered_game_size.png` — numbered game-size, 256x384 cells.
- `elyra_8dir_master_512x768_transparent.png` — transparent master sheet 2048x1536.
- `cells/elyra_dir1..8_512x768.png` — individual transparent master cells.
- `elyra_prototype_numbered.png` / `elyra_prototype_numbered_game_size.png` —
  1 IDLE / 2 RUN / 3 DASH / 4 ATTACK, one direction (front-left diagonal).
- `elyra_prototype_master_512x768_transparent.png`, `prototype-cells/`.
- `stats.json` — per-cell source/figure sizes, scale, baseline.

Direction order (screen facing): 1 FRONT, 2 FRONT-LEFT, 3 LEFT profile,
4 BACK-LEFT, 5 BACK, 6 BACK-RIGHT, 7 RIGHT profile, 8 FRONT-RIGHT.

## What improved vs the 8-view source sheet
- Profiles now face opposite directions; cell 7 (right profile) correctly shows
  her right side: covered thigh, knee boot, no shoulder armour, scarf tail.
- Asymmetry body-fixed in all 8: her left exposed thigh / mid-thigh pointed
  boot / shoulder armour; no double-sided cell 8.
- True diagonals at 2 and 4; back view scarf tail on viewer's right, one tail.
- One scale (1.1615x) and shared baseline; figure heights 633-640px in cells.
- Transparent 512x768 master cells with margin and fixed pivot/baseline.

## Honest flaws — still FAIL production
- Cell 8 is still near-front, not a true 45-degree diagonal; spacing uneven.
- Scarf tail missing/merged into cloak in front views 1, 2, 8; tail length
  and cloak lining amount still drift; cell 6 cloak is a closed bell hiding
  body/armour/leg; cell 4 open back partly covered, head turn ambiguous.
- Halo size/tilt/segment drift (larger, more tilted in 5-7); back hair still
  helmet-like in 5-6; bodice gem/chains faint in diagonals; glove/arm detail
  merges into cloak at game size (black-on-black in 6-7).
- White patches remain in cloak lining (cells 1, 2, 6, 8) and white gap
  between boots in 4 and 8; flood-fill fringe on dark edges.
- Source figures ~546px tall upscaled 1.16x to master — soft, not native
  512x768 detail. Eye-level view, not true isometric elevation.
- Prototype is 4 single key poses, not animation frames: run scarf streams
  to the wrong side, dash proportions squashed, attack slash baked in and
  both boots read thigh-high, no part separation/layering, no painted-under
  torso. Direction of prototype poses is front-left diagonal only.

## NOT RUN
User look verdict, in-engine import/sorting/occlusion, device/FPS/touch,
animation cycles, 16/32 directions, integration. Do not multiply to 16/32
until one direction prototypes cleanly at game size.
