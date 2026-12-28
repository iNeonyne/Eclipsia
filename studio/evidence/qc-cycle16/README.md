# Independent QC — cycle16 colour/layers/idlefix/UI/audio/gate/budget — 2026-12-28

QC wrote no production/test/art code (only this evidence dir;
generator reruns wrote to `/tmp/qc16-gate`, `/tmp/qc16-audio`).
No git/commit/push, `workflows/` untouched. Hashes before/after
(logs 00/05): all 385 claim files identical — tree did not move
under QC for these paths. Maker claims: `elyra-final-cycle16/
{colour,layers}`, `elyra-idlefix-cycle16`, `ui-cycle16`,
`audio-cycle16`, `gate1a-cycle16`, `budget-cycle16`.
Metrics/conformance/code only — no independent art-QC gate;
Neonyne look/identity + listening + device verdicts NOT RUN.

## Verdict: QC FAIL (claims as stated, minor) — all substantive claims PASS

Every substantive claim reran/recomputed **exactly** (below).
QC fails the cycle as stated for one minor audio misstatement,
per QC15 precedent on README accuracy:

- Audio REPORT: "clean zero endpoints" — actual WAV endpoints
  are telegraph `2,2` and strike `-262,-262` (16-bit samples;
  strike ≈ −42 dBFS, click risk low but not zero). Correction
  owed in REPORT or generator; not a wiring/identity defect.

Two definition caveats (claims true only under maker definitions,
README should say so):

- Layers "reconstruction exact (verified from saved files)":
  exact under opaque-over composite with semi-transparent core
  glow (alpha≤128, 4,243px back) excluded. Naive alpha-over
  composite differs from back master by exactly those 4,243px.
  Engine playback must treat core-glow as additive/separate,
  not alpha-over the master, or it will double-apply glow.
- Colour cell crimson "26 front / 8 side": eye-crop red-threshold
  count (R>100, R>B+55, G<90), not crimson-ramp-exact
  (ramp-exact cell px: front 18, side 7; master ramp-exact
  98/29 exact as claimed).

## Reruns

| Check | Result | Log |
|---|---|---|
| Metrics recompute (`check_cycle16.py`, 86 checks) | 85 PASS, **1 FAIL** (audio endpoints), exit 1 | 01 |
| Colour validator masters+cells | VERDICT PASS/PASS, height/feet WARNs as claimed, exit 0 | 02 |
| Layers validator `--elyra-final` masters + cells | VERDICT PASS/PASS, no WARNs, exit 0 | 02 |
| Idlefix plain masters36+cells36 | VERDICT PASS/PASS (WARNs), exit 0 | 02 |
| Idlefix `--elyra-final` all36 | VERDICT FAIL exit 1, sole FAIL reason off-palette (72/88/94 colours by dir), 0 detached/purple/blue FAILs | 02 |
| Budget model / audit | model 18/18 PASS exit 0; audit 12/15 hard + guide 3/5, exit 1, numbers identical to maker | 02 |
| GD `test_ui_cycle16_20261228` | PASS 6 tests / 73 asserts, exit 0 | 03 |
| GD `test_gate1a_cycle16` | PASS 5 / 33, POI p90 6.20 max 6.80, exit 0 | 03 |
| GD `test_audio05_cycle16` (real tree; maker scratch only) | PASS 3 / 35, exit 0 | 03 |
| Gate register generator → /tmp | exit 0, 8/8 outputs byte-identical | 04 |
| Audio cue generator → /tmp | exit 0, WAVs+`.import`+REGISTRY byte-identical | 04 |

## Colour — PASS (candidate, look NOT RUN)

- Palette 124 unique ≤128; masters/cells on-palette (0 off),
  cell colours 97/120/109, binary cell alpha, sizes exact.
- After-snap metrics exact all views: alpha, colours, bbox,
  purple px/mean S/mean H (maker def hue255–335, S>70, V>45),
  near-black 25.9/41.6/33.4%. Purple share 7.2/10.1/11.2% and
  mean S 114/144/128 as README states.
- Crimson master ramp-exact 98 front / 29 side; cell counts
  per caveat above. True-scale preview 1280×720.
- Validator PASS with inherited geometry WARNs (height
  730–738, bbox bottom 749–754) — not hidden, as claimed.
  Colour lane does not fix registration; layers lane does,
  but on cycle15 palette/geometry — colour+layers are not yet
  merged into one master set (integration owed, not claimed).

## Layers — PASS (candidate, look NOT RUN)

- Registration exact: heights 720/714/712, bbox bottom 736,
  feetCx (pixel-centre, bottom64) 256.03/255.97/255.92;
  cells 360/357/356, bottom 368, feetCx 127.91/127.93/128.17.
- Every master+cell exactly 1 alpha component, 0 off-palette
  (shared 128, hex==rgb), layer px exact, halo H0–H4 exact
  (front 2004/2004/1735/1349/0, back 2286/2286/2159/1780/0,
  side 1937/1937/1851/1573/0), core back-only 2036px.
