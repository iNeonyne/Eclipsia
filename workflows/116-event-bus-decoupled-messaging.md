# 116 — Event Bus & Decoupled Messaging

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.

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
