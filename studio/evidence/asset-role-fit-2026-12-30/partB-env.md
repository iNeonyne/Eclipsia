# Part B — houses/props/environment/interior role-fit audit (2026-12-30)

Rules: context-first; existing/downloaded first; small edits only (recolour/palette-lock, outline #4F2913, integer scale, crop, combine, signage/damage/accessories, shadow #39160A 30%, door tweak); fit-after >=70 + no perspective/scale/licence/identity blocker = EDIT-USE/USE, no super-custom. Style: Cainos Basic muted + Village geometry (roof 55-65%, door 1x1.5-2t, stone+timber), 48px human/32px tiles. Layout: natural Watabou grain (bent lanes, irregular plots, square/well, orchard/woodland edges, terraces E0-E3; river/ford edge generic — Ch1 west ford canon, Watabou seed7 river-east reference only), NOT grid rows/garden strips.

Inspected (PIL + viewed): assets-library all 10 packs/NOTES licences; Cainos Basic 11 PNGs (no houses/roofs confirmed), Modular 9 sheets (flat roof-plan/wall tiles, saturated — assembly = redraw, fence only), Andbri house 160x224 + farm_gate 192x160 + room 256, Cozy cottage/shop 176 (AI PixelLab disclosed), Village LITE cottage 160x160 (bright red roof, side-heavy — rejected vs Cozy), Jstn stall 96x64/cottage_kit 192x64 (flat kit — rejected), Epic interiors 869 PNGs, M2 houses1/2/5 zips (candidate only; iso 3/4 side walls = perspective blocker vs Cainos south-face), generated house-cainos-fit 192 (182x169, QC51 pillow roof — rejected), repo art (no Cainos-fit houses). Raw store art stays out of repo; proofs private. No commit/push/delete/spend/download.

**Counts: 13 roles — USE 2, EDIT-USE 7, CUSTOM 4.** Top wins: terrain_props/graves USE (Cainos native), stall 82, cottage 78, hearth_interior 78. Custom only: inn_hearth, sanctuary, resonance_gate, banner_shrine.

## house_cottage — EDIT-USE (62->78)
- Slot: Briarford irregular plot on bent lane off Market Green, door S/SE to lane, orchard/woodland edge behind, lower/mid terrace (E1), neighbours varied houses not identical row; footprint ~4x3 tiles, Y-sort feet/base, path to door
- Best existing: Cozy Village cottage_a_day.png 176x176 content 114x145 (roof ~60%, stone base+timber gable, door ~1x1.6t) + Cainos props dressing
- Licence: Cozy: free/commercial, edit ok, no redistribute raw, credit appreciated; AI-generated (PixelLab) disclosed - provenance flag; raw out of repo
- Small edits: Recolour red roof->Cainos warm-grey slate ramp, cream->#AAA79D muted, outline #4F2913, crop pad to 160x192 bottom-centre, shadow #39160A 30%, planter/barrel accessories, flip variant
- Why: No custom: geometry/perspective/scale already bible; only palette wrong. M2/generated houses rejected: iso side walls / pillow roof QC51. Modular = flat roof-plan tiles, assembly=redraw.

## house_two_storey — EDIT-USE (58->72)
- Slot: Briarford mid-terrace (E1/E2) irregular plot facing bent lane near square, taller neighbour to cottages, door to lane, footprint 5x3t
- Best existing: Andbri house_timbered.png 160x224 content 159x215 (south gable, stone base, timber upper, door ~1x1.7t)
- Licence: Andbri: free personal/commercial WITH credit 'Art by andbri' required, no redistribute raw
- Small edits: Recolour red roof->slate ramp, cream plaster down to L<=146, outline #4F2913, shadow 30%, sign/planter variants, crop to 192x256 canvas pad
- Why: No custom despite roof ~33% vs Village 55-65% (scored, not blocker): south-face perspective, scale, bands correct. Accept as facade-dominant variant; do not clone for inn/smithy.

## inn_hearth — CUSTOM (48->58)
- Slot: Alba's Hearth ON Market Green/square (well neighbour), landmark high terrace edge E2 overlooking square, wide door+tables outside to square, kitchen chimney smoke, footprint 7x5t canvas 256x288, meal payoff
- Best existing: Best existing: Cozy shop_a 176 content 135x146 (awning/sign/crates) / M2 houses2 06_inn_tavern_balcony 288x320 / Andbri house
- Licence: Cozy/Andbri as above; M2 candidate only, no licence issue, user verdict owed
- Small edits: Recolour/sign/tables possible but cannot fix: shop 1-storey 4.2t wide vs 7t landmark (integer scale only, 2x breaks 48px human), M2 iso side-wall+beer-sign identity blocker, Andbri clone of two_storey
- Why: Super-custom justified: named landmark identity (Hearth sign, hearth chimney, square-facing tables/awning, widest plot) + size. Brief to square/well/terrace slot, proof in situ.

## smithy — EDIT-USE (55->71)
- Slot: Lane bend plot (Watabou grain), forge yard to lane, chimney, anvil/quench outside, wide door, neighbours cottages, E1, footprint ~6x4t
- Best existing: Cozy shop_a_day 176 content 135x146 + Cainos barrels/crates + Epic stove/fireplace crop as forge accessory
- Licence: Cozy + Cainos (free/commercial, modify, no raw redistribute) + Epic RafaelMatos (free/commercial, modify, no repackage)
- Small edits: Recolour roof slate, awning stripes->muted canvas/olive, sign->hammer signage, add anvil/forge-glow accessory (separate VFX), barrels, outline/shadow, pad 256x288
- Why: Borderline pass, P2: generic trade building + accessories define smithy (allowed small edits). Condition: in-situ proof at lane bend; if forge accessory reads interior/stove, drops <70 -> custom. Not inn clone (different base/sign/yard).

## stall — EDIT-USE (66->82)
- Slot: Market Green/square edge, facing square/well, keeper behind counter, awning shade, footprint 3x2t canvas 96x96
- Best existing: Jstn market_stall_red.png 96x64 content 94x57 (counter+striped awning+goods)
- Licence: Jstn-1g: free/commercial, edit/combine ok, credit welcome, raw NOT in public repo (explicit)
- Small edits: Recolour red/white awning->muted cream/olive, outline #4F2913, pad to 96x96, goods swap (Cainos icons/props crops), shadow 30%
- Why: Exact role/scale/perspective. No custom. Variants by awning colour/goods only.

## sanctuary — CUSTOM (40->52)
- Slot: Spine: crater->sanctuary E2 platform, Dawnbrand place, approach stair/ramp, Maren note, footprint ~5x4t canvas 192x192, player interact centre
- Best existing: Best: M2 houses2 08_shrine_pavilion 224x256 / Cainos Struct arch 80x64+statue/sarcophagus props
- Licence: M2 candidate only; Cainos as above
- Small edits: Recolour cannot fix M2 east-Asian curved roof/red pillars identity + iso side walls; Cainos arch+statue assembly lacks sanctuary/Dawnbrand identity/structure
- Why: Super-custom: story identity + E2 platform fit + interact centre. Reuse Cainos stone palette/props dressing only.

## resonance_gate — CUSTOM (38->50)
- Slot: Spine gate E2 between sanctuary and Remnant/west road, crank mechanism, open/closed states, path through centre, footprint 4x2t canvas 128x160
- Best existing: Best: Cainos Struct arch gates 80x64/64x64 + Andbri farm_gate 192x160
- Licence: Cainos; Andbri credit required
- Small edits: Combine arch+posts possible but resonance/crank identity, state change, and gate scale vs 48px human all missing = new silhouette/mechanism
- Why: Super-custom P0: gameplay identity/states. Stone arch is dressing/reference only.

## banner_shrine — CUSTOM (45->58)
- Slot: Banner Shrine hill (E2/E3) off west road, raised+fallen states, Maren banner beat, stone base, wind exposure, canvas 96x128
- Best existing: Best component: Epic banner_0/2/4/6 32x64 wall banners + Cainos stone props
- Licence: Epic RafaelMatos free/commercial modify, no repackage
- Small edits: Recolour banner cloth/symbol = small, but posts/base/raised-fallen structure at 96x128 must be newly built (banner alone 32x64 interior wall piece)
- Why: Super-custom (small): identity symbol + two states + hill slot. Reuse recoloured Epic banner cloth as component to save work.

## graves — USE (80->90)
- Slot: Tended+leaning markers: sanctuary/shrine edge + Briarford woodland-edge plot, 24x32 each, flowers, Y-sort base
- Best existing: Cainos TX Props tombstones/cross/sarcophagus/statue crops (512x512 sheet, viewed)
- Licence: Cainos Basic free/commercial, modify, no raw redistribute, credit appreciated
- Small edits: Crop 24x32, leaning variant rotate/damage, flower accessory, shadow 30%
- Why: Exact style/scale already. No custom.

## ford_gate — EDIT-USE (52->72)
- Slot: River/ford edge entry (Ch1 west ford; Watabou seed7 river-east is reference only), keeper post, path through, fence lines to banks, E0/E1, canvas 128x128
- Best existing: Andbri farm_gate.png 192x160 (twin towers+palisade+open doors) centre crop + Modular fence tiles 128x128
- Licence: Andbri credit required; Modular Schwarnhild commercial/non-commercial edit ok, no redistribute even modified, credit appreciated
- Small edits: Crop towers down/out (keep gate doors+posts+palisade), recolour to Cainos wood ramp, outline, shadow, sign/lantern accessory, pad 128x128
- Why: Timber gate identity/perspective/scale fit after crop; full fortress towers would be identity blocker - crop is mandatory. No custom if cropped proof passes.

## crater_set — EDIT-USE (64->74)
- Slot: Crater wake start: rim E2->floor E0, scorch centre, broken stone, exit toward sanctuary, canvas/set 512x512, player wake centre
- Best existing: Cainos Basic stone ground 256 + Struct cliffs/stairs/arch 512 + Props rocks/rubble + Plant sparse
- Licence: Cainos as above
- Small edits: Combine cliff/stair/rock crops, recolour centre tiles darker warm scorch within ramp, damage cracks signage-level, shadow; elevation geometry is map/autotile work not sprite redraw
- Why: No custom sprite set; crater read comes from elevation layout + dressing. Proof in situ required - flat scatter alone would fail.

## terrain_props — USE (92->92)
- Slot: All Ch1: grass/stone/path/water edges, trees 79-113x120-139, bushes, fences, orchard/woodland edges, terraces
- Best existing: Cainos Basic 11 PNGs (grass/stone 256, wall/struct/props/plant 512) - NO houses/roofs in Basic
- Licence: Cainos as above
- Small edits: None except shadow variants already in pack; fence supplement Modular/Andbri recoloured if needed
- Why: Style anchor itself. No custom. Cliff/terrace transition tiles are autotile setup, not new art role.

## hearth_interior — EDIT-USE (58->78)
- Slot: Alba's Hearth interior: meal table centre, fireplace/hearth north wall, counter/shelves, Alba serve/stir paths, door S, canvas 512x384
- Best existing: Epic Interiors: fireplace_1 128x128, big_rect_table 128x64, benches, drinks_shelf, countertops, banners; mockups 736x384 viewed
- Licence: Epic RafaelMatos free/commercial, modify, no repackage/redistribute, credit appreciated; clash palette recolour only
- Small edits: Recolour red-brown floor->props-wood ramp, near-black->#311512/#4F2913, desaturate accents, combine furniture to meal layout, shadow
- Why: Grid/perspective/furniture exact; palette clash is recolour-only per bible s7. No custom. Andbri room 256x256 too small/single-room, backup dressing.

## Notes / blockers honoured
- Andbri credit 'Art by andbri' REQUIRED if used. Jstn/Modular/Epic/Cainos/Cozy: no raw redistribution, keep out of public repo.
- Cozy AI provenance flag: licence allows use; user may still reject on provenance — then cottage/smithy fall back to CUSTOM (Andbri variants), counts change.
- Every EDIT-USE still owes in-situ proof at game size in its named slot (neighbours/terrace/door-path/Y-sort) + user verdict; candidate != done.
- Smithy 71 and ford_gate 72 are conditional borderline passes (forge accessory read / tower crop); proof failure reclassifies to CUSTOM without new audit.