# CAST maker B — cast/portraits (Blazium) — CANDIDATE, not final

Skills: eclipsia_game_dev + blazium_android_game_builds. Project
`~/workspace/Eclipsia-Godot`. Scope honoured: only `assets/ui/portrait_*.png`
(new copies) + new `data/portraits.json` in project; **no scripts/scenes edited**
(UI maker wires). No publish/APK. Internal QC only — maker ≠ final QC.

## Audit inventory
- `assets/ui/` before: 4 legacy Elyra icons 96×96 opaque
  (`elyra_portrait_neutral/smile/hurt/determined.png`, Dec 26) + game icons.
  No Nia/Maren/Alba/remnant portraits. No script/scene/data referenced
  "portrait" (grep clean) — portraits were unwired.
- `assets/candidate256/portraits/`: `portrait_elyra/nia/maren.png`, each
  464×464 transparent. **No remnant portrait, no Alba portrait.**
- `assets/candidate256/cast_hd/`: full-body HD only for remnant
  (`boss_remnant_hd.png` 379×484) and Alba (`alba_hd.png` 190×314) — not
  portraits; not cropped/fabricated into portraits.
- `assets/source256/`: 4 environment sheets (city/interior/tiles/world), no cast.
- `your_files/cycle6-cast` (+`-qc`): portrait *prep spec only* (0 portraits then,
  Unity-era paths, approval note); `q4-cast-*`: cast audit/contact sheets,
  0 final; `q6-audio-ui-lead-*`: UI/HUD audit, no portrait art. Nothing newer
  superseding the candidate256 portraits found.
- Dialogue speakers in `data/`: elyra, nia, maren, alba, stage (+ repairer,
  trader in side quest). Remnant is not a Ch1 dialogue speaker.

## Integrated (byte-identical copies, sha256 verified)
| Speaker | Integrated path | Source | Size | sha256 (first 12) |
|---|---|---|---|---|
| Elyra | `assets/ui/portrait_elyra.png` | candidate256/portraits/portrait_elyra.png | 464×464 | e9dcaf1e6ff8 |
| Nia | `assets/ui/portrait_nia.png` | candidate256/portraits/portrait_nia.png | 464×464 | 5fa0ac92bc8d |
| Maren Holt | `assets/ui/portrait_maren.png` | candidate256/portraits/portrait_maren.png | 464×464 | d1cd916e5b5f |

Manifest: `data/portraits.json` (new) — schema_version 1, status candidate,
per-speaker default/expressions, dims, sha256, opaque %, palette %, source
provenance, gaps, legacy warning, wiring note for UI maker
(null = name-plate only, no fallback/substitution). New PNGs have no `.import`
yet — Blazium headless import generates them; not run here to avoid churning
the shared project during parallel makers (IMPORTED level NOT RUN).

## Palette check (measured, % of opaque px; HSV buckets in manifest)
- Elyra: purple **5.13%** (scarf/lining only, visual confirm), red **2.82%**
  (eyes + forehead/chest gems), near-white 10.26% (white bob; **white crystal
  shards absent — correct, separate layer, never baked in**), blue 0.24%
  (minor shading, no blue outfit visually), magenta **0.00%**. Hood off/down,
  gold halo + round gold ear units present. PASS internal.
- Nia: purple 0%, magenta 0% (red bucket 17.3% = hair/dress, rule is Elyra's).
- Maren: purple 0.47%, magenta 0%; reads adult man (beard, green healer coat,
  herb staff). PASS internal.
- Legacy 96×96 Elyra icons: purple **~57%** (purple background), opaque,
  different style/scale — flagged in manifest
  `legacy_candidate_inconsistent_do_not_mix_with_candidate_portraits`, kept on
  disk (no delete gate used). UI maker must not mix them with 464 candidates
  without an independent-QC decision.

## Cast consistency side-by-side (internal QC, white + dark)
Evidence: `contact-white.png`, `contact-dark.png` in this folder (labelled
internal QC contact sheets, not in-game screenshots; includes legacy Elyra +
remnant/Alba HD bodies marked "NO portrait" for gap visibility).
- Same warm painterly-pixel family, outline weight and light direction across
  Elyra/Nia/Maren; head sizes comparable (Maren larger adult male, Nia smaller
  — intentional reads). Elyra darker than cast (protagonist/android) but white
  bob + halo + purple scarf anchor her on both backgrounds.
- Watch items for independent QC: Elyra black cloak and Maren dark coat lose
  edge contrast on dark background (faces/anchors still read); portrait
  framing differs (Elyra left-weighted bbox, Nia right-weighted, Maren centred)
  — UI maker should anchor consistently, QC to judge in dialogue box at phone
  size. NOT RUN: in-engine dialogue screenshot, phone-size, device.

## Gaps (exact)
1. **Remnant portrait: does not exist** — manifest `remnant: null` + gap note.
2. **Alba portrait: does not exist** (she is a Ch1 speaker!) — `alba: null`;
   name-plate only until art ticket. Highest-value next portrait.
3. Repairer/Trader (unnamed quest speakers): no art, null.
4. Expressions: only neutral candidate for Elyra/Nia/Maren;
   smile/hurt/determined candidate expressions missing for all (legacy Elyra
   96×96 set is not a substitute, see above).
5. `.import` generation + in-engine wiring/QC owed (UI maker + independent QC).

## Validator (parse + mutation)
`validate_portraits.py --self-test` → **PASS**, 6/6 mutations caught
(status→final, hash tamper, Nia removed, Elyra purple 57.6%, remnant
fabricated, Alba gap undocumented). Output: `validator-results.txt`.
`data/portraits.json` also parses via `python3 -m json.tool`.
Truth ladder: STATIC (parse/validator/palette) done; IMPORTED/RUNTIME/VISUAL
in-engine/DEVICE **NOT RUN**. Status remains **candidate, not final**;
strictly-final count unchanged.
