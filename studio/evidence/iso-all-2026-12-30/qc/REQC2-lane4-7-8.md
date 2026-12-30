# Independent final re-QC2 — Lanes 4, 7, 8 iso-all (2026-12-30)

**Candidate only. Strictly-final art 0. Gate 1A 0/18. Chapter 1 NOT READY.
User look verdict NOT RUN/owed and final over QC. Elyra keyframe NOT locked.
Device/FPS/touch, listening, Blazium integration, fresh-player playtest: NOT RUN.
No commit/push/spend by this re-QC. This file is the only file written.**

Pass bar (per brief): overall ≥75/100 **and** style-fit ≥75/100, per lane and
per role/layout. A design-lock failure blocks regardless of average.
Maker did not self-QC; prior scores were not inherited — convergence below is
explained by the FIX2 finding, not by copying.

## ⚠ FIX2 NOT LANDED — scored bits are identical to prior re-QC

Checked at 05:45 UTC (08:45 Asia/Damascus): the newest file in
`lane4-people/`, `lane7-ui-daynight/`, `lane8-layout-ledger/` is
`lane8-layout-ledger/bfs_result.json` at **05:39:31 UTC**, i.e. *before* the
prior re-QC files (`qc/REQC-lane3-4.md` 05:40:16, `qc/REQC-lane7-8.md`
05:40:00 UTC). No file in any of the three lanes is newer than that re-QC,
and no README mentions a FIX2 pass. **There is no FIX2 delta to score.**
This report is therefore a fresh visual inspection of the same candidate
bits the prior re-QC scored; scores cannot legitimately move, and any
"FIX2 PASS" claim for these lanes would be false. If FIX2 lands later,
this verdict is superseded and lanes 4/8 (and lane7 role 10) need re-QC
on the new bits.

Method: visual inspection at 1280×720 of lane4 `proof_insitu_day/night`,
`proof_numbered`, `proof_occlusion`, `sheet_elyra/cast/townsfolk`; lane7
`proof_day/night/menus/ui_sheet/grades_shadow`; lane8
`proof_layout_day/night`. BFS rerun in-memory with `bfs.py`'s exact rules
(script itself writes `bfs_result.json`, so it was not executed, to honour
"write ONLY this file"). Ledger/manifest/stats verified by script.

## Verdicts

| Lane | Overall | Style-fit | Verdict | Prior re-QC |
|---|---:|---:|---|---|
| 4 People (17 roles) | **73/100** | **76/100** | **FAIL** (overall + Elyra locks) | 73/76 FAIL |
| 7 UI/DayNight (11 roles) | **77/100** | **76/100** | **PASS-candidate, not clean** (role 10 style-fail) | 77/76 PASS-candidate |
| 8 Layout/Ledger | **74/100** | **75/100** | **FAIL** (layout overall; BFS/ledger pass) | 74/75 FAIL |

---

## Lane 4 — People: 73/100 FAIL (style-fit 76 PASS)

Unweighted per-role mean is ~76, but the lane is weighted toward Elyra
(hero, on screen constantly) plus the occlusion proof; that is what fails.
Cast/townsfolk are at/above bar and should be kept as the style reference —
do not redo them.

Visual evidence (this inspection): in-situ day, Elyra beside Alba at the
door is tall but very slim/slight vs Alba/Maren/smith, dress reads
charcoal-plum overall with **no readable purple scarf**; `sheet_elyra`
idle 8-dir shows a small thin segmented arc sitting on the head like a
tiara, not a detailed broken segmented gold halo; black gloves read, gold
trim does not; no readable robo cues front/SE/E; N view shows blue spine
segments (count clearest at 2x, stripe-like at 1x); petal skirt reads
ragged/tattered, legs visible; walk SE/E rows show real opposite stride
and arm swing, E is a true profile, no f6 back-view/cape pop; combat row
drifts (bigger head, ring-like halo with top cross, shorter dress) though
A-114 holds (one crystal blade, shards only in `slash_strike`, no idle
crystals, no centre panel). `proof_occlusion`: right panel Elyra is a
faint ghost *inside* the house wall, barely readable — the fade reads as
applied to Elyra, not the occluder; "never disappears" is not demonstrated.
Night in-situ: blue-grey grade, never black, faces readable, warm pool at
door — good. Manifest verified: 200 entries, 196 usable, 4 REJECTED
flagged, max 19 colours among usable.

### Per-role (17)

