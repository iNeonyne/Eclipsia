# Elyra true-pixel master — production spec (cycle 10 prep)

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Date: 2026-12-28. **Prep/spec + pipeline proof only. No final art claim,
nothing integrated, no git add/commit/push, `workflows/` untouched.**
Palette choice **PENDING user** (warm / contrast / muted) — not locked.
**D22 update (Neonyne, 2026-12-28, cycle 13): short BLUE SPINE
core on upper back, 3 segments (supersedes D21 chest core — no
chest core); NO ear units (resolved none); purple inside lining
only (purple scarf now out on literal reading — ⚠ scarf ambiguity
flagged, replacement not invented); dress gold minimal; no centre
panel; blue allowed per D21 (no-blue rule removed, D14 heraldry
stands); final palette still PENDING. Existing candidates
non-conforming — rebuild owed.**

## Master reference (updated)

`~/workspace/imagine_media/media-generation-edit-first-image-remove-the-ce-0-4c091db7-f21c-47d8-82a1-5b0e058c58d4.webp`
(1312×1632) — approved master candidate geometry: **no centre
panel between legs**, clean joint seams, black
gloves, black hems, armoured legs, white crystals, **FULL halo**.
Per D22 it is now **missing the short blue spine core (upper
back, 3 segments)**, its dress gold is pre-minimal, its ear units
must be removed (none), and its purple scarf is non-conforming
(purple inside lining only; scarf clarification owed) — rebuild
must fix all of these.
Supporting approved direction: repaint `b36d87e5`, black hems
`9325e82b`, idles A regal `29f5ac97` / B ready `a53ea4a8` /
C gentle `7d73165d` (all in `~/workspace/imagine_media/`).

⚠️ Supersession: the candidate layers already in this folder
(`elyra_body_256x384.png` etc., see `README.md`) were derived from
`b36d87e5` and retain "sternum white" — there must be **no chest
core** (D22 core is spine/upper back). They are pipeline proof
only; body must be rebuilt from `4c091db7` **plus** the short blue
spine core (upper back, 3 segments), **no ear units**, purple
inside lining only (scarf ⚠ clarification owed), dress gold
minimal, and no centre panel before any final look verdict. Maker conformance +
Neonyne look verdict still owed; no independent art-QC gate.

## Locks (must hold in every frame)

- Fighting gown (variant C combat gown, high-slit layered skirt)
- Armoured legs / thigh boots; black gloves (gold trim)
- **0 floating crystals in idle (D24 ditched/paused)** — former 12-crystal layer and 6 faceted white variant-B proposal both ditched/paused for idle; weapon-form assembly OPEN
- **Purple inside lining only (D22), <15% of opaque px** (purple scarf out, literal reading; ⚠ scarf clarification owed, replacement not invented)
- **FULL halo at start; halo breaks progressively as she becomes
  human** (H0 full → H1 hairline → H2 cracked → H3 fractured →
  H4 absent; separate layer per state, body never re-authored)
- Idle A regal (exploration) / B ready (combat) / C gentle
  (dialogue) — all approved; humanity weighting A→C with halo damage
- Artist fixes: **NO ear units (D22, resolved none)**; clean
  joint seams (**no cracks** in skin/body); **short BLUE spine
  core, upper back, 3 segments, no chest core (D22)**; **no centre
  dress panel**; **dress gold minimal**; black hems (no white/grey
  lining); blue/navy allowed (D21)

## Cell layout (256×384)

- Cell 256×384, transparent bg, binary alpha (0 semi-transparent px)
- Feet baseline **y=368** (16px bottom margin); halo top ≥ y=24
- Body height target ~330–345px; horizontal centre x=128, feet
  centre within ±16px of 128 (ready-stance weight shift may warn)
- Safe margins: crystals may use full cell width; body bbox inside
  x 16–240 so 8-dir rotations don't clip scarf/skirt tails
- 8-dir guaranteed / 16-dir stretch; same cell+baseline all dirs
- True pixel: authored/quantized at cell res, colour budget ≤80
  opaque colours per composite (candidate proof: 76), no AA fringe

## Layer separation (per pose × direction)

