# Elyra Idle A 256×384 pixel candidate — cycle10 (maker only)

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Date: 2026-12-28. **CANDIDATE ONLY.** This is generated-source cleanup,
**not hand-authored final art**. User (Neonyne) look verdict required
before any integration. No `git add`/commit/push by this lane,
`workflows/` not touched, no asset integration.
> **D22 NON-CONFORMING (Neonyne, 2026-12-28, cycle 13):** this Idle A
> candidate carries a **blue chest core** (D22 core is a short BLUE
> **spine** core on the upper back, 3 segments — no chest core), a
> gold **ear disc** (D22: NO ear units, resolved none), and a
> **purple scarf** (D22: purple inside lining only — purple scarf
> now out on a literal reading; ⚠ scarf ambiguity flagged,
> replacement not invented). Dress gold must be re-checked against
> **minimal** (not just reduced); **no centre panel**. **Rebuild
> owed** before final look approval; candidate only, not integrated.
> Blue allowed per D21. `workflows/` sync owed (not edited here).
> Lock-change section below is the as-built D21 record, superseded
> on core/ear/purple/gold by D22 / LEDGER D22.

## Lock change applied (2026-12-28)

- **No-blue rule REMOVED — blue allowed.**
- **Small glowing BLUE chest core approved** (supersedes no-chest-core):
  painted over the sternum gold disc, placeholder blue ramp
  (`#1166CC / #35B6FF / #BFEFFF` + glow spill), 134px core+glow.
- **Dress gold reduced:** true dress-gold pixels 648 → 209 (−68%;
  dimmer gold → dark bronze placeholder, brightest → muted antique
  gold). Halo and ear-unit gold untouched.
- **Ear unit PENDING (disc / fin / none) — NOT locked.** Candidate
  keeps the source gold disc as placeholder only; do not treat as the
  chosen design. B/C variants below inherit whichever is chosen.
- **Palette still PENDING.** All colours are placeholder ramps (below).

## Sources

- Primary (Idle A, regal still): `~/workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-a-0-29f5ac97-812c-49ca-813c-b0ca8a9e6ea2.webp` (1312×1632, dark-grey ground)
- Master reference (costume cross-check only): `~/workspace/imagine_media/media-generation-edit-first-image-remove-the-ce-0-4c091db7-f21c-47d8-82a1-5b0e058c58d4.webp`

## Method (`build_elyra_pixel_candidate.py`, reproducible)

