# Elyra model-sheet checklist (cycle 10, D22 sync cycle 13)

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Master ref: `4c091db7` (pre-D22 ref: ear disc+fin + purple scarf
non-conforming, no spine core — rebuild owed). Check every frame/pose/dir.
Maker conformance only — final call is Neonyne look verdict.
Palette: **PENDING user (warm/contrast/muted)** — check ramp
structure, not final hues, until picked.
Blue allowed (LEDGER D21): no-blue rule removed, navy no longer
a violation, no navy purge; D14 heraldry stands, not reverted.
**D22: short BLUE spine core upper back, 3 segments, no chest
core; NO ear units; purple inside lining only (purple scarf out,
⚠ scarf clarification owed); dress gold minimal; no centre panel.**

## Identity locks
- [ ] Fighting gown, high-slit layered skirt, contained silhouette
- [ ] **Short BLUE spine core, upper back, 3 segments (D22)** in
      back/three-quarter-back dirs; **no chest core** front-on;
      bodice otherwise clean, no centre panel between legs
- [ ] Armoured legs / thigh boots; **dress gold minimal** (D22),
      gold trim sparse lines only
- [ ] Black gloves with gold trim (no skin hands)
- [ ] **NO ear units (D22, resolved none)** — no disc/fin/hardware
- [ ] Clean joint seams (shoulder/elbow/wrist) — **no cracks**
- [ ] White hair, crimson eyes (eyes only), pale skin
- [ ] Black hems — no white/grey lining anywhere

## Halo + humanity arc
- [ ] H0 FULL halo (start) / H1 hairline / H2 cracked /
      H3 fractured / H4 absent — separate layer each
- [ ] Crack pattern consistent within stage across poses/dirs
- [ ] Idle weighting shifts A regal → C gentle as halo breaks

## Crystals + purple budget
- [ ] **0 floating crystals in idle (D24)** — crystal companion ditched/paused; 6 faceted white variant-B ditched/paused; weapon-form assembly OPEN
- [ ] **Purple inside lining only (D22), <15% opaque** (validator);
      purple scarf = FAIL (literal reading, ⚠ clarification owed)
- [ ] **Blue/navy allowed (D21)** — blue spine core short/upper-back/
      3 segments; true-black dominant; dress gold minimal/sparse.
      Validator reports navy/blue counts as metrics only,
      never FAIL/WARN (cycle-11 update, independent QC owed)

## Poses (all approved)
- [ ] A regal still — exploration
- [ ] B ready stance — combat (author first, master pose family)
- [ ] C gentle human — dialogue

## Technical / cell
- [ ] 256×384 cell, feet baseline y=368, binary alpha, no AA fringe
- [ ] ≤80 opaque colours/composite; ramp-indexed (≤4 steps/ramp)
- [ ] Layers: body / scarf_skirt / halo_h0–h4 (no idle crystal layer, D24)
- [ ] 8-dir set (16-dir stretch), same baseline all dirs
- [ ] `sprite_validator.py --tier elyra` PASS; purple + crystal
      count via `validate_elyra_refs.py` on separated layers
- [ ] Readable at 1x on dark bg + checkerboard transparency proof

## Gates
- [ ] Neonyne look verdict on authored pixel (owed)
- [ ] Palette picked by user before ramp lock (owed)
- [ ] No integration / asset push without explicit approval