- Reconstruction exact under maker composite (caveat above);
  underpaint overlap present body-under-scarf 6682/9607/9908px,
  skirt-under-body 11421/10676/9918px (native claimed counts
  are pre-registration, not directly comparable).
- Own 25/25 checks in metrics; repo validator PASS no WARNs.

## Idlefix — PASS (tear fixed; off-palette FAIL owed as stated)

- 219 PNG, manifest exact all 36 (master/cell opaque/colours/
  semi/bbox-inclusive, tear + cell_tear components/detached/
  empty-rows). Max master detached **60px** (<200 gate; was
  18,051–40,600), empty rows 0, cell detached ≤29, cell
  colours 101–113.
- 93/219 byte-identical to cycle15, 126 changed — exact.
- Plain validator PASS 36+36; `--elyra-final` FAIL sole reason
  off-palette, zero detached FAILs — QC15 defect closed.
  Shared-palette remap, owed dirs, look: NOT RUN/owed as stated.

## UI — PASS headless (device NOT RUN, S-12 still NOT PASS)

- GD rerun 6/73 PASS exact (interact rest→menu, resonance
  precedence, slot kind labels, explainer/confirm, pause label,
  POCO dp audit). Captures 5× 1600×720; capture log audits
  save_slots 6 / sanctuary 4 / pause 12 buttons worst 48.0dp
  PASS, `rest:briarford open=true mode=sanctuary`.
- dp arithmetic exact @1.645u/dp (79u=48.0, 14u=8.5, 20u=12.2,
  30u=18.2); autosave/manual + Leave/explainer strings present
  in shipped code. Device touch/rotation/look NOT RUN;
  S-12 NOT PASS overall — both as maker stated, not upgraded.

## Audio — PASS substantive, FAIL endpoint wording (above)

- Registry 113 assets = 113 on disk (wav/ogg), 0 mismatch;
  signature pair present; wiring/events/verbs/dispatch present
  in `audio_wiring.gd`/`audio_event_registry.gd`/`main_3d.gd`
  (1 windup + 1 strike site).
- WAVs exact: telegraph 1.050s peak −2.00 RMS −9.52 dBFS,
  strike 0.900s peak −1.50 RMS −14.04, 48kHz mono 16-bit.
  Generator deterministic byte-identical (log 04).
- Real-tree GD test PASS 3/35 (extends maker scratch claim).
  Listening/mix/phone/in-game fight NOT RUN as stated.

## Gate 1A — PASS headless legs; G2/G3/G9/G10 NOT PASS as stated

- GD rerun 5/33 PASS; POI NN recomputed from CSV positions:
  n=15, p90 6.20s, max 6.80s @5.2m/s exact, CSV columns match.
- Registers exact row counts (border 19, POI 15, heatmap 10,
  prop 136, dressing 12, catalog 5, placeholder 20);
  generator rerun byte-identical 8/8.
- Prop matrix: solid 135 + walkable_low 1; approaches blocked
  536, open 4 (2 gates × W/E), blank 4 (walkable-low) — 0
  unblocked solid directions. Dressing solid 42 / soft 187.
  Region catalog 324/194/17/15/4. Placeholder on-main-route
  13, strictly-final 0.
- GAP-BRIDGE-PLAIN / GAP-VISTA-FALLBACK, human/device legs:
  NOT PASS/NOT RUN exactly as maker stated. Gate 1A 0/2.

## Budget — PASS arithmetic/audit; G6 NOT PASS as stated

- Model rerun 18/18 PASS; audit rerun identical: static worst
  914.23 MiB (907.60+4.19+2.44) over ~512 guide → WARN,
  12/15 hard PASS + guide 3/5, hard FAILs shipped_page (36),
  duplicate waste 48.54MiB, runtime_credit_active. Exit 1.
- S2 54+72+37.47=163.47, headroom 348.53; GUIDE_MIB=512 in
  audit/model/GD planner. D27 guide-not-gate applied as claimed.
- G6 NOT PASS, Gate 1A 0/2, Chapter 1 NOT READY, device/ASTC/
  flag-on NOT RUN — unchanged, as maker stated.

## PASS / FAIL / NOT RUN

- Colour metrics/validator: **PASS** (candidate; cell-crimson
  definition caveat). Layers registration/layers/validator:
  **PASS** (composite-definition caveat). Idlefix tear fix:
  **PASS**; `--elyra-final` conformance **FAIL** off-palette
  only (owed remap, as stated).
- UI headless/dp/captures: **PASS**; device/S-12: **NOT RUN /
  NOT PASS** as stated. Audio wiring/cues/tests/determinism:
  **PASS**; "zero endpoints" wording: **FAIL** (minor);
  listening: **NOT RUN**.
- Gate headless registers/matrix/POI: **PASS**; G2/G3/G9/G10
  overall **NOT PASS**, human/device **NOT RUN** as stated.
- Budget model/audit/D27: **PASS**; G6 **NOT PASS** as stated.
- Neonyne look/identity, listening, device/playtest, colour+
  layers merge, integration, asset push: **NOT RUN**.
- Nothing staged/committed/pushed by QC.
