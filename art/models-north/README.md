# Eclipsia North — Ch7 Frozen Archive + Ch8 Inland Sea (candidates)

Source: `~/workspace/studio/MODELS-WHOLE-GAME.md` §6c + §1 budgets.
Status: **candidate, not final** (independent QC decides final). No characters /
enemies / bosses / gods / humanoid statues. Registry not edited (per brief);
`manifest.json` carries id/path/tris/status for registry merge.

## Contents
- 31 model groups (GLB, origin ground-centre, metres, Z-up in Blender / Y-up GLB):
  - Lirathen (6): archive tower+wings hero on frozen-lake plinth, pale houses ×2,
    frozen-lake plaza + ice paths + frozen basin, memory-keeper hall,
    black-ice preservation slabs/vaults.
  - Palewood (4): snow-roof pine-village shell, healer/scholar dressing,
    herb-drying racks (Millow reuse, snow skin), signature snow pine.
  - Exile's Rest (3): rough shelter + lean-to + fire pit, palisade + watch
    platform, distrust cordon (rope, red danger flags, warning boards).
  - Tidewatch/Inland Sea (8): shore house, dock/jetty, beached boats ×2
    (sound + wrecked), beacon, shore rocks, inland-sea horizon backdrop,
    Eclipse Memory arena ring (standing stones, eclipse arch/disc, black-ice
    heart, red telegraph ring).
  - Wilderness (8 incl. states): ancient pine set, snow ruin shell (K-RUIN skin),
    frozen waterfall, ice-cave entrance, meltwater stream **frozen + thawed**,
    bloom scatter (post-cleansing) + snow scatter (frozen counterpart).
  - Sanctuary dressing (2): pale stone/mint cloth + **frozen/corrupted** state
    (black-ice crystal, purple core). Dressing ring for reused K-SANCT shrine.
- 7 ground sets in `ground/`: snow, pine-forest floor, frozen lake, black ice,
  meltwater/mud, shore shingle, archive marble-pale — 256px seamless-ish albedo
  PNG + 4×4m tile GLB each.
- `textures/north_atlas_512.png`: shared 512×256 pixel atlas, 8×4 cells of 64px
  (~64px/m), Nearest filtering.
- LOD1 GLBs for buildings/trees/hero/arena/backdrop (ratio ≈0.50–0.56);
  small props/dressing/ground have no LOD (culling/instancing).
- Every GLB contains `COL_*` collision proxy box(es); specials separate:
  archive/hall `DOOR`, beacon `BEACON_LAMP`.
- `contact_sheet.png`: all 38 entries, ortho pitch ≈-35.264° yaw 45°.

## Colour law
Pale mint / white / deep pine. Snow/ice white is matte environment; glowing
white crystal only in sanctuary dressing (frozen state turns black-ice).
Purple = corruption (black-ice seams/cores/rings). Red = danger only
(cordon flags, arena telegraph). No navy (West/church only); banners mint.

## Budgets (LOD0 tris, see manifest)
Archive hero 5,756 (cap 8k) · arena set 4,012 (cap 12k) · buildings
948–2,420 · snow-pine group 1,456 (cap 1.5k) · props/dressing 530–1,916
(group sets, plan §6c ranges) · backdrop 1,410 · ground tiles 24.
No model over its cap.

## Reuse (registry checked, no duplicates)
All ids `north_*` are new; no North entries existed in MODEL-REGISTRY.md.
Kit language re-skinned ~65% from West/Ch2: house/roof/column/steps kit,
Millow herb racks, west pine → snow pine, K-RUIN → snow ruin, K-SANCT
dressing ring, Ch2 arena ring language.

## Rebuild
```sh
python3 make_textures.py
BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config \
BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts \
~/workspace/tools/blender/blender -b --python build_north.py   # exit 0
# same env: blender -b --python render_sheet.py
```
Blender 5.2.4 headless, procedural Python (`build_north.py`).

## Known limits
- Candidates only; no in-engine/device proof, no independent QC yet.
- Small negative z_min (−0.05…−0.45m) on snow lumps/rocks/dock piles/backdrop:
  intentional ground/water contact sink.
- Backdrop is a flat vista shell, not playable geometry.
- Ground sets are albedo only (normal/rough to be derived at integration).
