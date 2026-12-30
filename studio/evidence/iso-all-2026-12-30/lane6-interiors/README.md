# Lane 6 interiors — separated layers candidate (2026-12-30)

Fixes old iso-interiors QC77 defect: NPCs/props/walls were baked inseparable.
Now image-gen only (4 sheets in `raw/`), scripts cleanup/proof only
(`make_lane6.py`: magenta chroma-key, magenta-shadow→warm brown, desaturate
0.68, darken, 96-colour quantize, component slicing, proof composition/grades).
No procedural/handmade art. No raw Cainos used/fed.

## Per role
1. **hearth-room** — `sprites_rooms/hearth_room_shell.png` (empty shell, fixed
   fireplace/stairs/door/windows, NO NPC/furniture baked) + counter/table/
   bench/notice/barrel/plant placed from separate sprites in proof.
2. **cottage-room** — `sprites_rooms/cottage_room_shell.png` + hearth_cottage,
   bed, round_table, chair, kitchen_shelf, spinning_wheel sprites.
3. **smithy-room** — `sprites_rooms/smithy_room_shell.png` (stone, chimney
   breast, wide door) + forge, anvil, quench_barrel, weapon_rack, grindstone, crate.
4. **floor/wall set** — `sprites_floor_wall/` 24 sprites: wood/stone/earth
   diamond floors, 2 rugs, NW/NE walls, window walls, door walls, low corner,
   skirting x3, stairs, wood/earth platform blocks.
5. **furniture set** — `sprites_furniture/` 19 sprites: long_table, bench,
   stool, chair, bed, round_table, wardrobe, chest, barrel, crate,
   spinning_wheel, anvil, quench_barrel, grindstone, workbench, pew,
   offering_table, plant_pot, rug_diamond.
6. **fireplace/counter/shelves** — `sprites_features/` 10 sprites:
   fireplace_inn (lit), hearth_cottage (lit), forge (glowing), counter_inn,
   counter_shop, weapon_rack, shelves_jars, notice_board, kitchen_shelf, altar.
+ **sanctuary variant** — `sprites_rooms/sanctuary_room_shell.png` (arched
  windows, altar platform) + altar/pews/offering_table sprites.

## Spec / data
- 2:1 iso, 64x32 diamond tile, Elyra locked 48px native (96px in 1280 proof, 2x),
  Cainos muted, outline #4F2913 target (generated outlines brown family, not
  palette-locked pixel-exact yet), warm brown shadows, SE light.
- `anchors_collision.json`: 8 anchors/room (proof + native xy, unlifted-anchor-y
  Y-sort), 8x6 collision grid/room (# wall X furniture . free E entrance
  A aisle>=2 N npc station P player talk tile), entrance south cutaway gap,
  aisle E->A->P clear of furniture.
- Proofs 1280x720: `proof_<room>_day/night/numbered_1280x720.png` x4 rooms,
  `proof_all_daynight_1280x720.png`, 3 sprite-sheet proofs. Night = grade +
  warm hearth/forge/altar pools (proof only, not engine lights).

## Honest status / known defects for independent QC
Candidate only, final 0, Gate 1A 0/18, no self-QC, user verdict + device NOT RUN.
- Proof composition scale: shell doors/furniture read large vs 96px Elyra
  (~1.3-2x); integration must rescale sprites to native footprints, not proof px.
- Hearth-room shell fireplace is unlit in shell; lit fireplace_inn sprite exists
  separately but was not overlaid (would double the chimney).
- Sprites are sheet-sliced at generation resolution, not yet downscaled/
  palette-locked to native 64x32/48px family or Unfaker-locked; contact
  shadows are soft alpha, need binary-alpha cleanup at native size.
- Sanctuary altar has cross/candle iconography — canon check owed.
- Collision grids are authored maps matching proof layout intent, not yet
  engine-walked; Y-sort walk-loop NOT RUN.

## QC74 FAIL fixes (2026-12-30, `fix_lane6_qc74.py`)
Cleanup/rescale/recolour of existing image-gen art only; originals in `variant_qc74_prefx/`.
- `sprites_native/` (57 sprites): furniture/features/floor-wall/rooms rescaled to
  48px-Elyra native footprints (chair 28w, long_table 96w, counter_inn 112w,
  wall_door 64w, shell 300w so door ~64 native); proof at 2.6x, Elyra 125px proof.
- Pink/maroon contact-shadow strips removed (alpha70 layer deleted + bottom-zone
  maroon->warm brown), binary alpha, 48c palette lock, near-black->warm brown.
  Source sprites also cleaned in place.
- Placements all inside floor; entrance + centre aisle clear; Elyra in aisle;
  offering table at altar (not entrance), spinning wheel/crate/barrel inside,
  notice board at wall, duplicate anvil removed (forge bakes anvil).
- Hearth lit overlay (`sprites_native/hearth_lit_overlay.png`, existing hearth-fire
  art) aligned to shell firebox day+night; night pools match sources only.
- `anchors_collision.json`: per-sprite native anchors (57) + actual placements +
  distinct collision grid per room.
Still owed: independent re-QC, user verdict, engine Y-sort/collision walk, altar canon.
Candidate only, strictly-final 0, Gate 1A 0/18.
