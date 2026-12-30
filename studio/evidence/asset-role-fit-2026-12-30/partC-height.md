# Asset role-fit audit PART C — HEIGHT roles (2026-12-30)

Candidate audit only. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.
Device/FPS/touch/playtest/user look verdict NOT RUN. No commit/push/delete/spend/download.
Rule (user 2026-12-30): check existing/downloaded assets first; small edits =
recolour/palette-lock, outline `#4F2913`, integer scale, crop, combine parts,
shadow/AO (`#39160A` 30%), alignment. NOT small = redraw silhouette/perspective.
Fit after ≥70 and no blocker = EDIT-USE/USE. Style: Cainos Basic muted, 32px
tiles, 48px human, high top-down, south-facing cliff faces, autotile terrain
(Tiled/LDtk — transitions derived from elevation/neighbour mask, never hand-placed).

**Layout update (user 2026-12-30 02:46):** Briarford layout redo, natural like
Watabou; the Tiled grid skeleton (identical houses, garden strips) is superseded,
not the town layout to keep. Height slots below are therefore *role* slots:
terraces follow bent lanes/irregular plots, square/well on its own level,
orchard/woodland edges on slopes, bridge/stairs where lanes cross levels —
not grid strips or identical rows. Tile coordinates cited from the height-lane
candidate (`~/workspace/your_files/briarford-height/`, 40×23, E0 low river/ford
west → E1 town ground → E2 raised terrace north/east) are example measurements
of span/rise only; exact plots must be re-measured on the natural layout
(greybox slot first) before fitting. Verdicts are per role, so they survive the
relayout; autotile-derived faces (not hand strips) are what make irregular
terrace edges feasible at all.

## Headline correction to the height lane
The height lane reported "no Cainos cliff/rock/stair/bridge/waterfall pieces by
filename". By *sheet inspection* that is half wrong: **Cainos `TX Struct.png`
contains stone wall blocks (6 variants incl. moss/cracked, grass lip), four
diagonal stone stair flights, and stone arches.** Those cover retaining wall,
plinth, drop-ledge lip, gate threshold, and (with a height caveat) E–W
switchback stairs, plus a combine-parts stone bridge. Still absent everywhere
(library + M2 trans*/houses* + repo art): bridge as such, waterfall, natural
cliff autotile family, south-facing ΔE=1 stairs, ramp as such, processional steps.

## Per-role verdicts (detail in partC.csv)
| Role | Best existing asset | Fit before→after | Verdict |
|---|---|---|---|
| Retaining wall | Cainos TX Struct wall course crop + lip | 78→88 | **EDIT-USE** |
| House foundation/plinth + door step | TX Struct bottom course + Stone Ground slab + Props pedestal | 75→85 | **EDIT-USE** |
| Terrace fence/edge guard | Village-Lite fence_h/v/post recoloured | 62→78 | **EDIT-USE** |
| Perimeter palisade (Veywatch/gate) | Andbri palisade Wang autotile + gate (credit required) | 58→74 | **EDIT-USE** secondary |
| Bridge (128px span, 3-tile river, deck E1/river E0) | Combine: 2× TX Struct arch + Stone Ground deck + fence rails | 45→72 | **EDIT-USE** stone; timber = custom |
| Ramp (cart/ford/gate/Millow/shrine side) | Dirt path autotile (Cozy/M2 trans) + AO gradient + Cainos rocks | 50→72 | **EDIT-USE** |
| Drop ledge / cracked lip | TX Struct cracked wall crop + rubble | 60→74 | **EDIT-USE** |
| Gate threshold/arch | TX Struct arch + retaining crop | 65→76 | **EDIT-USE** threshold only |
| Millow/Veywatch height parts | Plinth+ramp+bridge edits; M2 watchtower candidate separate verdict | 60→70 | **EDIT-USE** height parts |
| E–W switchback stairs | TX Struct diagonal flights (~4 run × ~3 rise) | 55→68 | **CUSTOM for ΔE=1** (96px rise vs 32px level; EDIT-USE only if level height redefined / multi-level flight) |
| South stairs ΔE=1 (lane-crossing, 2-wide) | Dungeon-LITE/Jstn dungeon steps nearest | 40→58 | **CUSTOM** |
| Shrine/processional steps | Altar+steps combine, wrong axis/width | 42→60 | **CUSTOM** |
| Natural cliff face autotile | Andbri wall_cliff-rock single snowy tile | 38→55 | **CUSTOM** (lip/corners/side/variants absent = blocker) |
| Waterfall (32×96, E2 stream→E0 river) | Flat water tiles only | 25→40 | **CUSTOM** (+ animation) |
| Crater rim/sanctuary platform | Built parts EDIT-USE, natural rim custom | 55→62 | **CUSTOM** cliff part |

Counts: 15 role rows — **9 EDIT-USE, 6 CUSTOM** (switchback stairs counted custom
under the current 1 level = 32px face spec). No role is plain USE unedited;
every win needs at least crop/recolour/AO/alignment, which is expected —
Cainos is the style anchor, so its own pieces need least work.

## Why the customs are genuinely custom (not laziness)
- **Natural cliff:** a 33-tile irregular terrace edge (natural layout = more
  corners, not fewer) needs lip/inner/outer/side/variant autotile family.
  One recoloured snowy tile repeats visibly and has no corners — blocker.
- **South ΔE=1 stairs + shrine steps:** no south-facing flight exists; dungeon
  steps recoloured still read dungeon, wrong tread/cheeks/width for the exact
  lane-crossing slot. Context-first: stair mouth must align to bent lane,
  door path, and face row on the new layout.
- **Waterfall:** falling water + plunge foam + animation is the silhouette;
  flat water tiles give only palette.
- Height-lane procedural tiles already fill cliff/stairs/waterfall slots as
  *candidates* — custom budget there is refinement/QC/user verdict, not
  starting from zero. Do not redraw what that lane made until QC says so.

## Secondary slots
Crater rim E3→floor E0 (switchback + drop ledge + return ramp), sanctuary E2
platform (retaining EDIT-USE, south stairs custom, parapet = fence EDIT-USE),
gate E2 threshold (arch EDIT-USE, pillars landmark custom), west switchbacks
E2→E0 (stairs caveat above, gully bridge = bridge EDIT-USE), Millow E1 mill
knoll (plinth/ramp/leat bridge EDIT-USE, wheel drop custom), Veywatch E3 post
(palisade + plinth EDIT-USE, tower = M2 candidate verdict), Banner Shrine E2
(processional steps custom, side ramp EDIT-USE).

## Sources searched
All 10 `~/workspace/assets-library/` packs (sheets inspected with PIL + viewed:
Cainos Wall/Struct/Props/Grass/StoneGround, Village-Lite atlas+fences,
Dungeon-LITE, Modular fence/wall/water, Cozy fence/terrain, Andbri
cliff/rough-stone/fence/palisade, Jstn dungeon_kit/terrain); M2
trans1–4/houses1–5 zip listings (terrain transitions + houses/watchtower/
shrine pavilion, no height pieces); repo `art/stairs-assets` +
`art/ground-fix2-slopes` (old 256PPU isometric HD candidates — wrong
perspective/scale for Cainos 32px, not small-editable, excluded);
`briarford-tiled-ldtk/` (superseded grid skeleton, metrics only);
`briarford-height/` (spec, README slot briefs, metrics, height_tiles).
Licences: see licences.md. Raw store PNGs stay out of the public repo in all cases.
