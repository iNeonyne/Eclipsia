# Eclipsia — South models (Ch.4 Kingdom of Dust + Ch.5 Ember Remnant)

Candidates, not final. Plan: `studio/MODELS-WHOLE-GAME.md` §6a + §1 budgets.
No characters/enemies/bosses/gods/humanoid statues. Registry checked first
(no South ids existed); registry NOT edited by this batch — see `manifest.json`
(id, path, tris, status=candidate; 86 entries = 43 LOD0 + 43 LOD1).

## Contents (43 groups)
- `kharum/` 8 — clan tents ×3 sizes, communal-pot fire circle, story-fire ring,
  hunt-law totem/bone arch, clan banner rows, **empty-gathering state** (tents struck).
- `thornpaw/` 4 — hunting shelter, hide racks, tracking-marker set, thorn palisade (gate gap).
- `slowriver/` 6 — hollow tree-house shell, riverbank pieces, storyteller circle,
  reed beds, **dry channel (Ch.4) + flowing channel (Ch.5)** state pair.
- `dustmarket/` 5 — caravan wagons ×2 (covered/cargo), awning set, toll arch, rumour notice wall.
- `ruins/` 4 — sandstone ruin shell, aqueduct span, broken aqueduct, dry fountain plaza.
- `wilderness/` 8 — mesa set, badlands rock set, thorn thicket, drought-crack strips
  (K-CORR south skin), spring source, shade tree (signature), warm-canopy set,
  Ashkar hunt-standard (prop only).
- `sanctuary/` 1 — South dressing (bone/cloth/amber stone) for K-SANCT; shrine reused.
- `ground/` 7 tiles + 7 seamless 256 textures — badland earth, cracked dry,
  warm-forest floor, riverbank sand, caravan road, spring/wet, ash-ember.
- `textures/south_atlas_512.png` — shared 8×4 pixel atlas, nearest-filtered in materials.

Each GLB: LOD0 visual + `COL_` proxy boxes where blocking (reed beds and
drought-crack strips are walk-over, no COL); `_LOD1.glb` ≈50–68% tris.
Origin ground centre, metres, Z-up authored / Y-up GLB. LOD0 tris 348–2,212
(ground tiles 24), all under §1 caps; details in `build_report.json`.

## Reuse (~65%)
Kit language from `models-ch2` (arch/wall/column/rubble/stall/rack helpers)
re-skinned sandstone + clan cloth; registry ids NOT duplicated, dressing/variant
only: `west_prop_market_stall`, `west_prop_trader_cart`, `west_veg_reeds`,
`prop_briar_shrine`, `west_prop_crates_barrels`, `west_prop_fence_straight`,
Ch.2 drying-rack and dry-fountain kits, K-CORR spike kit. New signature meshes:
tents, bone arch/totem, wagons, aqueduct, mesa, shade tree, hollow tree-house,
thorn/drought corruption skin, hunt standard.

## Colour law
White crystal = sanctuary dressing only. Purple = corruption (drought cracks,
thorn spikes, thicket heart). Red = danger accent (toll barrier, hunt standard).
No navy (West/church only) — clan colours rust/ochre/teal/plum. Amber earth,
river-teal water/shade accents.

## Rebuild
```
python3 make_textures.py
BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config \
BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts \
~/workspace/tools/blender/blender -b --factory-startup -noaudio --python build_south.py
# same env: --python render_sheet.py  -> contact_sheet.png (iso yaw45/pitch-35.264 ortho)
```

## Limits / not done
Candidates only — independent QC decides final. No device/FPS proof, no engine
import test, no animation (fire/water are static emissive geometry), interiors
none, LOD1 is core+detail subset (not decimated silhouette), some rubble/rocks
sit ≤0.19 m below origin for ground contact. Sets (markers, reed beds, canopy,
rocks) are grouped for review — instance singly in engine.
