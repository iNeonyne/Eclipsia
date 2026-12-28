# Eclipsia Chapter 1 — Missing-Art Audit + Candidate Batch

**Status: CANDIDATE only.** Maker does not self-promote to final. Independent
QC (consistency side-by-side, measured rubric, in-engine sorting/collision/
readability playtest) is owed. **Gate 1A is NOT passed.** Nothing was integrated
into Unity, published, or sent. 256 PPU pure 2D for all new world art; no legacy
48/128 asset was upscaled. Variants/states are labelled as variants/states of
one asset, not new assets (e.g. stove lit/unlit, banner day/night, register open).

Audit sources: `~/workspace/ruinlight-design/chapter1-assets/SPEC.md` (E-01…E-14,
V/F/L rows), `~/workspace/Eclipsia/Docs/asset-registry.json` (141 city-world
entries), Unity `Assets/Presentation` inventory (778 PNGs incl. Production256 /
CityWorld256 / Ch1Next256), and candidate folders `ch1-art-sweep`,
`ch1-environment-production`, `city-world-assets`. Cast/VFX/UI/audio/level
placement were out of scope (other teams) and were not touched.

## Ranked missing list (before this batch)

### Blockers for Chapter 1 playable / polish (Must rows with zero coverage)
1. **First-meal set incomplete (E-11):** soup pot, bowls, bread = 0 files;
   stove = 0; register existed only closed/desk, no open state. The
   `ch1_briarford` meal + register beat cannot be staged at production quality.
2. **Ford / clean-water edges (E-02):** clean-water tile and ford stones exist,
   but no water↔grass or water↔dirt ford-edge transition at 256 PPU — the ford
   crossing reads as a hard seam and walkable-vs-blocking water is ambiguous.
3. **Banner cross wrong at 256 (E-09):** `Production256/ENV_NavyBanner_256.png`
   carries a **gold** cross; canon is navy + **red** cross (church/route).
   Verified visually against the HD banner (red, correct). Route guidance
   signal was wrong on the current-tier asset.
4. **Ground transitions at 256 (E-01/E-03):** only grass↔cobble existed at
   256; grass↔dirt, marble↔grass missing (legacy HD transitions are 128-tier).
5. **Corruption front edge + cleansed scar (E-05):** spikes/pools exist, but no
   front-edge wall segment (diegetic boundary, never invisible wall) and no
   cleansed/scarred post-boss variant.
6. **War remains depth (E-07):** only hero helmet + shield/sword existed;
   helmet variants, broken shield/weapons, armour remains cluster missing —
   battlefield density/storytelling thin.
7. **Route guidance depth (E-09):** one signpost only (SPEC wants ×2), no ford
   marker; night state for route banner missing (L-04 close scene).

### Should / polish (complete the authored West loop)
8. **Graves variants (E-12):** only variant A + `grave_hd`; SPEC wants ×4,
   broken marker, grave flowers.
9. **Millow (E-13):** tally board = 0, hay cart missing (mill/silo exist).
10. **Veywatch (E-14):** register/notice post = 0, palisade gate/corner missing
    (straight + tower exist).
11. **Briarford fences (E-10):** gate exists; straight/corner segments missing
    at 256.

### Not missing (audit-confirmed present — not remade)
Clean-water tile, stream segment, footbridges, houses (3× 256 + HD variants),
Alba interior furniture + night variants, shrine (HD final + states), marble
column/gate/wall, terrace kit, village shrine/well/stalls/crates, orchard tree,
herb bundle, mile shrine, torn/hung banners, mill/silo, palisade straight,
tower, corruption spikes/pool/crystal, ash/marble/grass/dirt tiles, milestones,
shrubs/boulders/vine walls. Night variants for Alba house/interior already exist.

### Still missing after this batch (not made — next tickets)
- E-01 crater rim/centre variants at 256, dead-grass overlays, scatter decals.
- E-03 retaining-wall straight/end + terrace edge lip at 256 (corner/stairs/
  balustrade exist as HD).
- E-06 fallen column segments, arch, sealed-gate door close-up variant at 256.
- E-08 living/dead tree variants at 256 (ancient/orchard exist), moss overlays.
- E-10 third house variant + dirt-yard tile at 256; E-12 fourth grave variant.
- E-13 crop-row tiles at 256 (city-world versions exist, unintegrated);
  E-14 palisade corner.
- All character/cast/enemy/boss, VFX, UI, audio gaps — other teams' tickets.

## Made in this batch — 27 candidate files (5 tiles + 22 props)
Tiles (512×256, 2×1 u diamond, pivot centre): `TIL_WaterGrassEdge_256`,
`TIL_WaterDirtFordEdge_256`, `TIL_GrassDirtTransition_256`,
`TIL_MarbleGrassTransition_256`, `TIL_CleansedScar_256` (state: cleansed/scarred).

Props (varied sizes 256×320 … 768×640, foot pivot ≈0.5/0.03–0.08):
`ENV_NavyBannerRedCross_256` (red-cross fix, intact) +
`ENV_NavyBannerRedCrossNight_256` (state: night/lantern),
`ENV_SignpostRouteB_256` (variant B, carved marks, no text),
`ENV_FordMarker_256`, `ENV_AlbaStoveLit_256` + `ENV_AlbaStoveUnlit_256`
(states of one stove), `ENV_SoupPot_256`, `ENV_SoupBowlsBread_256`,
`ENV_RegisterOpen_256` (state: open), `ENV_WarHelmetCluster_256`,
`ENV_BrokenShieldWeapons_256`, `ENV_RemainsArmourCluster_256` (non-graphic),
`ENV_GraveVariantB_256`, `ENV_GraveVariantC_Broken_256`, `ENV_GraveFlowers_256`,
`ENV_TallyBoard_256`, `ENV_NoticePost_256`, `ENV_PalisadeGate_256`,
`ENV_FenceStraight_256`, `ENV_FenceCorner_256`, `ENV_HayBaleCart_256`,
`ENV_CorruptionFrontEdge_256`.

Palette semantics: white crystals — none used (no crystal props in batch);
purple only on corruption front edge + cleansed scar crack; red only on
church/route crosses, faded shield cross, notice pins; navy only on
banner/signpost plaque/ford pennant/notice header/palisade banner/register band.

## Measured QC (in `manifest.json`, per file)
- Semi-transparent pixels: **0 on all 27** (hard alpha).
- Magenta/fringe pixels: **0 on all 27**.
- Palette ratios recorded per file. Note: the `vivid_purple_ratio` metric also
  counts navy (blue-dominant), so banner/notice/shield navy reads there; true
  purple is confined to `ENV_CorruptionFrontEdge_256` (0.356) and the scar
  crack in `TIL_CleansedScar_256` (0.019). Bright-red ratio ≤0.107 (banner
  cross, intended) and 0 on all tiles/graves/fences.
- Dimensions, declared world height/width @256 PPU, pivot, variant/state label
  per file in `manifest.json`. Generator: `make_assets.py` (seeded, rerunnable).
- Contact sheet: `contact-sheet.png` (alternating light-marble / dark cells).

## Honest limits
Procedurally authored 2D candidates (PIL), not hand-painted to match the HD
painterly props pixel-for-pixel; style match vs Production256/CityWorld256,
sorting/collision/readability in-engine, and phone-size readability are
**unverified** — independent QC + playtest owed before any integration or
final promotion. Tile transitions are single-orientation (rotate/flip policy
to be decided at integration; autotile corner set not authored).
