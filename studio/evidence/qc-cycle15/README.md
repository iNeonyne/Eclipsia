# Independent QC — cycle15 Elyra weapon/idle/walk/validator — 2026-12-28

QC wrote no production/test/art code (only this evidence dir;
extractor rerun wrote to `/tmp/qc-cycle15-extract`). No
git/commit/push, `workflows/` untouched. Hashes before/after
(logs 00/05): all 502 files identical (both validators + tests,
weapon-dual/idle8/walk/validator evidence, 3 locked refs) —
tree did not move under QC for these paths. Maker claims:
`elyra-final-cycle15/{weapon-dual,idle8,walk,validator}`.
Metrics/conformance only — no independent art-QC gate;
Neonyne look verdict remains the art gate (NOT RUN).

## Verdict: QC FAIL (claims as stated)

Most metrics reproduce **exactly**, and the validator lane
passes. QC fails the cycle as stated for one major idle
defect plus three README metric misstatements:

1. **Idle tear (major):** 18/36 idle masters (poses A/C,
   frames f1–f3, all grounded dirs s/n/w) split into a
   detached component of 18,051–40,600 px (4-connected,
   alpha>128) — the row-shift bob skips target rows, leaving
   fully empty rows inside the bbox (e.g. A/s/f1 rows 341,
   427; A/s/f2 rows 318/361/405/448). This FAILs the
   `--elyra-final` detached-idle gate (>=200px; sampled
   A/s/f1: `detached component 40600px in idle`, log 03).
   It is body/scarf, not a crystal — but the figure is
   visibly torn and the gate rightly rejects it. Maker ran
   the validator only on A/s/f0 (untorn); plain-tier
   validator PASSes all 36 because it has no detached check.
2. Weapon README: merged single-component frame is
   **f07_hit3_cross_windup** (5,030px), not the cross-finisher
   f09 (2 components 2,529/2,255) as stated.
3. Weapon README: "figure ≈625px tall in attack frames" —
   bbox heights are 626 (f00/f10 ready/recover), 547 (hit1),
   571 (hit2), 473 (hit3/4). Only ready/recover ≈625.
4. Idle README: cell colours **101–113**, not 103–113.

## Reruns

| Check | Result | Log |
|---|---|---|
| Metrics recompute (`check_cycle15_metrics.py`, 68 checks) | 64 PASS, **4 FAIL** (items 1–4 above), exit 1 | 01 |
| Validator tests studio + game | PASS 26 + 26, exit 0 | 02 |
| Weapon composites studio master+cell | VERDICT PASS 11+11, WARNs; normalised stdout verbatim vs manifest | 03 |
| Weapon composites game master | VERDICT PASS 11 (fewer WARNs: feet-centre threshold differs) | 03 |
| Idle claimed cell A/s/f0 | PASS w/ WARN body 365px, bbox bottom 375 — exact as claimed | 03 |
| Idle all 36 cells + 36 masters (plain tier) | VERDICT PASS, all WARN (height/feet), f3=f1 duplicates WARN | 03 |
| Walk all 32 masters + 32 runtime (maker NOT RUN) | VERDICT PASS, 26 WARN + 6 PASS per size | 03 |
| `--elyra-final` sources + remapped, studio+game | FAIL no alpha, exit 1 — exactly as claimed | 03 |
| Cross-lane `--elyra-final` samples idle/walk/weapon | **FAIL** off-palette (below) | 03 |
| CLI probes | wrong tier / no palette exit 2; runtime cell rejected FAIL exit 1 | 03 |
| Extractor rerun to /tmp | 8/8 outputs byte-identical | 04 |

## Weapon-dual — metrics PASS, README FAIL (2 items)

- Manifest exact for all 83 PNGs (size/sha256/opaque>16/
  colours_rgba/bbox-exclusive/padding); disk set = manifest
  set. Counts: attack 11+11, preview-with-trail 11,
  weapon-layer 22, trail 6 (hit frames only), daggers
  10+10 (g0/g1-standard/g1-c0/g1-c2/g2 per hand; "c1" is the
  unnamed standard), pair 1, contact 1.
- Weapon-layer checks exact per frame: 2 components (1 at
  f07), 0 purple, 0 gold/metal (maker thresholds), bright
  white 1,005–1,311px. Semi-transparent 0; weapon layer is a
  pixel-exact subset of each composite; no-trail previews
  equal composites, trail previews differ only inside the
  trail layer. Feet bbox bottoms 733–738 vs baseline 736.
- Plain validator PASS as claimed (body-height/feet-centre
  WARNs on hit frames). `--elyra-final` FAIL: 39,265 colours
  >128 cap, 74,439 off-palette px — weapon art is not on the
  shared palette (candidate, not claimed final).

## Idle8 — metrics PASS, conformance FAIL (tear)

