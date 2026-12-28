# 112 — Visual Regression & Golden Captures

> Locks: BOUNDARIES D1–D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: golden screenshot contract (captures/diff/re-baseline). Neighbours: 27 QA, 52 renderer, 58 QC, 39 gates. Real renderer only; never mock/PIL captures. Precedence/tool status: BOUNDARIES.

## 0. Verdict
[Proposal] Goldens catch silent visual breakage between
cycles. They prove "unchanged", never "good" — look verdict
stays Neonyne's, art has no independent QC gate [Canon].

## 1. Rules
- Golden set: fixed camera/state captures (Briarford plaza,
  street, shrine, ford, combat pocket, HUD, dialogue) from the
  real Blazium renderer at locked iso camera; deterministic
  seed/time/state, recorded with renderer + settings (52).
- Diff: pixel-diff with threshold + region masks for animated
  elements (water, shards, particles); failure = reviewable
  side-by-side, not auto-fail of taste.
- Re-baseline only by non-maker checker with reason logged
  (39: never edit goldens to pass); intentional art change
  updates goldens in the same ticket, old set kept in history.
- Headless-blank or wrong-renderer captures are invalid proof.
  Current renderer is `gl_compatibility` (lock); if 52 ever
  changes it, goldens are a new separate set, never mixed.
- Suite stays small (20–50 from real failures, 39); escaped
  visual bugs become permanent goldens.

## 2. Chapter 1 slice
Seven Briarford goldens above; run per integrator cycle.

## 3. Ticket checklist
Capture harness + state fixtures · threshold/mask tuning ·
re-baseline log · renderer tagging · failure-report format.

## 4. Gates (NOT RUN)
VR1 deterministic recapture diff = 0 on unchanged build; seeded change detected · VR2 re-baseline only by non-maker checker with logged reason; renderer sets separate (`gl_compatibility` current) · VR3 suite 20–50 goldens, runtime inside CI budget (57). Owner: 112 maker, checker ≠ maker. NOT RUN.
