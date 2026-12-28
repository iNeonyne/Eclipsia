# Decision pack — cycle 13 (2026-12-28, for Neonyne)

> **Superseded in part cycle 16:** see `DECISION-PACK-CYCLE15-2026-12-28.md` — scarf kept (D25), Dual daggers decided/Sword+Scythe paused (D26), QC13 PASS suite green, residency still FAIL. Do not re-ask resolved items.

> Prepared, not decided. Nothing here authorises a push, APK send,
> asset/`.import` change, mass repaint, or sprite integration.
> Defaults hold until you pick. Reply by item number, e.g.
> `1A 2A 4-mix 5-approve-direction 6-hold 7-book` (item 3 resolved).
> State: Chapter 1 NOT READY, Gate 1A 0/2, G6 FAIL, strictly-final
> art 0, device/listening/playtest/look NOT RUN. Evidence index:
> `evidence/decisions-cycle13/README.md`.

| # | Decision | Recommendation | Blocks |
|---|---|---|---|
| 1 | ASTC4 compression (D8/Q-10) | A: approve in principle for S1/headroom, gated on device A/B + look (D23: S2 lossless bound already PASS vs 256) | G6, Phase A |
| 2 | Elyra final palette | A: approve placeholder ramps as final direction | D3, Phase C |
| 3 | Ear unit | **RESOLVED D22: none (no ear units)** | — |
| 4 | EF9 + D14 heraldry look | pick keep-blue / extend-ink / mix | Phase C repaint |
| 5 | Elyra A/B/C + halo look (D3) | **rebuild to D22 first** (A/B/C + halo composites non-conforming), re-composite halo, then approve direction / changes / reject | Phase C, SLICE-01 |
| 6 | `bcce1f9` execution-risk push (D10) | B: hold until rebase plan + frozen rerun (QC12 done) | history hygiene |
| 7 | Device session (Phase E) | A: book POCO session, checklist below | G7/G8, D5/D6, ASTC A/B |

> **D22 UPDATE (Neonyne, 2026-12-28, after pack prepared):** Elyra
> short BLUE SPINE core on the upper back, 3 segments (no chest core); NO ear units (ear choice resolved none); purple inside lining only (purple scarf now out on a literal reading — scarf ambiguity flagged, replacement not invented); dress gold minimal; no centre panel; blue allowed per D21. Item 3 ear is **resolved none** — do not re-ask.
> Item 5 current A/B/C are **non-conforming** (chest core / ear disc /
> purple scarf) and need rebuild before a final look approval.
> Item 2 palette exact ramps still pending, purple now lining-only.
> ⚠ Scarf clarification owed (see D22). Sections below are the
> as-prepared pack; this banner + LEDGER D22 win on conflict.
>
> **CYCLE-14 SYNC (2026-12-28):** item 1 numbers updated to D23
> (budget **256 MiB max-safe**, masters **512×768 in 256×384 cell**;
> §1 below supersedes the as-prepared 80/64 arithmetic). Cycle-13
> state: full suite **green headless 634/44,640/0** (maker, QC owed,
> moving tree; `evidence/suite-cycle13/`), **QC12 PASS as-stated**
> (`evidence/qc-cycle12/`), Elyra **halo H0–H4 candidates A/B/C**
> (maker PASS, look NOT RUN, composites D22-non-conforming;
> `evidence/elyra-halo-cycle13/`). Gate 1A still 0/2, G6 FAIL,
> G5/G11 NOT PASS; nothing here is decided by the sync.

---

## 1. ASTC4 — approve ASTC 4×4 for cast/Elyra/enemy/boss? (D8/Q-10)

