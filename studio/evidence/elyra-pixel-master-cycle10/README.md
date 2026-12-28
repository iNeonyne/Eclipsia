# Elyra true-pixel master — cycle 10 (maker only, QC owed)

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Date: 2026-12-28. Decisions: LEDGER **D19** (pixel-sprite direction
APPROVED by Neonyne) + **D20** (idle poses A/B/C + black hems).
**Candidate master in evidence for QC + Neonyne look verdict on the
authored pixel. NOT integrated into shipping game assets, not final,
no `git add`/commit/push by this lane, `workflows/` not touched.**
Previous detailed candidate (FAIL by 2 artist reviews) was not used.

> **D22 NON-CONFORMING (Neonyne, 2026-12-28, cycle 13):** this earlier
> B master has **no short blue spine core** (upper back, 3 segments),
> pre-D22 ear/gold state, and purple scarf (D22: NO ear units,
> purple inside lining only — purple scarf out on literal reading,
> ⚠ scarf ambiguity flagged, replacement not invented; dress gold
> minimal; no centre panel; no chest core). **Rebuild or retire**
> against rebuilt A/B/C; candidate only, not integrated/final.
> Blue allowed per D21. `workflows/` sync owed (not edited here).

## Approved direction (D19)

Source: `~/workspace/imagine_media/media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp`
(1312×1632) — true black, purple <15%, white hair/crystals, crimson
eyes, antique gold sparse, contained silhouette, dark background;
black cloth gloves gold trim, armoured legs/thigh boots, variant C
combat gown. Direction approved only; final-sprite verdict (D3) is
on this authored pixel.

## Idle pose plan (D20)

All three poses approved as **context idles**, with **humanity
progression A→C** alongside D17 halo damage:

| Pose | Name | Context | Humanity weighting |
|---|---|---|---|
| A | regal still | exploration | early-game default; recedes as halo cracks |
| B | ready stance | combat | all stages (combat read never softens) |
| C | gentle human | dialogue | late-game default; grows in as halo cracks |

**Authored first: B ready stance** — the D19 approved direction image
is pose B, so this cycle's master is B. A and C are owed to the same
spec (256×384 cell, feet baseline 368, body/halo/crystals layers,
black hems, purple <15%, 12 white crystals).

Variant matrix (pose × halo stage; halo is a separate layer per D17,
geometry re-authored per pose, crack pattern consistent within a
stage; H4 = no halo layer):

|  | H0 full | H1 hairline | H2 cracked | H3 fractured | H4 absent |
|---|---|---|---|---|---|
| A regal | owed | owed | owed | owed | owed (body only) |
| B ready | **this master** | **layer done** | **layer done** | **layer done** | **layer done (empty)** |
| C gentle | owed | owed | owed | owed | owed (body only) |

15 pose×stage combinations from 3 body poses + 12 halo layers
(3 poses × H0–H3) + crystal layer(s); layers compose, body frames
are never re-authored per halo stage. Typical reads: early
exploration A/H0, combat B at current stage, late dialogue C/H3,
epilogue C/H4.

## Black hems lock (D20) — enforced + measured

No white/grey lining; hem reads black. In the hem band (final
y≥225, below the scarf tail): white/grey low-saturation lining
**1,225px → 0px** (recoloured to a true-black ramp), plus 659px
bright purple lining darkened to black-violet. Hair, crystals,
sternum white and the purple scarf above the band are untouched.
Purple after cleanup: **5.51%** of opaque (validator definition),
7.82% broad violet definition — both <15%.

## Method

`build_elyra_pixel_master.py` (reproducible; intermediates in
`_build_tmp/`, deleted after run):

