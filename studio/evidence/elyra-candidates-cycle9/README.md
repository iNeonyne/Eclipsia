# Elyra sprite candidates — cycle 9 (2026-12-28)

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Status: **candidates only, awaiting user look verdict. Not approved, not integrated
into game assets, not committed.** The previous candidate rejected by the user
("No not this", 2026-12-28) was not reused.

> **D22 NON-CONFORMING (Neonyne, 2026-12-28, cycle 13):** these
> candidates show ear units and purple scarf+lining, with no short
> blue spine core. D22: spine core upper back/3 segments, no chest
> core, NO ear units, purple inside lining only (purple scarf out,
> ⚠ scarf ambiguity flagged), dress gold minimal, no centre panel.
> Historical candidates only — rebuild owed, not final/integrated.

## Files
- `candidate1.png` — 1087×1650, transparent PNG
- `candidate2.png` — 1101×1668, transparent PNG
- `candidate3.png` — 1093×1904, transparent PNG
- `contact-sheet.png` — all three on a dark background, labelled

## Method
Generated with media.image_gen (3 distinct poses/compositions) on a flat pure-magenta
chroma background, then processed with PIL: magenta keyed to alpha (border flood +
strong-magenta removal for enclosed pockets inside halo/cloak folds), 1px alpha
erosion to strip magenta fringe, trimmed to content + 24px padding.
Pixel Snapper was NOT used. Unfaker `detect` was run on candidate3 only (reported 34);
no snap/downscale was applied, to preserve detail for the look verdict. These are
high-resolution candidates, not yet reduced to the 256×384 cast size.

## Shard counts (visual count, cross-checked by white-component analysis)
- Candidate 1: generated with 9 shards → 3 shards cloned from its own shards
  (flipped/scaled) into empty space → **12 final** (6 left / 6 right).
  The lowest right shard overlaps the cloak edge slightly.
- Candidate 2: generated with 11 shards → 1 shard cloned from its own shards
  (top-left) → **12 final** (6 left / 6 right).
- Candidate 3: generated with **12 shards** (6 left / 6 right columns), unmodified.

## Background / transparency check
- Opaque magenta pixels remaining: 0 in all three.
- Corner alpha: 0 in all three.
- Transparent share: candidate1 56.8%, candidate2 53.3%, candidate3 50.5%.
- Caveat: 1px erosion may have thinned the finest gold filigree/hair strands slightly;
  a faint fringe may still show on light backgrounds.

## Honest spec deviations / notes for verdict
- Ear units: candidate3 shows gold mechanical units on both ears (far one small);
  candidates 1 and 2 clearly show only the near ear unit (far ear occluded by
  hair/three-quarter angle).
- Purple is confined to inner cloak lining + scarf in all three, but the lining is
  very prominent in candidates 1 and 3.
- No navy/blue garments; hair and shard shading has pale blue-grey tones.
- Human skin/bare hands in all three; no mechanical gloves.
- Boots are heeled black/gold armoured boots in all three.
- Candidate1 has a lower dress neckline than 2 and 3.
- Candidate2 has one hand raised; candidates 1 and 3 are relaxed idle poses.
