# 112 — Visual Regression & Golden Captures

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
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
  (water, particles — never Elyra/shards/HUD, whose regression
  is the point); deterministic recapture of an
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
