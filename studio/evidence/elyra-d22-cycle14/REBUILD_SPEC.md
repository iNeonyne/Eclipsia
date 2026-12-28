# Elyra D22 rebuild spec — cycle14 (candidate prep)

Date: 2026-12-28. **CANDIDATE ONLY.** This spec + the front/back
pipeline proof in this folder prepare the D22 rebuild; they are not
hand-authored final art, nothing is integrated, and no git
add/commit/push or `workflows/` edit was made by this lane.
**Pending Neonyne verdicts: look/identity (D3), final palette, and
scarf treatment.** Maker conformance only — no art self-approval,
no independent art-QC gate.

## 1. Locks this rebuild must hold

| Lock | Requirement |
|---|---|
| D22 core | Short **blue spine core on the upper back, exactly 3 segments**. No chest core in any direction. Glow/emissive was not specified in D22 — do not invent it; it rides palette/look. |
| D22 ears | **No ear units** (resolved `none`): no disc, fin, headphone, headband or cable. Hair covers the ear zone. |
| D22 purple | **Purple inside lining only.** A purple scarf is not inside lining, so no purple scarf may be authored. ⚠ Scarf ambiguity is flagged for Neonyne: do not invent a replacement scarf colour/form until clarified (recolour / removal / other). |
| D22 gold | **Dress gold minimal** (body gold is thin muted lines/hardware only, never masses). Halo gold is a separate layer and exempt from the dress-gold budget. |
| D22 panel | **No centre panel** between the legs; inter-thigh gap open, overskirt tip lateral. |
| D21 | Blue allowed (incl. navy); no navy purge. D14 heraldry stands. |
| D15/D18 | Variant C combat gown, high-slit layered skirt, armoured legs/thigh boots kept, less arm armour, black cloth gloves with gold trim. |
| D16 | Android cues: subtle clean joint seams, ring irises at full health; hurt = left chassis reveal (CAST8-03 D1/D2, no art yet, honest fallback to base). Ceramic-doll direction not used. |
| D17 | Halo arc H0 full → H4 absent, story-permanent, separate layer, never heal-repaired, never baked into body frames. Ch.1 = H0. |
| D19/D20 | Pixel-sprite direction; idles A regal / B ready / C gentle as context idles; black hems (no white/grey lining). |
| D23 | **Master 512×768 authored in a 256×384 runtime cell** (2× authoring). Runtime/atlas cells stay 256×384; masters never ship resident. |
| Crystals (cycle14, superseding) | **Crystals ditched for now: 0 floating crystals in Elyra idle.** This supersedes the same-cycle "exactly 6 faceted shards" instruction and the older 12-crystal orbit for idle. See §7 for the open weapon-form implication — combat is **not** redesigned here. |
| Palette | **PENDING.** All colours in the proof are placeholder ramps (`palette-placeholder-ramps.txt`); do not sample them as final. |

Existing A/B/C candidates, the earlier B master and halo composites
remain D22-non-conforming (chest core / ear disc / purple scarf /
12 crystals) and are not approval candidates as-is.

## 2. Cell geometry (master → runtime)

- Master canvas **512×768**, transparent, binary alpha
  (0 semi-transparent px in the proof).
- Feet baseline: last opaque row **y=736–737 master** (1px sole
  thickness so the 2×2 runtime downsample lands exactly),
  **y=368 runtime** (16px bottom margin in the 256×384 cell).
- Proof bboxes: front composite x157–362, y58–737 master
  (x78–181, y29–368 runtime); back x165–354, y60–737 master
  (x82–177, y30–368 runtime). Body centre ≈ cell centre in both
  views now that no crystal orbit widens the content bbox.
- Runtime proof = 2×2 dominant-colour downsample of the master,
  alpha kept at ≥2/4 opaque. Production packing may choose its own
  downsample, but must re-prove: feet 368, spine segments still
  exactly 3 blue components (back) / 0 blue (front), purple still
  lining-only and <15%, ≤64 opaque colours, binary alpha.
- 8-dir guaranteed / 16-dir stretch; same cell, baseline and layer
  split in every direction. Front proof is the Idle A ¾-front pose;
  back proof is straight back. Neither is a finished S/N direction
  frame — direction frames are rebuild work, not claimed here.

## 3. D22 features, as constructed in the proof

### Spine core (back only)
- Exactly **3 diamond segments** on the upper-back centreline
  (proof: centre x=270 master, segment centres y=238/272/306,
  segment size 20×30 master ≈ 10×15 runtime, 4px master gaps).
  Total span y223–321 master — short, upper back only, never a
  full-spine strip.
- Placeholder blue ramp only (`#1166CC` edge / `#35B6FF` mid /
  `#BFEFFF` centre); **no glow spill** (not in D22).
- Front: **0 blue px** at master and runtime. Back: exactly
  **3 blue components** at master and runtime (measured, §8).
