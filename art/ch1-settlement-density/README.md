# Chapter 1 settlement-density design pack — Veywatch + Aldenmere

**Status: design only, candidate, NOT integrated.** No Unity project files were
touched (ground integrator active). Diagrams are top-down design schematics,
not Unity screenshots. Nothing here is canon; no new names, dialogue, flags,
POIs, gates or story beats are proposed. Strictly-final count unchanged.

Skills read first: `eclipsia_game_dev`, `level_design`,
`level_design/ground-terrain-design.md`,
`level_design/settlement-and-natural-world-design.md`.
Canon anchors used: Veywatch Post is a small church scout waystation linked
to Captain Vey's later hunt — not evil, orders and doubt (gdd-canon §7.3.1);
Aldenmere is the ruined post-exodus western capital, no king, scavengers /
church villages / relic traders in safer outer districts, remnant soldiers
and corruption inside; in Chapter 1 it is a destination and warning, not a
functioning hub. Aldenmere vista stays sealed pre-boss, checkpoint keyed to
`remnant_broken`, city gate locked (Gate-Widow is Ch.2). Both places are
optional/forward-look branches: no story flags granted, spine unchanged.

## Why these two read thin today

Veywatch already has the right skeleton (palisade, south gate, west/east
posterns, muster yard, barracks row, command house, chapel + watch graves,
tower, scout stall/wagon, well) but almost no *work* evidence between the
buildings: no drill kit, stable service, supply chain, kitchen/laundry
life, or gate furniture. Aldenmere approach has the processional avenue and
one scavenger stall/wagon/house, but the camp does not yet read as people
living off the ruin, the verges lack collapse direction, and the vista court
is empty rather than memorial-quiet. Density here means functional clusters
at edges, never filling quiet centres.

## Veywatch Post — district identity

Zone today: x34–56, y24–42; palisade roughly x35.5–52, y24–41; POI
`veywatch_post` (44,30), `marker_vey` (44.8,28.5). Landmark: watch tower
NE. Primary route: south gate → muster yard → command/chapel; secondary:
west postern → Aldenmere road, east postern (52.5,35.5) → ridge lane loop.

| District | Identity | Public-space purpose | Proposed density (38 props) |
|---|---|---|---|
| Gate (S) | controlled entry, orders, mud | arrival/check point, lane x40–44.5 kept clear | lantern pair, orders board, bench, drainage stones, mud apron outside |
| Muster yard | drill + watch change | formation/training; centre stays quiet combat/conversation ground | edge-only crates/barrel, weapon rack + 2 dummies E edge, single navy banner |
| Stable-service (SW) | horses/scouts come and go | service route stall→wagon→trough→postern | trough, hay, feed barrel |
| Supply (W-centre) | post is provisioned, not self-sufficient | storage edge behind stall | crates, sacks |
| Command (N) | Captain's working house | map work under awning, porch facing muster | map table, awning, bench, kitchen woodpile/barrel |
| Barracks (E) | lived-in soldiers | off-duty edge, service alley | laundry line, bench, wash barrel, woodpile |
| Chapel + graves (NW) | faith + cost of watching | quiet memorial garden, entry gap preserved | bench, lantern, herb beds, third grave, tended flowers |
| Tower/postern | signal + loop exit | stores at tower foot, lit exit | crates/barrel, postern lantern |
| Outside W | windbreak habitat | shelter edge, road gap kept | hedgerow + varied tree |

Environmental storytelling: drill dummies and orders board say *discipline
under orders*; laundry, herb beds and tended graves say *people live here
and bury their own* — the not-evil scout post in props, no dialogue needed.
Palette law: navy banners with muted red cross only; no purple except
corruption (none proposed inside), no white crystals as decoration.

Ground notes for integrator: packed-earth muster with worn centre and frayed
edges; mud only at gate apron/drainage line; chapel garden grass lush and
untrampled; service lanes compacted dirt; thresholds worn bare. Dominant
ground per view stays quiet; dressing sits on edges so telegraphs/NPCs read.

## Aldenmere approach + vista — district identity

Zone today: x−16–34, y38–62; avenue centre y42–46 kept quiet; vista
precinct x4–28, y48–63, marble shelf band 1, POI `aldenmere_gate_vista`
(16,53), checkpoint gate (14,48), locked city gate (12,54). Landmarks:
pylons/spires N. This is a *ruined capital reused at its edge*, never a
functioning city in Chapter 1.

