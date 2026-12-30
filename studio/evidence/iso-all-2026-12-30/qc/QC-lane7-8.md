# Independent QC — Lane 7 (UI/DayNight) + Lane 8 (Layout/Ledger) — 2026-12-30

**Candidate only. Strictly-final 0. Gate 0/18. Chapter 1 NOT READY.**
Independent QC (maker did not self-QC). User look verdict final and still owed.
Device/FPS/touch, listening, Blazium integration, fresh-player playtest: NOT RUN.
No commit/push/spend. Pass bar: score ≥75/100 **and** style-fit ≥75/100.

Inspected visually at 1280×720: lane7 `proof_day`, `proof_night`,
`proof_grades_shadow`, `proof_ui_sheet`; lane8 `proof_layout_day`,
`proof_layout_night`. Read both READMEs; verified `ledger82.csv`,
`cainos_107_manifest.csv`, `proof_stats.json`, `grades.json`,
`shadow_fade.json` by script.

## Verdicts

| Lane | Score /100 | Style-fit /100 | Verdict |
|---|---:|---:|---|
| 7 UI/DayNight (mean of 11 roles) | 75 | 74 | **FAIL** (style <75) |
| 8 Layout/Ledger | 74 | 68 | **FAIL** (layout visual; ledger itself accurate) |

## Lane 7 — per-role (11)

| # | Role | Score | Style | Verdict | Evidence / defect |
|---|---|---:|---:|---|---|
| 1 | Icons (Cainos 107 + custom) | 78 | 76 | PASS | Manifest verified exactly 107 rows; new bowl/banner/blade/status read at 96 and mostly at 32 on UI sheet. Elyra 32 is mush (halo/face lost); stun 32 weak. Raw Cainos correctly manifest-only, not copied. |
| 2 | HUD | 77 | 75 | PASS (narrow) | HP/stamina/minimap frame read day+night, ungraded. HP fill covers frame ornament (maker-admitted); no font, safe-area/notch, or live values — engine proof owed. DO-NOT-COMMIT Cainos mock correctly labelled local-only. |
| 3 | Menus/dialogue | 68 | 72 | FAIL | Only dialogue box + panels *proof*; no inventory/settings/updater panel asset set, no font. Not a deliverable menu set yet. |
| 4 | Touch | 76 | 75 | PASS (narrow) | ATK/dash + pressed/cooldown + joystick present and readable in proofs; joystick knob purple reads off-palette and base is oversized vs scene. Device touch on POCO NOT RUN — pass is asset-only. |
| 5 | Portraits | 74 | 70 | FAIL | Coherent, appealing set; Elyra white bob/crimson eyes/broken gold halo/purple scarf present, no floating crystals. But painterly vs Cainos pixel family, and blue chest gem visible on Elyra (maker-admitted, prior QC removed one). Needs edit + user verdict. |
| 6 | 4 grades + LUT/shader | 80 | 78 | PASS | Dawn/day/dusk/night clearly distinct in grades proof; RED telegraph + Elyra icon ungraded and readable in all 4; night lift verified (`proof_stats.json`: night min 25, 0 pure-black px). Dawn↔day difference subtle. LUT/shader untested in Blazium. |
| 7 | Lit-window variants | 72 | 73 | FAIL | Isolated dark/lit pair + arched lit look good on UI sheet, but night proof pastes them as floating glowing rectangles over house walls/roof, unregistered to any plot (maker-admitted placeholder). In-situ per-house swap owed — that is the role. |
| 8 | Lantern on/off + pools | 76 | 75 | PASS (narrow) | On/off pair + emissive + `#C6A740` 2:1 pool correct as assets; pools read warm in night proof. Proof lanterns oversized/pasted; ≤8 real lights + Laigter normals still engine-owed. |
| 9 | Forge/hearth glow | 75 | 73 | FAIL (style) | Glow/emissive/pool present and readable isolated, but grey-stone detail/scale sits above Cainos muted family and night proof floats forge+hearth on open grass at house scale. Interior integration owed. |
| 10 | Crystal glow | 76 | 74 | FAIL (style) | Cluster/emissive clean, ground pool correctly `#C6A740`, no idle crystals on Elyra. Pale-blue cluster is brighter/cleaner than muted Cainos world; proof placement pasted. |
| 11 | Night shadow fade | 79 | 77 | PASS | `shadow_fade.json` sane: cast 0.32 day → 0.24 dawn (0.55×H) → 0.27 dusk (0.50×H) → 0.13 night + lamp wedge, contact ~0.25→0.22, rain/snow values set; KEEP masks carried from QC81 system. Proof row is abstract bars, not in-situ, and caption text clips at right edge. |

