# 116 — Event Bus & Decoupled Messaging

> Owner (BOUNDARIES): cross-system message contract — event
> catalogue, ordering, subscribe/unsubscribe lifecycle.
> 40 architecture, 66 narrative flags, 07 combat, 16 UI,
> 14 audio. Scout gap 2026-12-28: "event bus/message queue"
> in 0 files. [Canon] [Proposal].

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
- Debug: dev-build event trace (84) with filter per class;
  trace off in release, zero allocation when off (118).

## 2. Chapter 1 slice
Catalogue for Second Bowl chain (dialogue/quest/HUD/audio/
save), flush-order test, freed-node drill.

## 3. Ticket checklist
Event catalogue + schemas · ordering classes · lifecycle
guard · cascade test · trace tool · lint rule (114).

## 4. Gates (NOT RUN)
EB1 catalogue complete, no unlisted events · EB2 flush order
stable · EB3 no freed-node/double delivery · EB4 no cascade
loops · EB5 replay-identical event stream (119) · EB6
trace zero-cost when off.