- Direction rule for the rebuild: segments read in back and
  ¾-back directions, foreshorten in side directions, and are
  absent from chest/front directions. Segment count never changes
  with direction, pose, halo stage or damage tier.

### Ear units
- Front ear discs removed (1,484 master px) and the zone filled
  onto the hair ramp. Back: hair already covers the ears; no ear
  hardware present or authored. Hand pass must redraw hair strands
  over the ear zone (proof fill is flat — known delta, §9).

### Purple inside lining only
- Scarf wrap + tail withheld as a mask
  (`elyra_d22_{front,back}_scarf_withheld_mask_NOT_A_SPRITE.png`,
  red outline in `preview_annotated_d22.png`). The mask is an
  evidence/annotation layer, **never a sprite layer**. Under it the
  proof completes only body anatomy (neck/upper-chest/trapezius
  skin underlay + bodice/back inpaint) so the figure reads; that
  underlay is placeholder, not a scarf/collar design, and must be
  redrawn once Neonyne clarifies the scarf.
- Remaining purple is confined to a thin band inside the skirt
  panels (proof rule: purple-palette px kept only at skirt-lining
  depth 3–9 master px from the panel edge, outer hem recoloured
  black for the black-hems lock; all other purple recoloured).
- Measured purple: front body **1.00% master / 0.80% runtime**,
  back body **1.16% / 0.97%** of opaque — well under the <15% cap.
  Purple nowhere else: never crystals (none in idle), hair, eyes,
  boots, gloves, bodice — and not the scarf.

### Gold minimal
- Body gold ramp shifted down two steps (brightest lines survive as
  muted antique gold, the rest becomes dark bronze); boot-zone gold
  reduced one further step. Halo layer untouched.
- Measured body gold (validator-family gold definition, halo
  excluded): front **0.36% master / 0.32% runtime**, back
  **0.61% / 0.53%** of opaque. Candidate budget for the rebuild:
  body gold-def **≤0.75%** at master, thin lines only.
- ⚠ Count tension to resolve at look verdict: the cycle-10 model
  sheet's glove/boot gold-band counts predate D22 and are a ceiling,
  not a floor. If "minimal" is judged to need fewer bands, band
  count — not just brightness — is a look decision, not assumed here.

### Centre panel
- Front centre panel cut to an open inter-thigh gap (proof polygon
  in `metrics.json`). The cut is a proof mask: inner thigh/boot
  edges inside the polygon are placeholder and must be redrawn in
  the hand pass so the gap reads as anatomy + skirt panels, with
  the overskirt tip lateral and never entering the gap.

### Crystals: 0 in idle
- No crystal/shard layer exists in this proof; composite = body +
  halo only, and each composite is a **single connected component**
  (master and runtime) — no detached floating element of any kind.
- Do not re-add an orbit, halo-adjacent shards, or "decorative"
  crystals to idle frames under the current lock.

## 4. Layer split (per pose × direction)

| Layer | Contents | Notes |
|---|---|---|
| `body` | Figure, gown, gloves, boots, hair, seams, spine core (back dirs) | No halo, no crystals, no ear units, no chest core, purple lining only, gold minimal |
| `halo_h0..h4` | Halo ring per D17 stage | H4 = empty/absent; crack pattern identical across poses/dirs within a stage |
| `scarf_withheld_mask` | Evidence mask only | **Not a sprite**; deleted/replaced once scarf treatment is decided |
| damage overlay (future) | Left-chassis reveal D1/D2 | Composes over body, under halo; no art yet |
| emissive (optional, future) | Crimson eyes; spine-core glow **only if** look verdict adds it | Core itself stays in `body` |

Composite order: body → damage overlay → halo. There is no crystal
layer in idle under the current lock.

## 5. Palette roles (placeholder, pending)

Warm / contrast / muted directions still to be tested on identical
geometry and judged by Neonyne. Until then only roles/budgets lock:
black dominant (gown/skirt/gloves/boots/hems), white hair only
(no crystals in idle), pale skin, purple inside lining only (<15%,
proof ≈1%), gold minimal lines + halo, crimson eyes only, blue
spine core only (back, 3 segments). A palette test that breaks a
role budget fails even if it looks good.

## 6. Rebuild sequence (A/B/C, then directions)

1. Scarf clarification from Neonyne (blocks final neckline/scarf
   authoring; everything else can proceed).
2. Hand-author front (A regal) + back masters at 512×768 to §2–§4,
   redrawing the proof's placeholder zones (neck/chest underlay,
   ear-zone hair, centre-gap leg edges, eye/ring-iris shaping,
   clean single-arc seams with no crack texture at full health).
3. Derive B ready / C gentle from A geometry (same costume, counts,
   layers; posture/expression only), then 8-dir sets. Spine core
   appears only where the back reads; count stays 3.