| District | Identity | Public-space purpose | Proposed density (42 props) |
|---|---|---|---|
| Scavenger camp (S verge) | present-day reuse, relic trade | living/working camp off the avenue | 2 tents, cook fire, bench, laundry, sorting rack, crates/barrels/sacks, woodpile, herb bed |
| Avenue verges | processional grandeur, collapsed outward | quiet combat/travel centre; evidence at edges | fallen columns + rubble fans thrown outward, reclaiming bushes/trees, drainage stones, wildflowers, roadside grave |
| Junction/checkpoint | church cordon before sealed vista | controlled threshold, lane/axis clear | notice board, lantern pair, checkpoint stores, single navy banner, rest bench |
| Vista court (band 0) | memorial quiet before stairs | pause/look space, stair lane clear | flanking benches, stair lanterns, memorial flowers |
| Vista shelf (band 1) | abandoned capital threshold | forward look only; gate axis x14–18 clear | reclaiming growth, collapse fans at flanks, fallen column, lone tree, torn banner |

Environmental storytelling: sorted salvage, patched tents and a cook fire
against white marble say *the capital fell, life continued at its edge*;
columns thrown outward and a torn banner say *violence came from inside the
avenue's story*, without inventing what happened. No corruption props are
added inside the vista; inner-city corruption stays beyond the locked gate.

Ground notes: marble paving dominant in court/shelf with cracked/repaired
patches and drainage fall; cobble→packed-dirt→grass chain at verges; camp
ground compacted earth with ash at fire; reclaiming grass invades marble
cracks, not rectangular patches. Avenue centre remains low-contrast quiet
ground for combat readability.

## Placement lists (exact, integrator-ready)

- `veywatch-placements.csv` / `.json` — 38 props
- `aldenmere-placements.csv` / `.json` — 42 props

Columns: `id, kind, x, y, foot_w, foot_d, band, blocking, height_u,
district, purpose, asset_suggestion, status`. Coordinates are world units in
the existing West map frame, foot-centre, matching `WestMapLevel.Prop`
convention (x, y, foot w/d, band, blocking, height). Asset suggestions name
existing candidate families (city-world 141, repetition variants) — reuse
variants, varied sizes; do not stamp one crate/barrel/bench everywhere.
Repetition budget: distinctive silhouette ≤1 per camera view, major ≤2;
lanterns/benches/crates are minor repeats and must vary by state/wear.

## Navigation / collision / sorting notes

- Foot-box collision only; awning/laundry/garden/flowers/decals are
  non-blocking (`blocking=0`) and must pass occlusion check at phone size.
- Keep clear: Veywatch south-gate lane, muster centre, chapel garden entry
  gap (x39.2–41.4), both posterns; Aldenmere avenue centre y42–46,
  checkpoint lane, stair lane, vista axis x14–18, locked-gate line.
- No proposed prop sits on a POI/marker/gate anchor; integrator must still
  run lane-through-prop, BFS/soft-lock, Tiled round-trip and level-walk
  validators on the exact integrated revision (this pack proves none).
- Sorting by foot Y; tall items (banner 2.8u, lantern 2.4u, awning 2.6u)
  need walk-behind/in-front tests, especially at gates and stairs.
- Band discipline: vista-shelf props are band 1 only; nothing proposed
  creates a climb route or bypasses the checkpoint/city gate.
- Camera: one landmark per decision point already holds (tower / pylons);
  density must not hide `marker_vey`, gates, telegraphs or the next pull.

## Integration order (suggested)

1. Greybox-check footprints against lanes/anchors; drop or nudge any prop
   failing lane/BFS checks — layout wins over this list.
2. Place functional clusters district by district (gate→muster→service;
   camp→verges→checkpoint→court→shelf), ground wear with each cluster.
3. Fixed-camera captures (Veywatch gate/muster/chapel; Aldenmere camp/
   avenue/checkpoint/vista) at phone size, colour + grayscale + 50%.
4. Independent review: believable place? streets connected? buildings
   related? open space justified? terrain shaping layout? hierarchy clear?
   lore in ground? navigation intuitive? handcrafted, not grid-generated?

## Files

- `veywatch-layout.png`, `aldenmere-layout.png` — top-down design diagrams
- `veywatch-placements.csv/.json`, `aldenmere-placements.csv/.json`
- This README

Deletions: none. Publish/APK/GitHub push: none.
