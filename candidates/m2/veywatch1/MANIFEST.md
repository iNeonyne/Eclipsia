# m2veywatch1 — Veywatch watchtower/fort candidate

**Maker QC 45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 7 · scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
pipeline NOT RUN. No raw store art, no spend/publish/push/integration.
Not sent shared.

## Contents
44 GLBs, 12,302 tris, metres +Y base y=0 facing −Z, vertex colours flat,
muted Cainos palette. 30 envkit2 GLBs reused verbatim (sha256 byte-identical
verified) + 14 new (7,342 tris):

- `vey_keep_a` 1,233t — tapered octagonal stone keep, course bands, stone
  patches, battlement crown, timber hoarding gallery, lit cabin windows,
  steep shingle pyramid roof with rows, finial + pennant, arched door +
  steps + twin lanterns, arrow slits, hanging banner with gold crest
- `vey_curtain_wall_b` 540t — 4.8m curtain wall, walkway, battlements,
  arrow slits, end piers, moss
- `vey_gatehouse_c` 1,172t — twin turrets with shingle cone roofs,
  battlemented arch block, banner crest, raised portcullis, open doors,
  hanging lanterns
- `vey_corner_turret_d` 520t — round turret, battlements, shingle cone
  roof, pennant, door, banner, lantern
- `vey_barracks_e` 622t — timber-framed barracks, 4 lit windows, door +
  lantern, shingle gable roof with rows, chimney
- `vey_stable_f` 614t — open stalls with gates, hay, lanterns, shingle roof
- `vey_well_g` 380t — stone well, shingle canopy, windlass, bucket, lantern
- `vey_ballista_h` 357t — wheeled ballista, bow arms, string, bolt, winch
- `vey_supply_i` 606t — stacked crates, banded barrels, sacks, spear bundle
- `vey_brazier_j` 270t — iron brazier, ember bed, flame
- `vey_banner_pole_k` 139t — banner pole with gold crest + lantern
- `vey_wall_stairs_l` 390t — stone wall stairs, side walls, battlement landing
- `vey_drawbridge_m` 320t — plank drawbridge, iron straps, chain links, posts
- `vey_lantern_post_n` 179t — arm lantern post with small banner

96 placements (`scene_placements.json`): keep hero back-centre, gatehouse +
drawbridge foreground on S-curve stone path, curtain walls back/sides,
corner turrets, barracks right, stable left, well/ballista/supply yard,
wall stairs, braziers/banners/lanterns along path, dense pine backdrop +
side walls, undergrowth/ground-variation clusters — no checker, no slab
path. Faceted ground variation + worn fort yard/path.

`stats.json` per-mesh tris/size; `anchors.json` collision cylinders
(keep/gatehouse/turret/wall/barracks/stable/well/ballista/supply/brazier/
banner/stairs/lantern/trees/rocks), walkthrough rest, LOD1 notes, and
door/door-lantern/banner/gallery/pennant, gate lantern/crest/portcullis,
lantern-post, brazier-flame, banner-pole and well bucket/lantern anchors.
Script `m2_veywatch1.py` in pack + workspace root.

## Proof
`proof_scene_480x270_day.png` / `proof_scene_480x270_night.png` visually
verified — keep/gatehouse/turrets/walls/barracks/stable read as a fort,
braziers/banners/lanterns read, dense calm; night brazier + lantern glow
pools. `preview_sheet.png` all 44 meshes. Iterated once (zoom-out, spread
heroes, front walls removed, lighter roofs, preview sheet rows fixed).
All 44 GLBs re-parsed post-write (magic/length/tri-count asserted).

## Fails
Procedural Python forms (not Marmor/Blender); roofs read broad from above,
shingle rows coarse; ground sides still flat olive at frame edges; yard
centre busy at 480×270, small props (ballista/well/supply) partly merge
into clutter; path partly hidden behind gatehouse/braziers; vertex-colour
only, no texture; banners/pennants stiff; painter-sort proof composite
backdrop/shadows/night pools. COL/LOD untested; scale vs Elyra/house,
beside-real Robert-K, in-engine NOT RUN.
