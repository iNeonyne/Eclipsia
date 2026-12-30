# Independent re-QC — Lane 7 (UI/DayNight) + Lane 8 (Layout/Ledger) after fix — 2026-12-30

**Candidate only. Strictly-final 0. Gate 0/18. Chapter 1 NOT READY.**
Independent re-QC vs `qc/QC-lane7-8.md` (lane7 75/style74 FAIL, lane8 74/68 FAIL).
Maker did not self-QC. User look verdict final and still owed.
Device/FPS/touch, listening, Blazium integration, fresh-player playtest: NOT RUN.
No commit/push/spend. Pass bar: score ≥75/100 **and** style-fit ≥75/100, per role/layout.

Inspected visually at 1280×720: lane7 `proof_day`, `proof_night`, `proof_menus`,
`proof_ui_sheet`, `proof_grades_shadow`; lane8 `proof_layout_day`,
`proof_layout_night`. Ran lane8 `bfs.py` (present) and verified ledger/stats by script.

## Verdicts

| Lane | Score /100 | Style-fit /100 | Verdict | Was |
|---|---:|---:|---|---|
| 7 UI/DayNight (mean of 11 roles) | 77 | 76 | **PASS-candidate** (1 role style-fail, below) | 75/74 FAIL |
| 8 Layout/Ledger | 74 | 75 | **FAIL** (layout overall <75; ledger/BFS pass, layout legibility does not) | 74/68 FAIL |

## Lane 7 — per-role (11)

| # | Role | Score | Style | Verdict | Evidence / remaining defect |
|---|---|---:|---:|---|---|
| 1 | Icons | 78 | 76 | PASS | Unchanged from prior QC (Cainos 107 manifest + custom); Elyra/stun at 32 still weak. New UI sheet no longer shows icons — regression in proof coverage only. |
| 2 | HUD | 77 | 75 | PASS (narrow) | HP/stamina/minimap read ungraded day+night. Font/safe-area/live values still engine-owed. |
| 3 | Menus/dialogue | 75 | 76 | PASS (narrow) | **Fixed:** real 640×480 inventory/settings/updater/pause panels, warm wood/brass Cainos family, grid/sliders/buttons read at proof size; `panels.json` 9-slice + `FONT-SPEC.md`. Still: font is spec-only (placeholder DejaVu text overlaps corner ornaments), settings sliders/pause rows are baked into panel art so 9-slice stretch will distort controls — separate control sprites + font pick/license owed. |
| 4 | Touch | 77 | 76 | PASS (narrow) | **Fixed:** knob re-paletted brass, smaller base/knob in proof, ATK/dash states readable. Knob centre still mottled purple-brown on UI sheet, not clean brass. Device touch NOT RUN. |
| 5 | Portraits | 77 | 75 | PASS (narrow) | **Fixed:** chunky-pixel set ×6, Elyra white bob/crimson eyes/broken segmented gold halo/purple scarf, **blue chest gem gone** (independently measured 0 saturated-blue px in chest band). Faces still anime-soft vs Cainos world sprites; smith's hammer floats behind shoulder. User verdict owed. |
| 6 | 4 grades + LUT/shader | 80 | 78 | PASS | Dawn/day/dusk/night distinct, RED + Elyra icon ungraded/readable in all 4. Note: rebuilt `proof_stats.json` now reports night `min_px: 0` (0 pure-black px) — earlier "min 25" lift claim no longer holds as stated; scene still reads, not pure black. LUT/shader untested in Blazium; grades-proof caption still clips at right edge. |
| 7 | Lit-window variants | 77 | 76 | PASS | **Fixed:** no pasted rectangles — night proof uses whole lane2 `*_night` houses, lit windows registered to walls/plots, `registered_windows.json` UV registry present. Several windows stay dark and night house wash is strongly blue; per-plot swap in engine still owed. |
| 8 | Lantern on/off + pools | 76 | 75 | PASS (narrow) | On/off + emissive + soft warm pools read in night proof. ≤8 real lights + Laigter normals engine-owed. |
| 9 | Forge/hearth glow | 76 | 75 | PASS (narrow) | **Fixed (style):** muted variants sit in Cainos family on UI sheet. Hearth interior integration still owed; forge glow not clearly readable in night scene (SE structure dark). |
| 10 | Crystal glow | 75 | 74 | **FAIL (style, narrow)** | Muted variant measurably darker/desaturated and grounded small in night proof, but still the brightest near-white object in scene and cleaner/paler than muted world on UI sheet. One more mute/grade-match pass + shrine-context proof. |
| 11 | Night shadow fade | 79 | 77 | PASS | Unchanged sane fade table; proof row still abstract bars, caption clips. In-situ engine proof owed. |

