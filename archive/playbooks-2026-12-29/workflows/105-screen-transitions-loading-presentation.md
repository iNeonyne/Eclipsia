# 105 — Screen Transitions & Loading Presentation

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: transition presentation (fades/cards/dissolves/loading state). Neighbours: 83 screens, 20 load mechanics, 55 staging, 92 death, 95 sanctuary, 104 failed-load fallback. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 105 maker; unblock = body evidence.

## 0. Verdict
[Proposal] A transition is a promise about state: what ended,
where Elyra is going, and that input will return. Short, honest,
never a hiding place for a stall or a story beat.

## 1. Rules
- Closed set: fade-to-black (scene/chapter), sanctuary-light
  dissolve (respawn, and fast travel only once a sanctuary network
  exists — none in Ch1, §2 [Canon] white = sanctuary only),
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
- **No borders (LEDGER D28):** open-world traversal is proximity
  streaming (20), never a transition/loading gate — walking around
  a sealed gate or into a later region early shows no loading
  screen, chapter card, or "locked region" presentation; early
  arrival is exploration (quest beats refuse, 66). A transition
  must never be added to make a soft gate feel like a border.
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

## 5. Worked examples [Proposal — NOT RUN]
### 5.1 Wake fade-in + chapter card (TN1/TN2)
Open Ch1: chapter card (number + title + one line, §1), then
wake fade-in at the battlefield sanctuary (95). Pass reading:
state committed before the fade lifts (§1), input locked
exactly for the visual lock, no buffered input from before
the transition fires after it (200 ms law, 25). Skipping the
card/fade lands in the identical end-state (55).
### 5.2 Death-return dissolve (TN1)
Die in Briarford; return is the sanctuary-light dissolve to
the battlefield sanctuary (§2), cause hint only (92), white =
sanctuary only [Canon]. Pass reading: respawn state/ledger
committed before the dissolve lifts (20/66); the Second Bowl
meal fade is a plain fade, never dressed as a sanctuary
dissolve (§2, 95). No fast-travel dissolve exists in Ch1.
### 5.3 Slow/failed load + lifecycle (TN2/TN3)
Force a load past the §1 loading-screen threshold and a
failed load: loading presentation shows real progress only,
failure falls to 104, never a black screen or fake wait.
Suspend mid-fade and resume: same frame, delta clamped.
Kill the process mid-transition and relaunch: last committed
state (pre- or post-transition, never between, §1).

## 6. Failure modes
| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Input leak | Pre-transition input fires after fade | Buffer not cleared at transition (25) | TN1 |
| Presentation before commit | Fade lifts on unsaved/unflagged state | Commit point after presentation (20/66) | TN1 |
| Skip diverges | Skipped end-state ≠ watched end-state | Skip path skips state, not just visuals (55) | TN2 |
| Fake loading / black screen | Wait shown for a fast load; failed load hangs | §1 threshold ignored; 104 fallback not wired | TN2 |
| Sanctuary language leak | Meal/fast-travel fade uses sanctuary dissolve | Closed set (§1) / Ch1 slice (§2) breached; white ≠ sanctuary | TN1 |
| Kill lands between states | Relaunch in neither committed state | Commit point not recorded before fade (§1) | TN3 |
| Suspend jump | Fade clock leaps on resume | Delta not clamped (104 policy) | TN3 |

## 7. Evidence template (copy per ticket)
```text
105 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>  Device/build: <device, dev build id>
  Transition table: <from→to, type, lock, commit point (§3)>
TN1 commit/input: <per transition type: commit-before-lift log;
  buffered-input leak test result>
TN2 skip/load: <skip vs watched end-state comparison; slow-load and
  failed-load (104) drill logs; no fake-wait/black-screen Y/N>
TN3 lifecycle: <suspend/resume mid-transition; process-kill relaunch
  state; storage-full autosave behaviour (104)>
Verdicts: TN1 <PASS|FAIL|NOT RUN> TN2 < > TN3 < >
  (NOT RUN until the drills above are run and logged;
  editor-only fades do not close TN3)
```
