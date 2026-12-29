# Proof 2 — Quaternius small room, high top-down (offline Blender)

`02_quaternius_small_room_topdown.png` — 1280×720, numbered badge "2"
bottom-left (small post-render overlay; everything else is the render).

Built **offline in Blender CLI only** (`~/workspace/tools/bin/blender`,
5.2.4 LTS, no Blender MCP). Unity was not run and no Unity scene/project
files were touched. Reproduce with:

```
~/workspace/tools/bin/blender -b --factory-startup -P render_quaternius_room.py
```

(~3.5 min on this VM; then re-add the "2" badge if wanted.)

## What is in the frame

Small room interior, 6 m × 4 m, two-wall cutaway (back + left walls;
front/right open) so it reads from an angled high top-down orthographic
camera (~50° elevation, ortho scale 10.7). All kit pieces at native
scale, unmodified geometry. The only non-kit element is a plain muted
ground plane outside the room plus lights/camera.

Models used (glTF, from
`art/third-party-cc0-2026-12-29/quaternius/glTF/`):

| Model | Count | Role |
|---|---|---|
| `Floor_WoodLight` | 6 | 2 m × 2 m floor tiles, 3 × 2 grid |
| `Wall_Plaster_Straight_L` | 2 | back-left segment, left-wall north segment |
| `Wall_Plaster_Straight_R` | 1 | left-wall south segment |
| `Wall_Plaster_Window_Wide_Flat` | 1 | back-centre segment (1.20 m window hole) |
| `Window_Wide_Flat1` | 1 | window insert in that hole |
| `Wall_Plaster_Door_Flat` | 1 | back-right segment (1.296 m door hole) |
| `DoorFrame_Flat_WoodDark` | 1 | door frame |
| `Door_1_Flat` | 1 | door leaf, hinged ajar 35° into the room |
| `Prop_Crate` | 3 | two stacked, one single |
| `Prop_Vine1` | 1 | hanging vine on back wall |

Textures: the kit's own PNGs from `…/quaternius/Textures/`
(plaster/brick/wood-trim base colour + normal + ORM/roughness,
vine leaf). The glTFs reference bare filenames, so the script repoints
Blender's image paths at `Textures/` after import (the vine is
referenced as `T_VineLeaf_png.png` but shipped as `T_VineLeaf.png`;
script handles that). All 13 referenced textures resolved; none missing.

## Licence

Quaternius Medieval Village MegaKit, standard/free version.
`License_Standard.txt` in the kit folder: **CC0 1.0 Universal**
(public domain dedication), models by @Quaternius. The standard version
contains only part of the kit; PRO/SOURCE versions are paid and were
**not** used or purchased. No downloads were made for this proof.

## Flaws / honest limits

- **Renderer is Cycles CPU, not realtime.** Eevee cannot run headless in
  this VM (no `libEGL.so.1`; borrowed Mesa libs crash Blender). Soft
  shadows/GI here will not match a Unity URP frame; judge geometry,
  textures and readability, not final lighting. "Standard" view
  transform, sun + area fill, 48 samples + denoise.
- **Walls are layered planes, not solids.** Plaster/brick faces are
  single double-sided planes ~0.2 m apart with timber trim boxes; the
  thin open edge is visible at the right wall end and along the top.
  No wall cap, skirting or corner post piece was used; NW corner braces
  from the two walls intersect, and diagonal timber braces end abruptly
  at segment joints (kit design, visible on the left wall).
- **No furniture in the standard kit.** No table/chair/bed/shelf pieces
  exist in this pack, so the room is dressed with crates only — the
  1.08 m crates read chunky and the room feels empty. Interior
  furnishing would need another source or custom models.
- **Monochrome brown palette.** Floor, crates, door and trim all share
  the same wood-trim texture family; `Floor_WoodLight` is still quite
  saturated orange-brown and plank grain repeats uniformly across tiles
  (seams are invisible, but so is any variation). Floor slab is only
  2 cm thick, so open edges look paper-thin/floating.
- **Window glass is opaque grey** and the open door shows blank ground;
  no exterior set dressing, so openings read as flat shapes.
- **Vine is an exterior prop used indoors**; leaves are flat alpha
  cards, noticeable at this size.
- **Cutaway only:** no front/right walls, roof, ceiling, or character
  scale reference (characters are placeholders-only by current
  direction, so none was added). Door leaf 2.13 m, walls 3 m, window
  sill ≈0.94 m — proportions are plausible but untested against a
  character at game size.
- Import quirk worth knowing for Unity/glTFast too: pieces are authored
  with interior face at local origin plane (brick wainscot at z=0,
  plaster 0.2 m behind), door origin is its hinge edge offset from the
  hole centre, and the door is ~0.18 m narrower than its hole — the
  frame piece is what covers the gap.

## Verification

- PNG is exactly 1280×720, non-blank (13,811 unique colours in a
  320×180 downscale; per-channel stdev 34–49).
- SHA-256: `cce575376f0d559b62a4d6ae26ec469767f1a7b3db0272768b2b2f5353d1daef`
- Status: candidate proof only — not integrated, not final art, user
  look verdict pending. Independent QC not run by this lane (maker).