- **Why (D23 numbers, cycle-14 sync):** budget is now **256 MiB
  max-safe** (was 80 hard/64 target), masters **512×768 authored in
  a 256×384 runtime cell, never resident at 512** (resident masters
  ⇒ S2 541.47 FAIL). Residency 914.23 MiB vs 256, audit **15/20
  FAIL** cycle 13, G6 FAIL. Bounds (arithmetic, not proof): S1 town
  274.47 / combat 358.47 **FAIL**, S1 boss 184.47 PASS, **S2
  per-state caps 163.47 PASS lossless** (92.53 headroom; split pages
  + flag flip + frozen rerun owed, credit inactive), S2 ASTC4 40.87,
  mixed 56.59, S0 ASTC4 228.56 PASS arithmetic. So ASTC is **no
  longer arithmetic-required for S2**; it is still the lever for
  S1 town/combat headroom if streaming lags, plus device/look legs.
  Planner/adapter wired default-off (QC12 PASS flag-off); audit
  credit stays inactive until split pages + flag flip + frozen proof.
  ETC2-primary and ASTC6/8-cast rejected by the model. Evidence:
  `evidence/residency-cycle{10,11,12}/`, `evidence/budget-cycle13/`,
  `evidence/qc-cycle12/`.
- **A (recommended): approve in principle** — overturns the
  uncompressed-pixel rule for cast classes only, as S1/headroom
  insurance; actual `.import` flips + allowlist + flag flip happen
  in one integrator change **after** POCO A/B (item 7) + look check
  on ASTC'd sprites. Streaming/dedupe is needed either way.
- **B: reject ASTC** — S2 lossless path (163.47 vs 256) must then
  carry G6 alone: per-state split + dedupe + frozen proof, no
  headroom lever for S1; Phase A stays FAIL until that lands.
- **C: defer** — default holds: lossless, no flips, G6 FAIL.
- Approval A does **not** authorise pushing assets/`.import` files;
  that stays a separate per-push go (D10).

## 2. Elyra final palette

- **State:** A/B/C share identical placeholder ramps (43–45 colours,
  ≤64; purple 6.65–7.71% <15%; blue core 116–134px; dress gold −63%).
  Palette file is explicitly PLACEHOLDER, not final:
  `evidence/elyra-pixel-bc-cycle11/palette-placeholder.{json,txt}`,
  sheet `palette_placeholder_sheet.png`. D19 direction (true black,
  white hair/crystals, crimson eyes, sparse antique gold) approved;
  exact ramps pending.
- **A: approve these ramps as the final palette direction** — hand
  pass authors to them; minor value tweaks allowed, hue shifts not.
- **B: approve with changes** — name them (e.g. purple deeper, gold
  warmer, skin cooler, core blue brighter/dimmer).
- **C: reject / new palette exploration** — A/B/C re-quantized after.
- Blocks: hand-authored final, CAST8-03 damage tiers, cast palette
  consistency. Look at `preview_ABC_dark_2x.png` (item 5) first.

## 3. Ear unit — RESOLVED D22: none (no ear units)

- **State (cycle-14 sync): resolved — do not re-ask.** D22: NO ear
  units; disc/fin options below are as-prepared history only.
  Current candidates' gold disc is non-conforming, removed in rebuild.
- As-prepared state was: pending since D21. A/B/C keep the source gold disc as
  placeholder only; earlier gold disc+fin candidate is one option,
  not a lock. No final ear hardware authored until you pick.
- **Options:** `disc` (round gold ear disc, as in A/B/C now) /
  `fin` (fin/blade unit) / `none` (clean head, android cue carried
  by seams/ring irises/blue core).
- No studio recommendation — identity call. Pick rides with item 5;
  changing later re-authors head area in every direction/pose.

## 4. EF9 + D14 heraldry look

- **State:** capture PASS cycle 10 (56/56 shots 1280×720, 6/6 contact
  sheets, `evidence/ef9-recapture-cycle10/`); look NOT RUN.
  D14 ink-black/red/gold was applied to panel/banner-token assets,
  but plaza banners + most UI panels still read blue in shots
  (in-scene banners use the not-recoloured texture; blue is allowed
  per D21 — this is a look choice, not a violation).
- **Start here:** `sheet_town_telegraph_ui.png`, then
  `sheet_elyra_8dir.png`, `sheet_enemies.png`, `sheet_npc_named.png`.
- **Options:** `keep-blue` (blue town/UI as-is, D14 only where
  applied) / `extend-ink` (repaint plaza banners + UI to ink/red/
  gold) / `mix` (say which surfaces go ink, which stay blue).
- Also verdict the whole EF9 pack: Elyra-in-town scale/fit, telegraph
  readability, NPC/enemy lineup. No mass repaint/rescale until this.