Lane 7 cross-proof: **pool-under-RED fixed** — night RED centre RGB (186,59,46)
vs day (183,53,44) in `proof_stats.json`, and visually saturated, not washed pale.
RED diamond still oversized/solid and hides ground beneath. In-scene Elyra small
at night but findable; HUD Elyra reads in every grade.

## Lane 8 — BFS + ledger (exact, reproduced)

- Ran `bfs.py` against delivered `grid.json`: **reproduced exactly** —
  24×18, entry (0,8), reachable **332**, all **7/7 doors reachable**
  (smithy_a, cottage_a, two_storey_b, inn_a, cottage_b, two_storey_a,
  banner_shrine), Green/Alba/east/bridge/ford reachable,
  `cliff_leaks_blocked 9`, `river_cells 32`, `water_on_terrace 0`.
  Prior caveat (BFS not reproducible) is **closed**. BFS proves grid
  reachability only — not engine collision/touch/FPS/look.
- `ledger82.csv`: **82 rows + header, ids 01–82 unique**; groups
  Tiles 21 · Houses 8 · Props 10 · People 17 · Mobs 3 · VFX 6 · Interiors 6 ·
  UI 5 · DayNight 6 = 82 ✔; original status counts unchanged ✔;
  post-fix CANDIDATE-postfix 26, PARTIAL-postfix 31, unchanged 25 ✔; no PASS claimed ✔.
- Ledger accuracy sub-score: **84/100** (down from 92): post-fix evidence is
  blanket per-group text that upgrades rows not individually shown — e.g.
  #07 corruption tile MISSING→CANDIDATE-postfix, #15 ramp, #38 graves,
  #43–47 missing cast, #56 routine frames all credited from group presence in
  the layout proof. Honest "re-QC owed/no PASS" framing keeps it usable, but
  per-row evidence must be individual before this ledger drives production.

## Lane 8 — layout proof

| Aspect | Score | Style | Finding |
|---|---:|---:|---|
| Layout overall | 74 | 75 | **FAIL** (overall) |

Fixed vs prior QC: image-gen lane2 houses (procedural-house rule risk removed
for proof), denser centre (stalls/cart/props/townsfolk cluster at Market Green),
soft 2:1 iso-ellipse night pools with smooth falloff (hard discs gone),
registered lit windows at night, BFS grid+script delivered and reproduced.
Style-fit reaches 75 on asset family/pools/houses.

Still failing at proof scale:
- **Height still claimed more than shown:** Alba's inn (NE) reads on the same
  plane as every other house; the only legible cliff/retaining face is the SE
  slab under the shrine/banner structure, and the stairs are a small grey
  sprite east of centre. A player cannot read "raised terrace z1" or the
  stair route from the image.
- **Bridge/ford illegible:** west crossing reads as a wooden deck in a grey
  stone trough; no arch/rails legible on axis, river reads grey, stepping-stone
  ford not identifiable. Canon west entry does not read as bridge+ford.
- **Density uneven:** crowded north/centre, large bare grass SW and SE,
  diamond slab floating in void; Market Green reads as a crowded lane, not an
  open green; bent-lane structure is hard to trace. Elyra visible centre-south
  day+night but tiny among the cluster.
- Night grade is strongly blue on houses; pools good, windows small.

## Required fixes before next re-QC
1. Lane7: crystal one more mute/grade-match in situ; separate menu control
   sprites from baked panels + real font (license/user pick); clean brass knob
   centre; restore icon row to UI sheet; fix grades caption clip + restate
   night-lift stat honestly; Blazium grades/LUT/9-slice/≤8 lights; POCO touch/FPS.
2. Lane8: make Alba terrace/stairs/retaining read at game size (raise inn plot
   visibly, wider stair, retaining on approach side); legible bridge arch/rails
   + ford stones on west axis; south density pass + edge treatment so slab
   doesn't float; per-row ledger evidence (no blanket group upgrades);
   Tiled/LDtk redraw with autotile + collision/Y-sort/occlusion in engine.
3. Both: independent re-QC after fixes + user look verdict. Lane7 PASS is
   candidate-only; nothing here is final; Gate stays 0/18.