4. Halo H0–H4 layers per pose/dir; damage D1/D2 overlay when
   scheduled. Palette pick → re-ramp → re-prove §8 checks.
5. Neonyne look verdict on rebuilt candidates (D3) before any
   integration; integration only after verdict + explicit approval.
   No asset push without approval.

## 7. ⚠ Open: weapon-form implication of 0 idle crystals

Weapon forms (Dual Blades / Sword / Scythe) were previously
specified as visibly assembling from Elyra's floating shards.
With crystals ditched and **0 floating crystals in idle**, that
assembly origin is now undefined. This lane does **not** redesign
combat and invents no replacement. Open questions for
Neonyne/coordinator (and the crystals-cycle14 lane):

- Do shards appear only in combat/forms (spawn-in), assemble from
  the spine core/halo, or are forms redesigned without shards?
- Does shard countability (a prior QC gate) still apply, and to what?
- Which existing combat/code/docs statements (shard assembly,
  morph, form allocations) are superseded vs still live?

Until answered: idle frames carry 0 crystals, and no form/attack
frame should be authored from the old 12- or 6-shard orbit spec.

## 8. Pipeline proof + measured conformance

Method (`build_elyra_d22_cycle14.py`, reproducible): border-flood
background key → **Unfaker** downscale `--scale 2.29 -m dominant
--no-elastic` (half the cycle-10 256-cell scale, i.e. master
resolution) → Unfaker quantize to the placeholder palette → D22
surgery (§3) → layer split → 2×2 dominant runtime downsample.
**Pixel Snapper banned, not used.**

Sources (generated, D22-non-conforming as-is, geometry/costume
source only): front Idle A `29f5ac97…` and back `d19e686e…` in
`~/workspace/imagine_media/` (full names + SHA-256 in
`metrics.json`). The back source was found unrecorded in
`imagine_media` with no studio record referencing it; it is not
claimed as an approved candidate.

| Check (maker conformance) | Front master | Front runtime | Back master | Back runtime |
|---|---|---|---|---|
| Size | 512×768 ✓ | 256×384 ✓ | 512×768 ✓ | 256×384 ✓ |
| Feet baseline | 737 | 368 ✓ | 737 | 368 ✓ |
| Opaque colours (≤64) | 39 ✓ | 38 ✓ | 41 ✓ | 41 ✓ |
| Semi-transparent px | 0 ✓ | 0 ✓ | 0 ✓ | 0 ✓ |
| Purple % opaque (<15, lining only) | 0.99 ✓ | 0.79 ✓ | 1.13 ✓ | 0.95 ✓ |
| Blue px / components | 0 / 0 ✓ | 0 / 0 ✓ | 900 / **3** ✓ | 232 / **3** ✓ |
| Body gold % (halo excl.) | 0.36 | 0.32 | 0.61 | 0.53 |
| Idle crystals / detached comps | 0 / 1 comp ✓ | 0 / 1 ✓ | 0 / 1 ✓ | 0 / 1 ✓ |
| Sprite validator | PASS (`--master`) | PASS | PASS (`--master`) | PASS |

Validator: `tools/studio/sprite_validator.py --tier elyra
--master --no-directions` (masters) and without `--master`
(runtimes), composite + body, **VERDICT PASS, 4+4 files**
(`validator-report.txt`). Honest limits: the validator's help text
still describes the superseded chest-core/ear-pending state, and it
does not verify spine-core count, ear units, scarf, lining
placement, centre panel or crystal count — those are measured by
`metrics.json` conformance checks above and judged by Neonyne's
look verdict. Validator/tool sync for D22 + 0-crystal idle is owed
by its owning lane; not edited here.

## 9. Known deltas / debt (for look verdict)

- Neck/upper-chest/trapezius underlay is placeholder anatomy where
  the scarf is withheld; neckline is **not** a design proposal.
- Centre-gap leg/boot inner edges are a proof cut, not redrawn
  anatomy. Ear-zone hair fill is flat. Eyes read as crimson blobs;
  ring irises not shaped. Arm seam lines retain source crack-like
  branching (must become single clean arcs). Alpha-filled
  concavities from the source keying remain in places.
- Front is ¾-pose Idle A, back is straight back; poses B/C, 8-dir
  sets, halo H1–H4 and damage tiers are **NOT RUN** here.
- Palette is placeholder; scarf, look and palette verdicts NOT RUN.

## Verdicts

- Rebuild spec + front/back candidate pipeline proof: **PASS**
  (maker conformance, §8)
- Sprite validator (master + runtime, composite + body): **PASS**
- Hand-authored final art: **NOT RUN**
- Neonyne look / palette / scarf verdicts: **NOT RUN — required**
- Weapon-form implication of 0 idle crystals: **OPEN** (§7)
- Integration into game assets: **NOT RUN** (not authorised)
