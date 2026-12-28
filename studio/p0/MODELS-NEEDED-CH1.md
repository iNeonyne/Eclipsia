# Eclipsia Ch1 — Models Needed (3D iso, pixel-texture, mobile)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Status: report only, no modelling done. Date: 2026-12-27.
Sources (section-grep only): `your_files/ch1-assets/ASSET_LIST_CH1.md`
(116 entries: Ground 20, Buildings 16, Props 26, Vegetation 11,
Characters 10, Enemies/boss 7, VFX 12, UI 14), canon grep for Briarford
locations in `ruinlight-design/gdd-canon.md`, and the existing candidates
named in the brief. Tri budgets are **proposals** unless marked measured.
VFX (12) and UI/portraits/icons (14) are not models — excluded below,
still needed as 2D/shader work. Ground (20) becomes terrain material /
pixel-texture sets on terrain geometry, not 20 separate models.

## Have (candidates, none final)

| Candidate | State | Gaps before use |
|---|---|---|
| West house `your_files/house-blender-no-textures` | Have: .blend + .glb, 63,244 tris measured, flat materials, 0 textures | Hero only at that count (playbook house-shell budget 1.5–4k per its README): needs pixel texture, decimated LOD set, collision proxy, in-engine/device proof. Which Briarford building it becomes (cottage A?) is a look call |
| Trees A/B/C `your_files/tree-3agents` | Have: 3 candidate .blend/.glb; C measured 1,495 tris, flat colours, no alpha cards | No pixel texture, no LOD, no collision, no wind data. Pick one direction (or hybrid) = Neonyne look verdict; then variants |
| Elyra model | Have: unrigged model (per brief); identity locked C Battlefield Wanderer hood-off | Needs rig + skinning, animation set, pixel texture, shard system (below). 3D translation of approved 2D identity = Neonyne look verdict |

Everything else below is **missing as a 3D model** (exists only as a
2D asset-list entry / lore look).

## P0 — Vertical slice (prove the game in one Briarford street)

Goal: Elyra playable + shards, one remnant enemy fightable, one
Briarford street/plaza corner readable at iso on mobile.

| # | Model | Count/variants | Tri budget (proposal) | Texture / rig / collision / LOD | Status |
|---|---|---|---|---|---|
| 1 | Elyra body (C1) | 1 | 4–7k | Pixel texture atlas; full rig (idle/walk 8-dir equivalent, dash, hurt, down, attack); capsule collision; LOD1 ~50% | Have unrigged → rig/texture missing |
| 2 | Elyra shards (C2) | 1 set, countable discrete shards (12 per canon discussions; confirm count) | 50–150/shard | White crystal material + emissive; no rig — instanced, orbit + Dual Blades arrangements, never solid blade/hilt (§32); no collision; no LOD | Missing |
| 3 | Remnant soldier (E2, the 1 enemy) | 1 (+ tint/damage variant later) | 3–5k | Pixel texture, purple seams emissive; rig (idle/walk/attack/hurt/death); capsule; LOD1 | Missing |
| 4 | Cottage A (B3) | 1 hero + recolour/roof variants ×2–3 for street | 1.5–4k shell | Pixel texture (plaster/stone/tile/ivy); box+roof collision; LOD1/2. Use existing 63k house as hero reference/source, decimate | Have candidate, needs LOD/collision/texture |
| 5 | Inn (B4) plaza landmark | 1 | 2.5–5k | Pixel texture, blank hanging sign (separate mesh), lantern emissive; collision; LOD1 | Missing |
| 6 | Alba cottage B (B5, thatched) | 1 | 1.5–4k | Pixel texture (thatch/roses/firewood as geometry-light props); collision; LOD1 | Missing |
| 7 | Briarford shrine/sanctuary (B2) | 1 | 2–4k + floating crystal | Marble/gold pixel texture, white crystal emissive, one ink-black cloth w/ small red cross; step collision; LOD1 | Missing |
| 8 | Sage tree (V1) | 1 hero + 2–3 scale/rotation variants | ≤1.5k (C measured 1,495) | Pixel texture on trunk/canopy; trunk capsule; LOD1 (canopy blob) | Have A/B/C candidates → pick + texture/LOD/collision |
| 9 | Street prop kit: well (P13), market stall (P17), lamp post (P16), fence run+gate (P14/P15), banner pole (P5), route marker (P10), crates/barrels (P18), shared table (P23) | 8 models, instanced ×many | 100–900 each | Shared pixel-texture atlas; simple box/capsule collision each; LOD1 for stall/well, none for small props | Missing |
| 10 | Ground/terrain set for slice: plaza cobble (G10), grass (G6), stone path (G8), road worn (G9), sanctuary marble (G11), grass/plaza edge (G18) | 6 material sets + terrain mesh | Terrain mesh budget TBD by streaming | Seamless pixel textures + normal; terrain collision; texture streaming/mips | Missing |
| 11 | Nia (C3), Maren (C4), Alba (C5) — slice dialogue cast | 3 | 3–5k each | Pixel texture; shared humanoid rig with Elyra where proportions allow (idle/walk/talk); capsule; LOD1 | Missing |

