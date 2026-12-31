# Icons pipeline — stage inside UI/UX (owner, 2026-12-31)

Not a 9th pipeline: icons are a stage of **UI/UX** (8 active, no
redundant). Owner: "Make sure the icons stay consistent" + "Include a
pipeline and skill". Skill: `eclipsia-icons` (studio/skills + custom).
Spec: `studio/tools/icons/icon-spec.json`. Validator:
`studio/tools/icons/icon_consistency.py`.

## Route (owner pick: 3, AI → simplify pixel; still needs working)
1. **Brief from verbs, not decoration.** One icon per game verb/noun
   (ATK DODGE USE GUARD DASH HEAL POTION MAP QUEST SAVE BAG KEY SHARD
   HALO COIN SET). Silhouette must read at 48px with no label; colour
   never alone (icon + label + shape in HUD).
2. **One AI sheet per batch** (optimised, not a billion images): same
   prompt family, navy plate bg, chunky silhouette, no text/person/
   bottle/boot clichés, dark outline, upper-left light. Fix only the
   muddy icons in the next sheet (DODGE/HALO/HEAL precedent).
3. **Simplify script, identical params every icon:** bg removal → fit
   56px logical glyph → quantize → binary alpha → nearest upscale to
   ≤112px glyph in 128 cell, ≥8px padding, centred ≤2px.
4. **Shared master palette (consistency lock).** Per-icon quantize
   palettes drift — measured 2026-12-31: current set 14–18 colours/icon,
   0/16 on one palette, GUARD/MAP/POTION over 16. Remap/quantize every
   icon to the spec's shared 16-colour master palette
   (`icon_consistency.py --remap OUT`). Purple = corruption/Elyra
   lining/shard only, never generic trim.
5. **Consistency validator before QC:** cell 128, binary alpha,
   ≤16 colours, master-palette membership, padding/centre, no
   duplicates, 48px coverage. Validator PASS ≠ look PASS.
6. **Independent QC ≥85 visual + ≥85 style** (anchor floor 80:
   48px read, silhouette, palette, outline/light consistency), maker
   never self-QC, blind 48px sheet + in-HUD iso proof, owner verdict.
   Below bar: text defects only unless owner asks to see.
7. **Wire + prove:** Blazium Theme/touch glyphs, drawn size < hit area
   (≥48dp), contextual USE, POCO touch/readability when owner tests
   (NOT RUN, not blocking). Provenance in manifest: source sheet,
   prompt, simplify params, palette version, QC scores, base SHA.

## Consistency contract (every icon, no exceptions)
128 cell · glyph ≤112, padding ≥8, centre ≤2px · binary alpha ·
≤16 colours from shared master palette · dark outline ~2 logical px ·
upper-left light / lower-right shade · same visual weight (no icon
twice as dense as its neighbour) · reads at 48/64/128 · variant =
re-run script params, never hand-drawn one-off.

## State (2026-12-31)
AI set v2 candidate **FAIL 85/82** (DODGE 88/84, HALO 83/86,
HEAL 91/81). Palette-remapped set passes consistency validator 16/16
structural; look QC + owner verdict + in-engine/POCO **NOT RUN**.
Next fix (no regen first): shading/bevel, unify outline, shrink HEAL,
thicken HALO, DODGE afterimage, HALO shard, HEAL teal leaf, simplify
USE, re-QC at 48px. Chapter 1 NOT READY, Slice NOT PASSED, final 0.