| # | Role | Overall | Style | Verdict | Notes |
|---|---|---:|---:|---|---|
| 1 | Elyra keyframe + idle 8-dir | 70 | 74 | FAIL | No scarf, tiara-halo, slim, glove trim/robo unreadable. Do not lock. |
| 2 | Elyra walk 8-dir | 77 | 76 | PASS | Opposite stride/arm swing real, E profile true; SE profile-leaning, f5 face hair-covered. |
| 3 | Elyra combat | 71 | 72 | FAIL | A-114 honoured; head/halo/dress drift from idle/walk identity. Regen from locked keyframe. |
| 4 | Nia | 74 | 76 | FAIL (overall) | Braid/rust dress/basket consistent; elf ear remains; small vs family. |
| 5 | Maren | 81 | 80 | PASS | Staff/scarf/coat hold all dirs; work A present. |
| 6 | Alba | 81 | 80 | PASS | Bun/cream dress/basket hold; work A present. |
| 7 | MillowRepairer | 78 | 77 | PASS | N filled, 8-dir complete, work A present; slimmer than cast peers. |
| 8 | FordTrader | 79 | 78 | PASS | Hood/pack/scales hold incl. back. |
| 9 | smith | 78 | 78 | PASS | Beard/apron/bulk good; work B bakes anvil, inset scale pop. |
| 10 | stall | 79 | 78 | PASS | Headscarf held all dirs incl. back. |
| 11 | farmer | 79 | 77 | PASS | Straw hat/braid/pitchfork held; work A apron gain remains. |
| 12 | elder | 80 | 79 | PASS | Hunched, beard/robe/cane consistent. |
| 13 | child | 74 | 75 | FAIL (overall) | Scale right; toy sword still reads real metal. |
| 14 | keeper | 76 | 76 | PASS | Cloak/lantern pole good; N loses lantern; baked glow. |
| 15 | fisher | 76 | 76 | PASS | Hat/rod/fish string hold; work B smaller. |
| 16 | baker | 75 | 76 | PASS (narrow) | Cap/apron/peel hold; work B floating dough, inset scale pop. |
| 17 | routine/work frames | 72 | 74 | FAIL | Cast A+B complete; work-B inset shrink pop + baked scene props remain. |

Fix order (unchanged, still owed): (a) Elyra keyframe pass — distinct
purple scarf/lining, halo at detailed broken-segmented scale, readable
glove gold trim + robo cues, slight width — then user look verdict before
any set expansion; (b) regen combat from locked keyframe; (c) occlusion
proof with the *occluder* faded and Elyra fully readable behind it;
(d) work-B inset scale pop. No townsfolk/cast walk cycles yet (owed,
non-blocking). No beside-Cainos proof, no Laigter normals.

---

## Lane 7 — UI/DayNight: 77/100 PASS-candidate (style-fit 76), not clean

Mean of 11 roles passes both bars, but role 10 fails style-fit, so this
is not an all-role pass. Visual evidence: day/night proofs share the iso
scene, HUD/touch ungraded and readable, RED telegraph saturated in both
(`proof_stats.json`: day centre RGB 183,53,44; night 186,59,46 — pool no
longer washes it pale; RED diamond still oversized/solid and hides ground);
night houses use whole `*_night` sprites with registered lit windows (no
pasted rectangles), soft warm pools read, several windows stay dark and
the house wash is strongly blue; crystal at SE is still the brightest
near-white object in the night scene. Menus proof: real wood/brass
inventory/settings/updater/pause panels, but placeholder text overlaps
corner ornaments and sliders/pause rows are baked into panel art (9-slice
stretch will distort controls; font is spec-only). UI sheet: chunky-pixel
portraits ×6, Elyra white bob/crimson eyes/broken segmented halo/purple
scarf with **no blue chest gem** (verified 0 saturated-blue px in chest
band), faces still anime-soft vs world sprites, smith's hammer floats
behind shoulder; forge/hearth muted variants sit in family; crystal_muted
still cleaner/paler than the muted world; knob centre still mottled
purple-brown, not clean brass; icon row absent from UI sheet (proof
coverage regression; manifest itself verified 107 + header). Grades
proof: dawn/day/dusk/night distinct, RED + Elyra icon ungraded/readable
in all 4; caption still clips at right edge; `proof_stats.json` night
`min_px: 0` with 0 pure-black px — scene reads, but the earlier
"min 25 lift" claim does not hold as stated. LUT/shader/9-slice/≤8 real
lights untested in Blazium; device touch NOT RUN.

### Per-role (11)

| # | Role | Overall | Style | Verdict | Notes |
|---|---|---:|---:|---|---|
| 1 | Icons | 78 | 76 | PASS | Cainos 107 manifest + custom; Elyra/stun at 32 weak; not shown on UI sheet. |
| 2 | HUD | 77 | 75 | PASS (narrow) | HP/stamina/minimap read day+night; font/safe-area/live values engine-owed. |
| 3 | Menus/dialogue | 75 | 76 | PASS (narrow) | Real panels + 9-slice/font spec; baked controls + placeholder font owed. |
| 4 | Touch | 77 | 76 | PASS (narrow) | Brass knob, ATK/dash states read; knob centre mottled; device NOT RUN. |
| 5 | Portraits | 77 | 75 | PASS (narrow) | Chunky-pixel ×6, blue gem gone; anime-soft faces, floating hammer. |
| 6 | 4 grades + LUT/shader | 80 | 78 | PASS | Distinct grades, RED/Elyra readable; night-lift stat misstated; engine untested. |
| 7 | Lit-window variants | 77 | 76 | PASS | Registered whole-house night sprites; some windows dark, blue wash. |
| 8 | Lantern on/off + pools | 76 | 75 | PASS (narrow) | On/off/emissive/pools read at night; ≤8 lights + normals engine-owed. |
| 9 | Forge/hearth glow | 76 | 75 | PASS (narrow) | Muted variants in family; forge not clearly readable in night scene. |
| 10 | Crystal glow | 75 | 74 | **FAIL (style)** | Brightest near-white object at night; one more mute/grade-match + shrine-context proof. |
| 11 | Night shadow fade | 79 | 77 | PASS | Sane fade table; proof row abstract, caption clips; in-situ engine proof owed. |