- Manifest exact for all 36 entries (master/cell
  opaque/colours/semi/bbox-inclusive, layer px); 219 PNG =
  36 master + 144 layers + 36 cell + 3 contact. Layers
  recomposite pixel-exact (body→scarf→core→halo); master
  colours =128 and subset of source palette; cell colours
  subset of master palette, binary alpha.
- Grounded s/n/w only; owed se/e/ne/nw/sw absent, no mirror
  fakes. Halo 761/1,222/1,321px by dir; core only in n
  (1,342–1,343px; s/w 0). Shard removal reimplemented:
  s 5,478 / n 5,567 / w 5,440 px (~5.2–5.6k as claimed).
- **Tear:** see verdict item 1. B pose and all f0 frames are
  untorn (largest detached <=60px). Fix owed by maker lane
  (row-shift must not skip rows); QC wrote no fix.
- `--elyra-final` samples FAIL off-palette 88/72/94 colours
  (s/n/w source palettes, 55–70k px) — shared-palette remap
  still owed, as validator lane stated.

## Walk — metrics PASS (candidate artefacts as stated, one understated)

- `metrics.json` exact: ref sha/bbox/removed
  (S 11,107 / N 9,066 / W 6,959, 8-connected non-black;
  W extra shard-tip erase = 423px), all 32 frame_stats
  (bbox-inclusive/opaque/components/largest-detached/
  colours=127), layers recomposite pixel-exact
  (skirt→body→scarf), runtime binary alpha + palette subset,
  E = pixel-exact mirror of W (frames/layers/runtime).
  163 PNG + 4 GIF (8f, 256x384, 120ms). Diagonals absent.
- Plain validator (maker NOT RUN): PASS all masters/runtime
  with WARNs. `--elyra-final` samples FAIL off-palette only
  (88/72/94 colours) — no detached/purple/blue fails sampled.
- Detached chunks in N are skirt/scarf, not crystals (layer
  overlap: f3 4,059px skirt; f6 7,677px skirt+scarf; f7
  7,353px skirt+scarf). REPORT's "scarf tail can separate by
  a few px" understates f6/f7 — a whole skirt/scarf panel
  detaches. Candidate artefact for look verdict.
- Hand-authored final FAIL / diagonals NOT RUN / integration
  NOT RUN — exactly as maker stated; QC does not upgrade.

## Validator + shared palette — PASS

- Palette exact: 128 colours identical across
  json/hex/gpl/swatch, black reserved; identity colours
  purple15/blue3/navy5/white10/red11. Source metrics exact
  (sha/size/128 colours/identity px/bboxes-exclusive);
  union 370, intersection 4, pooled 335,002px/369 colours.
  Remaps pixel-exact nearest-palette; colours used 59/68/51,
  mean distance 3.237/2.648/3.851, max <=9.27, off-palette
  source 88/72/94 → remap 0. Purple/blue/red px preserved
  exactly (white shifts: back 12,834→13,800, side
  13,882→13,153 — not claimed preserved).
- Extractor deterministic: rerun byte-identical 8/8 (log 04).
- Tests 26+26 PASS incl. `ElyraFinalCycle15Test` 8+6.
  Cycle-15 helper functions identical studio/game
  (`load_palette`/`has_ear_token`/`direction_of`/
  `detached_stats`/`elyra_final_fails`).
- Observations (non-blocking): studio blue def
  (`R<=G+10`) vs game (`G>R`) diverge on e.g. (105,100,160),
  but palette blue set and source blue px (0/2,108/0) are
  identical under both — no current effect. `direction_of`
  maps "side"→e (locked side ref faces west; blue gate is
  same for e/w, completeness could miscount). Weapon frames
  carry no direction token, so blue placement is skipped
  under `--elyra-final` (off-palette still FAILs them).
  Ear/detached gates are filename/component based — limits
  as maker stated; look remains Neonyne's.

## PASS / FAIL / NOT RUN

- Weapon metrics + plain validator: **PASS**; weapon README
  merged-frame + figure-height claims: **FAIL**.
- Idle metrics/counts/locks: **PASS**; idle cell-colour range
  claim: **FAIL** (101–113); idle detached/tear conformance:
  **FAIL** (18/36 frames).
- Walk metrics/GIF/mirror + plain validator extension:
  **PASS**; N detached-panel artefact understated in REPORT.
- Validator code/tests/palette/extractor: **PASS**.
- `--elyra-final` conformance of idle/walk/weapon candidates:
  **FAIL** (off shared palette; weapon also >128 colours;
  idle A/C f1–f3 also detached tear). Candidates only —
  remap/re-author owed; nothing here is final/integrated.
- Neonyne look/identity verdict, device/playtest/listening,
  Blazium integration, 5 owed idle dirs, walk diagonals,
  hand-authored poses/animation, Sword/Scythe, asset push:
  **NOT RUN**.
- Nothing staged/committed/pushed by QC.
