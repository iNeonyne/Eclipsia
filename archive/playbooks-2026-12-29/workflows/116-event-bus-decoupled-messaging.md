# 116 — Event Bus & Decoupled Messaging

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: cross-system event catalogue/ordering/lifecycle. Neighbours: 40 architecture, 66 flags, 07 combat, 16 UI, 14 audio. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 116 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Systems talk through one typed event catalogue,
not spaghetti signals. Direct calls stay inside a system;
anything crossing combat/quest/UI/audio/save is an event
with a named owner, payload, and ordering rule.

## 1. Rules
- Closed catalogue: every event listed with producer,
  consumers, payload schema (114 lint); unlisted event =
  build error, not a runtime surprise. No stringly-typed
  free-for-all; constants/enums only (40).
- Ordering contract per event class: immediate (combat
  feedback 106, audio cue 14) vs queued end-of-tick (quest
  flags 66, save dirty, objective updates 98). Queued events
  flush in catalogue order, once — no re-entrant cascades;
  an event raised during flush waits for next flush.
- Lifecycle: subscribe on enter-tree, unsubscribe on exit;
  freed-node delivery is a defect (104 fault log), never
  silently swallowed. Double-subscribe guarded by token.
- Events carry facts, not commands: "enemy_died(id, cause)"
  not "give_rewards()"; consumers decide (101 drops, 92
  death hints). No consumer mutates producer state.
- Determinism: queued flush order is part of replay state
  (119); immediate events in combat must be reproducible
  from inputs + seed, never from wall-clock.
- Decision facts, not gates: D28 soft gating is catalogued as facts
  (`sealed_by_story` refusal, early arrival, band applied) for quest/UI
  consumers to decide on — no border-hit, wall-ring, or story-flag
  load-gate event may enter the catalogue. D24/D26: weapon-layer
  shown in combat / hidden in idle (Dual daggers only, 0 idle
  crystals) is a fact; no shard-orbit, form-switch, Sword or Scythe
  event while paused, and no seal event in white (white =
  Elyra/sanctuary/Dual daggers, PB-D5). D27: residency
  over guide is a WARN fact, never a hard-cap failure command.
- Debug: dev-build event trace (84) with filter per class;
  trace off in release, zero allocation when off (118).

## 2. Chapter 1 slice
Catalogue for Second Bowl chain (dialogue/quest/HUD/audio/
save), flush-order test, freed-node drill.

## 3. Ticket checklist
Event catalogue + schemas · ordering classes · lifecycle
guard · cascade test · trace tool · lint rule (114).

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
EB1 catalogue complete: unlisted/stringly event fails lint (114) · EB2 flush order stable, no cascade/re-entrancy, no freed-node/double delivery in drill · EB3 replay-identical event stream (119); trace zero-alloc when off (118). Owner: 116 maker, independent code QC. NOT RUN.

## 5. Worked example — Second Bowl chain [Proposal]

Illustrative walk of the §2 slice through §1; event names below
are [Proposal] catalogue entries to be ratified in the closed
catalogue (114 lint), not new canon:

| Step | Event (fact, not command) | Ordering / consumer truth |
|---|---|---|
| Dialogue advances | quest/dialogue fact with named producer + payload schema | queued end-of-tick; quest flags (66) update once, in catalogue order |
| Objective changes | objective-update fact (98) | queued; HUD (16) reads the fact, never mutates quest state |
| Audio cue fires | cue fact for 14 | immediate class only where §1 allows it; reproducible from inputs + seed, never wall-clock (119) |
| Save marked dirty | save-dirty fact | queued end-of-tick; an event raised during flush waits for the next flush — no re-entrant cascade |
| Enemy dies in the same scene | `enemy_died(id, cause)` (§1 example) | consumers decide: 101 drops, 92 death hints; producer state is not mutated by consumers |
| Sealed gate tried early | `sealed_by_story` refusal fact (D28) | queued; quest/UI consumers refuse/explain — traversal itself was never blocked, no border event exists |

Pass reading: every crossing of combat/quest/UI/audio/save is
a catalogued fact with an owner, payload and ordering class;
direct calls remain inside their own system (40).

## 6. Failure modes & recovery

- **Unlisted / stringly-typed event:** a producer emits a name
  absent from the catalogue or a free-form string → EB1 defect;
  lint (114) fails the build, constants/enums only (40).
- **Cascade / re-entrancy:** a consumer raises a queued event
  that flushes inside the current flush, or flush order varies
  run to run → EB2 defect; it waits for the next flush, once,
  in catalogue order (§1).
- **Freed-node / double delivery:** delivery to a freed node, or
  double-subscribe delivering twice → EB2 defect logged via
  104, never silently swallowed; subscribe on enter-tree,
  unsubscribe on exit, token guards double-subscribe.
- **Command-shaped event:** `give_rewards()`-style payloads or a
  consumer mutating producer state → §1 defect; restate as a
  fact (`enemy_died(id, cause)`) and let consumers decide.
- **Wall-clock nondeterminism:** immediate combat events depend
  on timing rather than inputs + seed → EB3 defect; queued
  flush order is replay state (119).
- **Gate-shaped event:** a border/story-load-gate event, a paused
  Sword/Scythe/form-switch event, or a hard-RAM-cap failure command
  enters the catalogue → D24–D28 defect; restate as the §1 facts or cut.
- **Trace cost in release:** dev event trace (84) allocates or
  stays on in release → EB3 defect; trace off = zero allocation
  when off (118), filter per class in dev builds only.

## 7. Evidence bundle (what unblocks EB1–EB3) — NOT RUN

Filed together per claim: event catalogue export with producer,
consumers, payload schema and ordering class per event, plus
lint output showing an unlisted/stringly event failing (EB1,
114); flush-order + cascade test log and freed-node /
double-subscribe drill record (EB2, 104 fault log);
replay-identical event-stream record (EB3, 119) and trace-off
allocation check (118). Name the build/commit each log came
from; any capture runs under `gl_compatibility` (PB-D6), and
RED telegraphs (PB-D5) / blue allowed (PB-D4) are unaffected by
messaging choices. Independent QC covers code/logs only — no
independent art-QC gate (PB-D14); look verdict is the user's.
Pixel Snapper is banned (PB-D13) and forms no part of this
evidence. Until that bundle exists for a gate, its verdict
stays **NOT RUN** (§4).