---

## Lane 8 — Layout/Ledger: 74/100 FAIL (style-fit 75 PASS)

### BFS rerun (exact, reproduced in-memory)

24×18 grid, entry (0,8), reachable **332**, all **7/7 doors reachable**
(smithy_a, cottage_a, two_storey_b, inn_a, cottage_b, two_storey_a,
banner_shrine), Market Green / Alba door / east / bridge / ford all
reachable, `cliff_leaks_blocked 9`, `river_cells 32`,
`water_on_terrace 0`, stairs [[15,6],[16,6]], elevation cells z0=376,
z1=56. Matches stored `bfs_result.json` exactly. BFS proves grid
reachability only — not engine collision/touch/FPS/look.

### Ledger (verified by script)

`ledger82.csv`: **82 rows + header, ids 01–82 unique**; groups Tiles 21 ·
Houses 8 · Props 10 · People 17 · Mobs 3 · VFX 6 · Interiors 6 · UI 5 ·
DayNight 6 = 82 ✔; original status counts unchanged (FAIL-candidate 20,
PARTIAL 28, MISSING 12, PASS-candidate 9, CANDIDATE 9, KEEP-candidate 3,
KEEP/PARTIAL 1) ✔; post-fix CANDIDATE-postfix 26, PARTIAL-postfix 31,
unchanged 25 ✔; no PASS claimed ✔. **Ledger accuracy 82/100:** only 17
distinct `evidence_post_fix` strings cover 82 rows — blanket per-group
text upgrades rows not individually shown (e.g. #07 corruption tile
MISSING→CANDIDATE-postfix, #15 ramp, #38 graves, #43–47 cast, #56 routine
frames all credited from group presence in the layout proof). Honest
"re-QC owed/no PASS" framing keeps it usable; per-row evidence must be
individual before this ledger drives production.

### Layout proof (visual)

| Aspect | Overall | Style | Finding |
|---|---:|---:|---|
| Watabou bent lanes / Market Green | 74 | 76 | Bent lanes present but hard to trace; Green reads as crowded lane, not open green. |
| Height: Alba terrace z1 / stairs / retaining | 68 | 72 | **FAIL** — inn (NE) reads on same plane as all houses; only legible cliff face is SE slab under shrine; stairs a small grey sprite east of centre. Player cannot read raised terrace or stair route. |
| Bridge/ford west entry (canon) | 68 | 71 | **FAIL** — wooden deck in grey stone trough; no arch/rails legible on axis, river grey, ford stones not identifiable. |
| Density / no-empty-streets | 73 | 76 | Crowded north/centre, large bare grass SW/SE, diamond slab floats in void. |
| Houses/props/people integration | 79 | 78 | Image-gen lane2 houses, stall/cart/props/townsfolk cluster; Elyra visible centre-south day+night but tiny. |
| Day look | 76 | 77 | Muted Cainos family holds at proof scale. |
| Night pools/windows | 76 | 75 | Soft 2:1 iso-ellipse pools, registered lit windows; house wash strongly blue, windows small. |
| **Layout overall** | **74** | **75** | **FAIL (overall)** — canon anchors (terrace, bridge/ford) illegible at game size. |

Required fixes (unchanged, still owed): make Alba terrace/stairs/retaining
read at game size (raise inn plot visibly, wider stair, retaining on
approach side); legible bridge arch/rails + ford stones on west axis;
south density pass + edge treatment so slab doesn't float; per-row ledger
evidence; Tiled/LDtk redraw with autotile + collision/Y-sort/occlusion in
engine.

---

## Summary

- **FIX2 has not landed** in lanes 4/7/8 (newest lane file 05:39:31 UTC,
  before prior re-QC 05:40 UTC). This is a final re-QC of the same bits;
  no score movement is legitimate until new bits exist.
- Lane 4 people: **73/100 FAIL, style 76 PASS** — cast/townsfolk keep;
  Elyra scarf/halo/glove-trim/robo locks, combat drift, ghost occlusion
  proof block. Do not lock keyframe, do not expand Elyra sets.
- Lane 7 UI/daynight: **77/100 PASS-candidate, style 76 PASS**, not
  clean — crystal role style 74 FAIL; menus font/baked controls, knob
  centre, grades caption/stat, engine/device proof owed.
- Lane 8 layout/ledger: **74/100 FAIL, style 75 PASS** — BFS reproduced
  exactly (332 reachable, 7/7 doors), ledger counts exact but evidence
  blanket; terrace/stairs and bridge/ford illegible at proof scale.
- Candidate only, strictly-final art **0**, Gate 1A **0/18**, Chapter 1
  NOT READY. User look verdict, device/FPS/touch, listening, engine
  integration, fresh-player playtest all NOT RUN/owed.