1. PIL/scipy background removal: border flood through bg-like pixels
   (≤8/channel from #151419); enclosed halo-interior pocket removed.
   Other enclosed dark areas are dress shading at bg-like values and
   were kept — alpha-filled concavities (e.g. arm/scarf gap) are
   known cleanup debt for the hand-author pass.
2. Source has **13 detached crystals**; smallest (670px, right-mid)
   dropped → **exactly 12**, verified as 12 connected components in
   the crystal layer (sizes 60–183px).
3. **Unfaker** (allowed): `detect` = scale 4; `downscale --scale 4.58
   -m dominant --no-elastic`; `quantize --palette` with the fixed
   **placeholder ramp palette** (`palette-placeholder-ramps.txt`,
   44 colours: black 8 / hair-white 6 / skin 6 / purple 6 / gold 6 /
   crimson 4 / blue-core 5 / misc 3). **Pixel Snapper BANNED, not used.**
4. Cleanup: binary alpha (0 semi-transparent px), crimson eye emphasis
   (quantize merges tiny crimson eyes into browns; restored where
   pre-quantize pixels were strongly crimson, 48px), blue chest core +
   dress-gold reduction (lock change above).
5. Layer split mock (all 256×384 transparent, feet baseline 368):
   body 23,481px / halo 340px / crystals-12 1,111px. Halo extracted
   from the gold ring above the ear units (hair excluded); composite =
   body + crystals + halo. Halo damage stages (H1–H4) NOT done here.

## Measured metrics (`metrics.json`)

- Cell 256×384, bbox [10,29,244,368], feet baseline **368**,
  body height 340px, opaque 24,932px, 0 semi-transparent px.
- **43 opaque colours (≤64 ✓)** — placeholder ramps, palette pending.
- Purple **7.71%** of opaque (validator definition, <15% ✓);
  white 10.04%; crimson eyes present.
- Blue 125px + navy-def 48px = the approved blue chest core only.
- Dress gold 648 → 209px; halo/ear gold retained.

## Validator (honest)

`tools/studio/sprite_validator.py --tier elyra --no-directions` on
composite + body: **VERDICT FAIL — on the blue core alone**
(`NAVY/BLUE mass 125px`, PB-D4). That is the **superseded no-blue
law**; the validator has not been updated for the 2026-12-28 lock
change, so this FAIL is expected and is not a candidate defect under
current locks. Every other check passes (cell, alpha, feet_cx 130.3,
identity colours; see `validator-report.{txt,json}`). Before the lock
change the same candidate passed the validator clean. Validator/tool
update is owed by its owning lane — not edited here.
`--expect-shards` counts shard *files*, not components, so crystal
count is verified by component analysis instead (12 ✓). Halo/crystal
partial layers are not elyra-tier validator subjects.
Validator does not verify pose, costume, core, ear unit or hems —
that is the user look verdict, still owed.

## Known deltas / debt (for look verdict)

- Centre cloth panel between legs present (from Idle A source);
  master reference has a shorter front skirt — reconcile at verdict.
- Purple lining visible at hem tips; black-hems treatment not applied
  in this lane.
- Alpha-filled concavities (arm/scarf gap) retained, see Method 1.
- Eyes read as strong crimson blobs at 2×; hand pass should shape them.
- Ear disc is placeholder pending disc/fin/none choice.
- Palette is placeholder ramps pending user palette choice.

## Spec: Idle B / C same-costume variants (pose deltas ONLY)

Same for A/B/C — do not redesign per pose: identical costume (combat
gown, high-slit layered skirt, armoured thigh boots, black cloth
gloves gold trim, purple scarf, blue chest core, reduced dress gold),
identical placeholder-then-final palette, 256×384 cell, feet baseline
368, body/halo/crystals-12 layer split, 12 white crystals, ≤64
colours, purple inside lining only <15% (D22), no ear units,
short blue spine core upper back/3 segments, dress gold minimal,
no centre panel (applied identically to all poses; current
candidate does not yet meet D22 — rebuild owed). Only pose/expression/orbit deltas:

| | A regal still (this candidate) | B ready stance (combat) | C gentle human (dialogue) |
|---|---|---|---|
| Stance | upright, weight even, arms relaxed at sides | weight shifted, knees bent, one foot forward, torso turned ~15° | weight even, shoulders dropped, slight contrapposto |
| Arms/hands | gloves hanging, fingers loose | guard raised: lead hand chest-high, rear hand low/back | hands low, loosely clasped or one hand over core |
| Head/face | level gaze, neutral | chin down, gaze locked forward, sterner brow | head tilt ~5°, softer brow/mouth, gaze slightly down |
| Scarf tail | hangs straight behind | swings out/back with stance turn | drapes forward over one shoulder |
| Halo | level ring (separate layer) | slight tilt following head | level, marginally lower |
| Crystals | even orbit, 6L/6R | tighter, forward-biased orbit, points angled outward | lower, wider, slower orbit, points angled down/in |

Note: a separate B candidate already exists in
`studio/evidence/elyra-pixel-master-cycle10/` from a different source
image — reconcile that B against this A costume/core/gold/ear state
before authoring B/C, so the set is one costume, not two.

## Files

- `elyra_idleA_candidate_256x384.png` — composite candidate
- `elyra_idleA_body_256x384.png`, `elyra_idleA_halo_256x384.png`,
  `elyra_idleA_crystals12_256x384.png` — layer mocks
- `preview_dark_1x.png`, `preview_dark_2x.png`, `preview_checkerboard.png`,
  `preview_layers_dark.png` (body | halo | crystals)
- `palette_placeholder_sheet.png` (labelled PLACEHOLDER),
  `palette-placeholder-ramps.txt`, `palette-placeholder.json`,
  `quantize-manifest.json`
- `metrics.json`, `validator-report.{txt,json}`,
  `build_elyra_pixel_candidate.py`

## Verdicts

- Candidate production (size/alpha/colours/purple/layers): **PASS**
- Sprite validator under current locks: **FAIL (expected)** — only
  the superseded no-blue rule vs approved blue core; tool update owed
- Hand-authored final: **NOT RUN** (this is cleanup, not final art)
- User look verdict: **NOT RUN** — required on D22-rebuilt candidate (current candidate non-conforming, see banner)
- Idle B/C authoring, halo H1–H4, 8-dir sets, integration: **NOT RUN**
