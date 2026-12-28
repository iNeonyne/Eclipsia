# Elyra portrait expressions — android → human (cycle 16 candidate)

**Status: CANDIDATE only. User (Neonyne) look verdict NOT RUN. Nothing integrated/final.**
No git/commit/push/workflows/integration done by this lane.

## Basis
- Locked design **D25**: `~/workspace/elyra-res/front-fixed-512x768-128c.png`
  (white jaw bob, full gold halo, NO ear units, purple scarf kept + purple inside
  lining <15%, black variant-C gown, dress gold minimal, no chest core,
  crystals 0 in idle per D24).
- Halo arc **D17**: full halo → more damaged/cracked as she becomes more human →
  breaks completely at the end. Halo damage = humanity progress, story-permanent/
  monotonic, distinct from HP battle-damage chassis reveal. H0 full → H1 hairline
  crack → H2 cracked → H3 fractured/missing segment → H4 broken/absent.

## Deliverables
- `contact_sheet.png` (1590×2243) — labeled 8 expressions + H0–H4 halo strip. **Look at this.**
- `portraits/elyra_portrait_01..08_*.png` — individual expression candidates, 512×922.
- `halo/elyra_halo_h0..h4_*.png` — same neutral face, halo state only, 512×~855.
- `raw/*.webp` — generated source sheets (4×2 expressions, 5×1 halo strip),
  generated from the D25 front ref as identity reference.
- `build_portraits.py` — reproducible crop/contact-sheet builder; `metrics.json` — sizes/hashes.

## Expression → halo mapping (monotonic humanity arc)
| # | Expression | Halo | Read |
|---|---|---|---|
| 1 | Cold android | H0 full, perfect | flat stare, bright ring irises, straight mouth |
| 2 | Curious | H1 hairline crack | head tilt, raised brows, parted lips |
| 3 | Gentle | H2 cracked | soft half-lidded eyes, small tender smile |
| 4 | Hurt | H2/H3 chip missing | wince, knitted brows, cracked seam on left cheek |
| 5 | Determined | H3 segment missing | lowered brows, firm mouth, focused eyes |
| 6 | Wonder | H3 fractured | wide shining eyes, parted lips, faint blush |
| 7 | Grief | H3/H4 ~half halo | teary downcast eyes, tear, trembling mouth |
| 8 | Human smile | H4 broken/gone, 2 falling fragments | warm open smile, crinkled eyes, blush, no ring irises |

Halo strip isolates H0 full / H1 hairline / H2 cracked / H3 fractured
(segment missing) / H4 broken-gone on one neutral face, as a halo-layer reference.
Note: in production the halo should stay a **separate layer** (D17), not baked
into body/portrait frames; these composites are look candidates only.

## Maker conformance check (no independent art-QC gate; user look verdict pending)
PASS as candidate:
- Identity consistent across all 8: white bob, crimson eyes, purple scarf, gold halo.
- Halo damage visibly monotonic left→right/top→bottom; H4 = fragments only.
- No ear units, no floating crystals/shards, no chest core, no navy, no text in art.
- Expressions distinct and readable at contact-sheet size; cold→human emotional
  gradient (ring irises + flat affect early → blush/tears/warm smile late).
- Purple share estimate 11.2–12.7% of portrait frame (incl. background;
  `metrics.json`), 14.7–14.9% in halo-strip crops — frame share, not the
  opaque-character share the <15% lock measures; scarf reads large in bust crop.

Known limits / look-verdict flags:
- Scarf renders as a large diagonal wrap filling the bust bottom (gown barely
  visible in expression crops); larger than the D25 sprite scarf proportion.
- Halo is thicker/more golden than the thin D25 halo; a gold choker/collar
  appears that is not in the locked ref.
- Hair touches/clips at cell edges in the source sheet; crops inherit this.
- Gentle reads slightly smug (narrow eyes); Determined reads angry-adjacent.
- Halo-strip face differs slightly from expression-sheet face (more magenta
  eyes, smaller features) — the two sheets are not one production set yet.
- Pseudo-pixel generated art, upscaled crops (512 wide from ~316px cells);
  not hand-authored pixel masters, no alpha/transparency, dark bg baked in.
- Hurt cheek seam hints android reveal but is not the D16 left-chassis
  battle-damage art (that remains separate, HP-based, not authored here).

## Next (after user look verdict)
Pick/adjust expressions + halo thickness/scarf proportion/choker, then author
production portraits (consistent face, transparent bg, halo as separate layer
per H-stage, expression set reusable across halo stages via compositing).
