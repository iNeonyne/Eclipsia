# ISO remake inventory — all Chapter 1 art roles (2026-12-30)

ISO LOCK: remake all world art iso 2:1 in Cainos style
(`ISO-CAINOS-STYLE-BIBLE.md`). Base = 54-role audit
(`studio/evidence/asset-role-fit-2026-12-30/`) re-judged under iso:
perspective change is NOT a small edit, so every top-down USE/EDIT-USE
world role flips to **REMAKE-CUSTOM** unless listed KEEP/EDIT below.
Old art kept as variant/history, not deleted, not mixed in-scene.
Candidate only, final 0, Gate 1A 0/18, verdict/device NOT RUN.

## Verdict summary

| Group | Roles | KEEP | EDIT-USE | REMAKE-CUSTOM |
|---|---:|---:|---:|---:|
| Tiles/terrain/height | 21 | 0 | 2* | 19 |
| Houses/landmarks | 8 | 0 | 0 | 8 |
| Props/vegetation | 10 | 0 | 1* | 9 |
| Elyra/cast/townsfolk | 17 | 0 | 0 | 17 |
| Mobs | 3 | 0 | 0 | 3 |
| VFX/telegraphs | 6 | 0 | 3 | 3 |
| Interiors | 6 | 0 | 0 | 6 |
| UI/icons/portraits/HUD | 5 | 4 | 1 | 0 |
| Day/night + static lights | 6 | 0 | 0 | 6 (new) |
| **Total** | **82** | **4** | **7** | **71** |

\* EDIT-USE only if free-iso terrain/props pass palette-lock +
in-situ proof (`ROLE-CHECK-FREE-ISO.md`); else custom. Plan custom.

Reconciliation: 54 audit roles +6 day/night new +5 terrain-family
split +5 interior split +4 props (lantern/signpost/clutter/well)
+3 people (Elyra combat set, routine/work frames, keyframe split)
+5 UI/HUD/touch/icons/portraits = **82**. People 17 = Elyra
keyframe+walk set+combat set (3) + cast 5 + townsfolk 8 + routine/
work frames 1. Props 10 incl. market clutter set. UI EDIT 1 =
portraits refresh (main+side one role). Light pools counted once,
in day/night group (VFX mention = same asset).

## Priority order

**P0 — playable iso slice proof (Briarford corner + combat pocket):**
1. Core tiles: grass, dirt/path, cobble, water/ford edge, cliff face
   SE+SW+lip/corners, retaining wall, stairs both axes, bridge.
2. Elyra keyframe (S/SE) → verdict → walk 8-dir + dash + blade VFX.
3. Cottage, Alba's Hearth inn, smithy — all both orientations.
4. Trees/bushes, fence, stall, well, barrels/crates, graves.
5. Lantern post + light pool + lit-window variants; day/night grades.
6. RED telegraphs iso ellipse/wedge; husk (first mob).
Gate: in-situ 1280×720 day+night + device touch/occlusion/FPS proof
before P1 mass production.

**P1 — Chapter 1 spine + cast:**
7. Cast keyframes→sets: Nia, Maren, Alba, Millow Repairer, Ford
   Trader; townsfolk ×8 (smith/stall/farmer/elder/child/keeper/
   fisher/baker) 48px custom.
8. Landmarks: sanctuary, resonance gate (open/closed+crank), banner
   shrine (raised/fallen), ford gate, crater set (rim/scorch).
9. Remnant (+brute only if confirmed), Dawnbrand VFX, smoke/forge.
10. Remaining tiles: sand, corruption family, waterfall, ramp,
    plinth/steps, palisade (Veywatch), Millow mill/Veywatch post
    height parts, two-storey house.

**P2 — interiors + variants:**
11. Iso cutaway interiors: hearth room, cottage, smithy, sanctuary
    interior if any; furniture/props iso set.
12. House/prop variants by place, seasonal/corruption variants,
    portraits refresh to locked sprites, extra VFX.

## Role list (source audit role → iso verdict)

Tiles/height: terrain_props→custom families (grass/path/cobble/
water/corruption autotile), crater_set, retaining wall, plinth,
terrace fence, palisade, bridge, ramp, stairs E–W, stairs S, shrine
steps, cliff face, waterfall, drop ledge, gate threshold, crater
rim/sanctuary platform, Millow/Veywatch height — all REMAKE-CUSTOM
(stairs now both iso axes; bridge deck on axis).
Houses: cottage, two-storey, inn_hearth, smithy, sanctuary,
resonance_gate, banner_shrine, ford_gate — REMAKE-CUSTOM ×2
orientations each (Cozy AI rejected already; Andbri top-down unusable
iso, credit rule moot unless used elsewhere).
Props: stall, graves, trees, bushes, fences, barrels/crates, well,
signposts, lantern posts (new) — REMAKE-CUSTOM.
People: elyra_keyframe/set, nia, maren, alba, millow_repairer,
ford_trader, town_smith/stall/farmer/elder/child/keeper/fisher/
baker — REMAKE-CUSTOM 48px, author S/SE/E/NE/N mirror.
Mobs: remnant, husk, brute(if confirmed) — REMAKE-CUSTOM.
VFX: dawnbrand_vfx, blade_vfx REMAKE; dash_afterimage EDIT (derived
from new Elyra), telegraphs EDIT (redraw shape 2:1, keep RED rule),
smoke_forge EDIT (recolour/anchor), light pools/flicker NEW custom.
Interiors: hearth_interior + cottage/smithy rooms, floor/wall set,
furniture set, hearth/fireplace, counter/shelves — REMAKE-CUSTOM
cutaway P2.
UI: icons_ch1 KEEP (Cainos icons, bowl/banner tiny draws still owed),
HUD/menus KEEP, portraits_main/side EDIT (refresh after sprite lock),
touch controls KEEP.
Day/night: 4 grades, lit windows, lantern on/off, forge/hearth glow,
crystal glow, night shadow fade — NEW, grade+pool system, no redraw
per asset beyond lit variants.

## Cost honesty

Iso ≈2–3× art vs top-down (two walls/roofs, two orientations,
occlusion layers, diagonal movement/collision/Y-sort code rework).
Gate 1A resets to iso proof. Mitigation: P0 slice first, keyframe
verdicts, variants by small edits within iso set, free-iso terrain/
VFX edit-use only if proof passes. Nothing here is done/final.

## Video-lessons order tweak (2026-12-30)
P0 slice must prove in order: grid/footprint greybox -> layering/
walk-behind/fade -> verticality vignette -> day/night pools, before
batch remake. Objects built footprint-first (Golembert method).