1. PIL/scipy dark-bg key: border flood through bg-like pixels
   (≤6/channel from #151419) + enclosed halo-interior pocket removed
   (5,009px). Skirt-interior flat black is dress, kept.
2. **Unfaker** (`~/workspace/tools/bin/unfake`): `detect` = scale 5;
   `downscale --scale 4.6 -m dominant` (285×355); `quantize -c 56`
   (`quantize-manifest.json`). **Pixel Snapper BANNED, not used.**
   Note: Unfaker quantize palette varies slightly between runs;
   `metrics.json` matches the shipped PNGs in this folder.
3. PIL cleanup: binary alpha (0 semi-transparent px), 1px speck
   removed, crimson eye emphasis (32px), black-hems recolour above.
4. **Crystal count fix:** source has 13 crystals (11 detached + 1
   touching scarf + 1 touching skirt). The smallest detached shard
   (34px, right of glove) was removed → **exactly 12 (6 left /
   6 right)**, verified as 12 components in the crystal layer.
   The two touching crystals were extracted into the crystal layer;
   garment beneath filled true-black where they overlapped it.
5. Layer split (all 256×384, transparent bg, feet baseline 368):
   body / halo / crystals-12; composite = body + crystals + halo H0.
6. Halo damage states from the extracted H0 ring (D17): H1 hairline
   crack (dark wedge, ring complete), H2 cracked (crack opens +
   2 cracks + small gap), H3 fractured (right-lower arc segment
   missing, darkened fractured ends), H4 absent (empty layer).

## Files

- `elyra_pixel_master_256x384.png` — composite candidate master (B/H0)
- `elyra_body_256x384.png`, `elyra_crystals12_256x384.png`
- `elyra_halo_h0..h4_256x384.png` — halo layer variants (h4 empty)
- `preview_dark_2x.png`, `preview_dark_1x.png` — composite on dark bg
- `preview_layers_dark.png` — body / halo H0 / crystals on dark
- `contact_sheet_halo_h0_h4.png` — H0–H4 composited, labelled
- `preview_checkerboard.png` — transparency proof
- `metrics.json`, `validator-master-body.{txt,json}`,
  `quantize-manifest.json`, `build_elyra_pixel_master.py`

## Measured metrics (master, `metrics.json`)

- Cell 256×384, bbox [4,30,251,368] (padding L4/R5/T30, feet
  baseline **368**), body height 338px, opaque 32,328px (32.9% cell),
  0 semi-transparent px, 76 opaque colours (56-colour quantize +
  cleanup ramps).
- Purple **5.51%** validator-def / 7.82% broad (<15% ✓); true black
  63.6%; white 8.6% (hair/crystals/sternum); crimson eyes present
  (0.10% — eyes only); antique gold 6.0% broad def (halo, ear units,
  trim lines, boot straps — sparse lines, no gold masses);
  **navy 0px, blue 0px**.
- Crystals layer: 12 components ≥10px, 0 purple, white-dominant.
- Halo px: H0 375 / H1 375 / H2 345 / H3 218 / H4 0.

## Validator (honest)

`tools/studio/sprite_validator.py --tier elyra --no-directions`
on master + body: **VERDICT PASS** (exit 0). Master PASS clean
(feet_cx 112.2, body_h 338, navy/blue 0). Body alone WARN:
feet centre x 109 vs 128 (>16px design target; ready-stance weight
shift, crystals extend the composite bbox). Halo/crystal layers are
not validator-run as elyra tier (feet/identity checks don't apply to
partial layers); they are measured by component count above.
Validator does not verify pose, gloves, halo stage or hems — that
is Neonyne's look verdict (D3), still owed, plus independent QC.

## Recording + sync owed

Approval recorded in studio LEDGER (D19+D20, D3 wording), CURRENT,
STATUS, 03-ROADMAP (locks + D19/D20 rows, D1–D20 header), canon cast
spec `docs/docs/04_ART_ASSET_BIBLE.md` §3 (+ status-table rows).
**`workflows/` sync owed to Playbook loop (NOT edited here):** sync
Elyra identity to D19+D20 (approved pixel direction + authored-pixel
verdict gate; idle poses A regal/exploration, B ready/combat,
C gentle/dialogue, humanity A→C with halo damage; black hems, no
white/grey lining; purple <15%) in `workflows/BOUNDARIES.md`
(highest priority), `31-character-design.md`,
`121-hd2d-sprite-cast-contract.md`,
`120-ai-2d-sprite-cleanup-consistency.md`,
`30-art-direction-bible.md`, `70-elyra-shard-forms-production.md`,
`67-dialogue-portraits-expression-art.md`,
`roles/05-character-art.md`, `find_playbook.py` keywords; AGENTS.md
direction bullet likewise. Until then studio/docs above are the
updated record.

## Owed

Independent QC; D22 rebuild (spine core/no ear/purple inside
lining only/dress gold minimal/no centre panel) or retire this
master; Neonyne scarf clarification + look verdict on rebuilt
authored pixel (D3); 8-dir sets per pose (back dirs show spine
core); integration only after verdict + D13 shipping-set call.