P0 total: ~11 model groups / ~20 meshes. No boss, no battlefield set,
no Millow/Veywatch in the slice.

## P1 — Chapter 1 full (after P0 look approved)

| Group | Models (asset-list IDs) | Count | Tri budget (proposal) | Needs |
|---|---|---|---|---|
| Battlefield/route | Western shrine B1, chokepoint gate B7, broken wall B9, crater P1, columns tall/ruined/fallen P2–P4, war remains P7, spear cluster P8, broken banner P6, corruption spike P9, rock P11, rubble P12 | 13 | 200–2.5k each; gate/shrine 2–4k | Shared marble/stone atlas; corruption emissive; collision on gate/walls/columns; LOD1 on large pieces |
| Briarford rest | Workshop B6, east gate B8, terrace wall B10, stone steps B11, signpost P19, cart P20, carry pot P24, grave stone P22 | 8 | 100–3k | As P0 street kit; steps/terrace need walkable collision |
| Millow + Veywatch + Aldenmere approach | Farmhouse B12, barn B13, Veywatch post B14, sealed gate B15, repair bench P25, trader cart P26, haystack P21 | 7 | 300–5k; sealed gate 3–6k hero | Pixel texture; collision; LOD1; sealed gate corruption staining at base only |
| Vegetation | Orchard tree V2, dead tree V4, herb garden V6 (+ pine V3, bush V5, tufts V7/V8, ivy V9, reeds V10, wheat V11 as scatter cards/clumps) | 3 hero + 6 scatter | Trees ≤1.5k; scatter 20–200/instance, instanced | Alpha-card pixel textures for scatter; trunk collision only; LOD/impostor for scatter |
| Enemies | Swarm husk E1, rusher E3, shield remnant E4, caster E5 (+ floating purple shards), bruiser E6 | 5 | 2–6k; bruiser 5–8k | Rigs + animation sets each; purple emissive; capsule; LOD1 |
| Boss | Corrupted remnant E7, 66%/33% damage states | 1 + 2 state variants (texture/geo swap) | 8–12k | Rig + signature attacks; emissive core; capsule; LOD1. Design not canon-locked |
| Cast rest | Millow repairer C6, ford trader C7, ambient villagers C8–C10 (woman/man/child, recolour variants) | 5 (+variants) | 2.5–5k | Shared rig; pixel texture; capsule; LOD1 |
| Ground rest | G1–G5, G7, G12–G17, G19–G20 (battlefield, marble, dirt, ash, boss floor, corruption ×2, cliff, stream, ford) | 14 material sets | — | Seamless pixel textures; corruption/stream animated shader; terrain collision |

## Later (explicitly not Ch1)

Aldenmere vista backdrop B16 (P2, backdrop plane), Sword form (Ch2),
Scythe (Ch4), Cinder Halo/Umbral/Eclipse Requiem + later ultimates,
Aldenmere interior/city set, church cast, Tomas/Vey speaking models,
South/East/North/Center region sets, night/emissive variants,
interiors generally (no interior models in Ch1 list).

## Neonyne look-verdict items (identity/look, not QC-final)

1. Elyra 3D translation of C hood-off identity + shard count/arrangement.
2. Tree A vs B vs C direction; house candidate as Briarford style anchor
   and pixel-texture density (flat-colour geometry vs textured shell).
3. Remnant soldier + boss design (boss explicitly not canon-locked);
   corruption purple language vs white crystal separation.
4. Nia / Maren / Alba faces and outfits in 3D (same style family as Elyra).
5. Shrine/sanctuary crystal + banner heraldry (ink-black, small red cross, gold trim,
   max one banner per prop; corruption never in Briarford plaza).
6. Inn landmark silhouette + blank sign; Alba cottage warmth read.

Final/production status of any model remains independent QC, not this
report. No model above is final; house + trees + Elyra are candidates.
