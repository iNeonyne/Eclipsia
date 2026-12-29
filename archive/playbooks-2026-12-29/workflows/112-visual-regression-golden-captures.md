# 112 — Visual Regression & Golden Captures

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: golden screenshot contract (captures/diff/re-baseline). Neighbours: 27 QA, 52 renderer, 58 QC, 39 gates. Real renderer only; never mock/PIL captures. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 112 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Goldens catch silent visual breakage between
cycles. They prove "unchanged", never "good" — look verdict
stays Neonyne's, art has no independent QC gate [Canon].

## 1. Rules
- Golden set: fixed camera/state captures (Briarford plaza,
  street, shrine, ford, combat pocket, HUD, dialogue) from the
  real Blazium renderer at locked iso camera; deterministic
  seed/time/state, recorded with renderer + settings (52).
- Diff [Proposal thresholds, calibrate on first seeded-change
  drill and record]: a pixel counts changed if any channel
  differs by >8/255; capture FAILs review if changed pixels
  >0.1% of frame outside region masks for animated elements
  (water, particles — never Elyra/Dual-dagger layer/HUD, whose
  regression is the point); deterministic recapture of an
  unchanged build must diff exactly 0. Failure = reviewable
  side-by-side, not auto-fail of taste.
- Re-baseline only by non-maker checker with reason logged
  (39: never edit goldens to pass); intentional art change
  updates goldens in the same ticket, old set kept in history.
- Headless-blank or wrong-renderer captures are invalid proof.
  Current renderer is `gl_compatibility` (PB-D6 lock — 52 cannot
  change it; no flip/fallback tier). Only a formal PB-D6 lock
  change by Neonyne/coordinator would start a new separate
  golden set, never mixed with this one.
- Suite stays small (20–50 from real failures, 39); escaped
  visual bugs become permanent goldens.
- **Identity goldens (LEDGER D24–D26):** idle captures must show
  **0 floating crystals** and no dagger layer; combat captures
  show exactly the short Dual pure-crystal daggers on their
  separate layer; Elyra identity per D25 (no ear units, no
  chest/side core, blue segmented spine core back-only, purple
  scarf + inside lining <15%). A golden baking in floating
  shards, Sword/Scythe, ear units, or a chest core is
  non-conforming — re-baseline is a defect fix with reason
  logged, never a silent refresh. Goldens prove unchanged,
  not look-approved (Neonyne verdict, PB-D14). MC state
  (cycle 20, CURRENT wins): Elyra 8-dir idle/walk/attack/hurt +
  portraits/Dual are validator-PASS **candidates**, look NOT RUN,
  not integrated, strictly-final art 0 — goldens of her are
  candidate-regression evidence only, labelled candidate +
  derived/procedural where applicable, and must be re-baselined
  (non-maker, reason logged) on look verdict/integration, never
  cited as MC-ready/final.

## 2. Chapter 1 slice
Seven Briarford goldens above; run per integrator cycle.

## 3. Ticket checklist
Capture harness + state fixtures · threshold/mask tuning ·
re-baseline log · renderer tagging · failure-report format.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
VR1 deterministic recapture diff = 0 changed px on unchanged
build; seeded change sized to exceed the §1 threshold (e.g.
recolour/remove one sprite-sized region) detected — a change
smaller than the threshold is by construction not this gate ·
VR2 re-baseline only by non-maker checker with logged reason;
renderer sets separate (`gl_compatibility` current) · VR3 Ch1 suite = the seven goldens above (grows toward 20–50
only from escaped failures, §1 — 20–50 is not a Ch1 gate),
full run ≤600 s (57 visual-stage budget) with
per-capture time logged. Owner: 112 maker, checker ≠ maker.
NOT RUN.

## 5. Worked examples [Proposal — NOT RUN]
### 5.1 Deterministic recapture (VR1)
Recapture the seven Ch1 goldens (§2) on an unchanged build,
same seed/time/state, renderer and settings recorded (§1).
Pass reading: diff exactly 0 changed px per capture. Any
non-zero diff is nondeterminism to fix (state, animation
phase, unmasked animated element), never a threshold to widen
until it passes.
### 5.2 Seeded change (VR1)
Seed a change sized to exceed the §1 threshold (e.g.
recolour/remove one sprite-sized region in the plaza golden),
recapture, and read the side-by-side report: changed-pixel
share outside masks, mask regions applied, renderer tag.
Pass reading: the seeded region is flagged for review; Elyra/
Dual-dagger layer/HUD are never masked away (§1). A sub-threshold seed
proves nothing either way (§4).
### 5.3 Re-baseline drill (VR2)
Land an intentional art change in its ticket; a checker who
is not the maker re-baselines with the reason logged, old set
kept in history (§1). Maker re-baselining their own change,
or editing goldens to turn a FAIL green, is VR2 FAIL (39).
A `gl_compatibility` set is never mixed with any other
renderer set (PB-D6, §1).

## 6. Failure modes
| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Nondeterministic capture | Unchanged build diffs non-zero | Seed/time/state or animation phase not fixed; mask missing | VR1 |
| Mask hides the regression | Elyra/Dual-layer/HUD change passes | Mask over a never-mask element (§1) | VR1 |
| Mock/headless proof | Blank or PIL capture filed as golden | Not the real Blazium renderer (§1) | VR1 |
| Self re-baseline | Maker updates goldens to pass | Checker = maker; reason not logged (39) | VR2 |
| Mixed renderer sets | Goldens from two renderers compared | Renderer tag ignored; PB-D6 set separation broken | VR2 |
| Suite bloat / slow run | Run exceeds the §4 budget | Goldens added without an escaped failure behind them | VR3 |
| "Unchanged" read as "good" | Golden PASS cited as art approval | §0: look verdict stays Neonyne's | VR3 |

## 7. Evidence template (copy per ticket)
```text
112 evidence — <ticket> — <date> — maker: <name> — checker: <name, not maker>
Tree/commit: <hash>  Renderer/settings: <gl_compatibility, settings (52)>
  Capture set: <seven Ch1 goldens (§2) / grown set with escaped-failure refs>
VR1 recapture: <per-capture changed px on unchanged build; seeded-change
  report path + side-by-side; masks applied>
VR2 re-baseline: <who, reason, ticket; old set history ref; renderer sets separate Y/N>
VR3 suite run: <capture count, total + per-capture time vs §4 budget>
Verdicts: VR1 <PASS|FAIL|NOT RUN> VR2 < > VR3 < >
  (NOT RUN until the captures above exist from the real renderer;
  headless-blank/mock captures close nothing)
```
