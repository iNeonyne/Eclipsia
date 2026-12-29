# 119 — Deterministic Fixed-Tick Simulation & Input Replay

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: simulation determinism (fixed tick/seeds/input recording/golden replays). Neighbours: 40 architecture, 27 QA, 57 CI, 115 staggering, 116 event order. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 119 maker; unblock = body evidence.

## 0. Verdict
Thin-file label: decision-record scope with checklist + gates below; expand only when a recorder prototype exists.
[Proposal] Combat and quest logic simulate on a fixed tick
from recorded inputs + seed, so any bug or balance claim
reproduces exactly — headless, in CI, without a player.
Presentation may interpolate; simulation never freelances.

## 1. Rules
- Fixed simulation tick 60 Hz decoupled from render FPS (29):
  accumulator, catch-up clamped to ≤4 ticks/frame (≤66.7 ms sim/frame;
  beyond that slow-motion beats spiral; 200 ms input buffer PB-D8 still
  timestamps in real ms, 42 §7.3); render
  interpolation is visual only and never feeds logic.
- All gameplay randomness from seeded streams per system
  (combat, drops 101, ambient 47): seed in save + replay
  header; wall-clock/OS entropy banned in logic (lint 114).
- Input recording: tick-stamped inputs (joystick, buttons,
  Dual attack, interact — no form-swap input exists while
  Sword/Scythe are paused, D26; a replay header naming one is
  stale/paused-spec, never Ch1 evidence) + build id + seed + start state
  hash; replay drives the same code path as live play.
- Golden replays: curated recordings (Second Bowl chain,
  boss phase 66/33, death→sanctuary 92) asserted by end-
  state hash in CI (57); hash change = intentional change
  reviewed like a golden capture (112), never auto-blessed.
- Scope honesty: physics-engine bodies (60) and staggered
  ambient systems (115) are outside the determinism promise
  unless proven; quest/combat state must not depend on
  their exact rest positions (53 buoyancy rule).
- Failure value: a replay attached to a bug report is the
  reproduction; "cannot reproduce" requires a replay attempt
  first (27).

## 2. Chapter 1 slice
Fixed-tick combat/quest core, recorder in dev build (84),
3 golden replays in CI (wake, first meal, combat pocket).

## 3. Ticket checklist
Tick/accumulator spec · seeded RNG streams · recorder +
format · golden replay set + hash assert · non-determinism
lint (114) · bug-report replay rule (27).

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
DT2's Ch1 leg is the §2 set (wake, first meal, combat pocket); the §1 curated set beyond Ch1 (boss phase, death→sanctuary) is DEFERRED until those scenes exist as recordings. DT1 same inputs+seed = same end hash headless and on device; render FPS does not change outcome · DT2 golden replays green in CI (57), hash change reviewed not auto-blessed · DT3 no unseeded randomness/wall-clock in logic (114 lint). Owner: 119 maker, independent code QC. NOT RUN.

## 5. Worked examples (illustrative; §1/§4 win on conflict)

### 5.1 Same inputs, two render rates (DT1)
Record a combat pocket: tick-stamped inputs (joystick, buttons,
Dual attack, interact) + build id + seed + start-state hash (§1).
Replay headless and on device at differing render FPS; simulation
ticks fixed 60 Hz via accumulator, catch-up clamped to ≤4
ticks/frame (≤66.7 ms sim/frame; beyond that slow-motion, never
spiral), render interpolation visual only. Pass reading: same
end-state hash in both runs. Hash differing with render FPS =
logic reading render/interpolation state = DT1 FAIL. The 200 ms
input buffer (PB-D8) still timestamps in real ms (42 §7.3) —
buffer timing is not quantised to ticks to force a match.

### 5.2 Golden replay hash change (DT2)
CI (57) runs the Ch1 set — wake, first meal, combat pocket (§2;
curated set also names Second Bowl chain, boss phase 66/33,
death→sanctuary 92). A hash change is reviewed like a golden
capture (112): the diff names the intentional change that moved
it, or it is a regression. Auto-blessing the new hash to green
CI is DT2 FAIL even if gameplay "looks the same".

### 5.3 Seeded streams + scope boundary (DT3)
Combat, drops (101) and ambient (47) randomness each draw from
their seeded stream; seed sits in save + replay header.
Wall-clock/OS entropy in logic is banned (lint 114) — a lint hit
is DT3 FAIL, not a style note. Scope honesty (§1): physics-engine
bodies (60) and staggered ambient systems (115) sit outside the
determinism promise unless proven, so quest/combat state must not
depend on their exact rest positions (53 buoyancy rule); a replay
diverging only in ambient rest position is read against that
boundary, a quest/combat divergence is not excused by it.

### 5.4 Bug report with replay (27)
Attach the recording; replay is the reproduction. "Cannot
reproduce" requires a replay attempt first (27) — closing a bug
with no replay attempt, where a recorder build (84) exists, is a
process failure recorded as such, not a DT verdict either way.

## 6. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Render rate changes outcome | End hash differs by FPS/device | Logic reads interpolation/render delta; fixed tick (§1) bypassed | DT1 |
| Catch-up spiral | Hitch → ever-growing sim backlog | Accumulator unclamped past ≤4 ticks/frame | DT1 |
| Unseeded randomness | Replay diverges, lint clean-looking | Wall-clock/OS entropy or unstreamed RNG in logic (114) | DT3 |
| Seed/header missing | Recording cannot be replayed exactly | Seed/build id/start hash not in header (§1) | DT1 |
| Hash auto-blessed | CI green after unexplained hash change | Golden change not reviewed like a capture (112) | DT2 |
| Ambient dependence | Quest/combat state waits on rest position | 60/115 scope boundary (§1, 53) crossed | DT1 |
| Replay path ≠ live path | Replay passes, live play diverges | Recorder drives different code than live play (§1) | DT1 |
| Buffer quantised | Input feel changes to make replays match | 200 ms buffer (PB-D8, 42 §7.3) forced onto ticks | DT1 |

## 7. Evidence template (copy per ticket)

```text
119 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>   Build id: <id>   Recorder build: <dev build (84)>
DT1 replay runs: <recording path; header seed/build/start hash;
  headless end hash vs device end hash; render FPS each run;
  accumulator clamp observed Y/N>
DT2 golden set: <CI run (57) path; wake/first meal/combat pocket
  results; any hash change + reviewed intentional cause (112)>
DT3 lint: <114 lint output path; unseeded/wall-clock hits as measured>
Scope note: <any 60/115 ambient divergence, read vs §1 boundary>
Verdicts: DT1 <PASS|FAIL|NOT RUN> DT2 < > DT3 < >
  (PASS needs both hashes above from the same recording; a
  headless-only match does not close the on-device leg of DT1)
```