| Layer | Contents | Notes |
|---|---|---|
| `body` | figure, gown bodice (no chest core) + short blue spine core upper back/3 segments, armoured legs, gloves, **no ear units**, hair, seams | no halo, no crystals; dress gold minimal; spine core reads in back dirs |
| `scarf_skirt` | scarf (⚠ colour/form pending clarification — **not purple**, D22) + skirt tails/hems with purple **inside lining only** | separate so scarf/skirt can lag/sway; black hems; purple budget lives in inside lining only |
| `halo_h0..h4` | halo ring per damage state | H4 = empty layer; crack pattern consistent per stage across poses |
| `crystals12` | exactly 12 white crystals | separate sprites for orbit/bob animation; 6L/6R default |
| `emissive` (optional) | crimson eyes, crystal glints, spine-core glow **only if** look verdict adds glow (not specified in D22) | spine core itself stays in `body`; no chest-core glow |

Composite order: crystals (back) → scarf_skirt → body → halo →
crystals (front subset) — split crystal layer back/front if orbit
depth is wanted; count across both must stay 12.
15 pose×halo combos per direction from 3 bodies + 12 halo layers.

## Palette ramps — PLACEHOLDER, PENDING user

`palette-ramps-placeholder.{json,png}`: warm / contrast / muted
options × ramps (black, purple_inside_lining_only, white_crystal_hair, gold
(minimal on dress), skin, crimson_eye, **blue_spine_core**),
2–4 steps each, seeded from the candidate
quantize palette. **Do not lock** until user picks; re-ramp is a
palette swap only if layers stay ramp-indexed (keep ≤4 steps/ramp).

## Pipeline proof (this folder)

1. Reference → dark-bg key → Unfaker downscale/quantize (Pixel
   Snapper BANNED) → PIL cleanup → layer split → validator.
   Existing proof: `build_elyra_pixel_master.py`, `metrics.json`,
   `validator-master-body.{txt,json}` (sprite_validator PASS).
2. `validate_elyra_refs.py` (PIL+numpy+scipy) →
   `validator-refs-cycle10.json`: colour count, purple share,
   crystal components on master + all approved refs + candidate.

### Validator results (honest, 2026-12-28 run)

| Image | Size | Colours | Purple %fg | Purple<15% | Crystal-like |
|---|---|---|---|---|---|
| **MASTER 4c091db7** | 1312×1632 | 77,587 | 17.93 | **FAIL** | 47 (frag.) |
| repaint b36d87e5 | 1312×1632 | 70,498 | 23.08 | FAIL | 53 |
| black hems 9325e82b | 1312×1632 | 69,829 | 24.89 | FAIL | 47 |
| idle A 29f5ac97 | 1312×1632 | 65,873 | 24.14 | FAIL | 47 |
| idle B a53ea4a8 | 1312×1632 | 79,567 | 22.70 | FAIL | 45 |
| idle C 7d73165d | 1312×1632 | 72,409 | 22.32 | FAIL | 45 |
| candidate composite | 256×384 | 76 | 10.16 | PASS | 20 |
| candidate crystals layer | 256×384 | 29 | 0.00 | PASS | 11+1=**12 ✓** |

Reading: refs are AI-painted, not true pixel (~70k colours) — colour
count FAIL vs ≤80 budget is expected pre-quantize. Purple def here
(B>R>G, sat>0.25) is broader than sprite_validator's (candidate:
10.16% here vs 5.51% there); under it all refs exceed 15%, master
lowest — **production frames must pull purple under 15%** (scarf
value/area is the lever). Crystal component counting on painted
refs is **NOT RUN as a count** (47 fragments = hair/glint breakup,
method invalid there); exact count is only valid on the separated
crystal layer, where it confirms 12. Visual count on master ≈11
visible shards — authoring must place exactly 12.

## Owed / NOT RUN

- Rebuild body/scarf-skirt layers from master `4c091db7` **adding
  the short blue spine core (upper back, 3 segments), removing ear
  units + chest core, purple inside lining only, dress gold
  minimal, no centre panel** — NOT RUN this cycle (spec/proof only)
- **Scarf clarification (Neonyne)**: purple scarf now out (literal
  D22); confirm recolour/removal/other — do not invent replacement.
  Ear choice resolved none (D22), no longer owed.
- Palette pick (user) → lock ramps (incl. blue spine core, purple
  lining-only) → re-ramp proof
- Poses A + C authored to spec; 8-dir sets; halo H0–H4 per pose
- Neonyne look verdict on authored pixel; integration only after
  verdict + explicit approval (no asset push)