## 5. Elyra A/B/C look (D3)

- **State:** A regal (cycle 10, QC metrics PASS), B ready + C gentle
  (cycle 11, maker PASS, QC-11 metrics PASS; B feet-centre WARN).
  All 256×384, 12 white crystals, blue core, reduced dress gold,
  black hems. None final/integrated; generated-source cleanup, not
  hand-authored final. Earlier B master (no blue core) to
  reconcile/retire at this verdict. Known deltas: B arms lower than
  spec, C hand-to-scarf vs hands-clasped, crystal orbit not yet
  pose-tightened (layer reposition in hand pass).
  Evidence: `evidence/elyra-pixel-candidate-cycle10/`,
  `evidence/elyra-pixel-bc-cycle11/` (`preview_ABC_dark_2x.png`).
- **Cycle-13 halo candidates:** H0–H4 layers + composites for A/B/C
  (maker conformance + validator PASS, B feet WARN; one crack
  pattern, H3 right-lower segment missing; 8-dir turnaround spec
  only, no turnaround art) — `evidence/elyra-halo-cycle13/`
  (`contact_sheet_halo_ABC_H0-H4_dark_1x.png`). Composites inherit
  the D22-non-conforming bodies, so halo look verdict rides the
  rebuild: rebuild bodies (spine core/no ear/purple lining only),
  re-composite H0–H4, then verdict pattern + poses together.
- **Options:** `approve-direction` (A/B/C as context idles per D20;
  hand-author final to this look + items 2/3 picks) /
  `approve-with-changes` (list per pose) / `reject` (new candidates).
- Approval does not integrate anything; integration + asset push
  remain separate goes.

## 6. `bcce1f9` execution-risk push (D10)

- **State:** local commit `bcce1f9` "Studio cycles 2-8" — 173 files,
  +26,560/−1,070, **zero asset files** (no png/webp/glb/apk/.import),
  parent `6dff073`. `origin/main` is now 12 Playbook commits ahead
  of `6dff073`, so `bcce1f9` is **diverged**: it cannot fast-forward;
  pushing needs a rebase/merge onto current origin first, with
  conflict risk in studio docs both sides touched. Working tree also
  carries cycles 9–13 uncommitted on top. It has been held for
  execution-risk go-ahead; do not push without it.
- **A: approve push path** — studio rebases `bcce1f9` onto
  `origin/main`, resolves conflicts, reruns finder/validator/gitleaks
  + targeted suite, shows you the resulting diffstat, then pushes
  only on your final go. No assets, no force-push.
- **B (recommended): hold** — cycle-12 QC is now done (QC12 PASS
  as-stated) and the suite is green headless cycle 13, but the
  frozen rerun is still owed; fold cycles 2–13 into one reviewed
  push instead of pushing a stale base now.
- **C: abandon the commit** — keep working tree only (history of
  cycles 2–8 stays uncommitted; risk if tree is lost).
- Any option: `.github/workflows/` change stays local-only
  (OAuth scope), assets/APK never included without separate go.

## 7. Device session — book a POCO session? (Phase E)

- **State:** everything device NOT RUN: install/smoke, FPS/thermal/
  touch, listening, ASTC A/B, camera pitch D5, renderer D6, phone
  readability (telegraphs, Signature ring, Elyra at phone size).
  Local debug APK built (139.2 MiB cycle 9, not sent); adb was
  blocked, no device run yet. Q-13 lower-tier BLOCKED — claim stays
  POCO-class-only until hardware exists.
- **A (recommended): book it** — you provide/confirm POCO-class
  device + USB/adb access window; studio prepares a fresh APK from
  an identified tree (build ≠ send; install on your device only)
  and runs: install/smoke, route walk, sustained FPS/thermal soak
  with full reporting format, touch/safe-area both rotations,
  ASTC-vs-lossless A/B (needs item 1A), D5/D6 A/Bs, listening check
  with you. Your verdicts recorded in LEDGER.
- **B: defer** — headless work continues; G7/G8/G1A-P and ASTC gate
  stay NOT RUN, Phase E exit unmet.
- Tell us: device model, Android version, and when it's available.
