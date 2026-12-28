# 105 — Screen Transitions & Loading Presentation

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: transition presentation (fades/cards/dissolves/loading state). Neighbours: 83 screens, 20 load mechanics, 55 staging, 92 death, 95 sanctuary, 104 failed-load fallback. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = 105 maker; unblock = named evidence in body.

## 0. Verdict
[Proposal] A transition is a promise about state: what ended,
where Elyra is going, and that input will return. Short, honest,
never a hiding place for a stall or a story beat.

## 1. Rules
- Closed set: fade-to-black (scene/chapter), sanctuary-light
  dissolve (fast travel/respawn [Canon] white = sanctuary only),
  chapter card (chapter open only), loading screen (only when a
  real load exceeds ~1 s; never fake-wait a fast load).
- Input locks exactly for the visual lock, no longer; buffered
  input (200 ms law, 25) never leaks across a transition.
- State transaction first, presentation second: save/flags/ledger
  commit before the fade lifts (20/66); skip ≡ watched end-state
  (55). A failed load falls to 104, never a black screen.
- Chapter cards: number + title + one line, no spoilers, no
  lore dump; death return shows cause hint only (92), no
  "you died" spectacle. Tips rotate authored help (33), never
  marketing, never a mechanic not yet taught.
- Budget: fade ≤0.4 s each way [Proposal]; loading screen shows
  progress only if real; audio ducks under, never hard-cuts (14).
- **Lifecycle (104 owns policy):** suspend during a transition
  freezes the fade clock; resume continues from the same frame,
  delta clamped. Process kill mid-transition relaunches at the
  last committed state (pre- or post-transition, never between):
  commit point is recorded before the fade starts, so recovery
  is deterministic. Storage-full on the transition autosave =
  104 message + stay in current area, never a stuck fade.

## 2. Chapter 1 slice
Wake fade-in, Second Bowl meal fade (not a sanctuary — 95:
exactly 1 Ch1 sanctuary, battlefield), death-return sanctuary
dissolve, one chapter card. No fast-travel dissolve in Ch1
(no network, 95); no loading screen expected in Briarford.

## 3. Ticket checklist
Transition table (from→to, type, lock, commit point) · input-
leak + skip-equivalence tests · slow-load + suspend/kill-mid-
transition drills (104) · card/tip text review (13).

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
TN1 commit-before-lift + no buffered-input leak (200 ms) across every transition type in test · TN2 skip ≡ watched end-state; failed/slow load falls to 104, never black screen/fake loading · TN3 suspend/process-kill mid-transition resumes at a committed state (§1). Owner: 105 maker, independent code QC. NOT RUN.