Lane 7 cross-proof notes:
- RED readability: excellent in grades proof and day proof; in night proof the
  upper RED diamond is washed pale by the warm pool drawn over it — pool must
  render under RED, never over. RED diamonds are also oversized/solid and hide
  ground/NPCs beneath; readability pass, telegraph-shape polish owed.
- Elyra readability: HUD/icon Elyra reads in every grade; in-scene Elyra is
  small and pale at night (centre, near well) — findable, not prominent.
- Night proof is a grade+overlay simulation, not integration: floating
  windows/lanterns/forge/hearth/crystal prove assets, not placement.

## Lane 8 — ledger verification (exact)

- `ledger82.csv`: **82 data rows + header, ids 01–82, all unique.** ✔
- Group counts verified: Tiles 21 · Houses 8 · Props 10 · People 17 · Mobs 3 ·
  VFX 6 · Interiors 6 · UI 5 · DayNight 6 = **82**. ✔ matches README.
- Status counts verified: PARTIAL 28, FAIL-candidate 20, MISSING 12,
  PASS-candidate 9, CANDIDATE 9, KEEP-candidate 3, KEEP/PARTIAL 1 = 82. ✔
  matches README. PASS-candidate correctly never claimed as final.
- Ledger accuracy sub-score: **92/100** (honest FAIL/MISSING/NOT RUN states,
  before-this-run paths/QC; no final/Gate overclaim).

## Lane 8 — layout proof

| Aspect | Score | Style | Finding |
|---|---:|---:|---|
| Layout overall | 71 | 68 | **FAIL** |

Passing elements:
- **Watabou-first shape:** bent stone lanes (not grid/arena), Market Green with
  well + 2 stalls centre, irregular house plots, orchard/fields south, west
  river entry. Canon anchors present in plan.
- **No floating water:** river is one grounded west-edge band at z0, shore
  transition, plank bridge crossing NW, stepping-stone ford stones sitting in
  the water plane SW. `water_on_terrace=0` claim consistent with image. This
  fixes the M2 layout6 floating-water failure visually.
- **BFS/doors (as reported):** 24×18 grid, 349 reachable, all 6 doors
  reachable from west bridge entry, Green/Alba/east/bridge reachable, 19
  cliff leaks blocked. **Caveat:** no grid/script/data file is delivered in
  lane8, so BFS is README-reported only and not independently reproducible
  from this folder — deliver the grid + script with the Tiled/LDtk redraw.
- **Elyra** visible on open lane south of Market Green day and night, not
  occluded; contact shadow present.

Failing elements:
- **Height barely reads:** terrace is a grey slab edge at SE; stairs tiny;
  Alba's Hearth elevation/retaining faces do not read as a raised terrace at
  proof scale. Height is claimed (z1, 32px) more than shown.
- **Empty/flat:** large bare green expanses, sparse props, no townsfolk
  (honestly admitted, QC55), diamond slab floating in void. Below "no empty
  streets" density; inherits tiles v2 style73 FAIL and procedural-house rule
  risk (ledger #22–25) — houses read flat-grey-roofed vs lane7 slice houses.
- **Night pools** are flat pale-yellow discs with hard circular edges, not
  soft 2:1 iso ellipses; lit windows are small yellow marks. Night reads as
  grade+discs, not static-light pools.
- Bridge is planks over water, not bridge_arch/rails on axis; decal brown
  patches read pasted in places.

## Required fixes before re-QC
1. Lane7: register lit windows per house in situ; draw pools under RED;
   remove/replace Elyra portrait blue gem; build real menu panel assets + font;
   shrink/re-palette joystick knob; prove grades/LUT/shader + ≤8 lights in
   Blazium; device touch/FPS on POCO.
2. Lane8: deliver BFS grid+script; make terrace/stairs/retaining read at game
   size; density pass (props/decals/townsfolk after regen); image-gen house
   decision (procedural rule risk); soft iso-ellipse pools; Tiled/LDtk redraw
   with autotile + collision/Y-sort/occlusion in engine.
3. Both: independent re-QC after fixes + user look verdict. Nothing here is
   final; Gate stays 0/18.
