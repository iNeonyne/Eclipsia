# 92 — Death, Respawn & Failure Recovery

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: this file owns death/respawn loop only (95 sanctuary services, 96 healing, 98 objective failure, 34 difficulty). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 92 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Death is a return, not a punishment screen. Elyra wakes
at the sanctuary, world keeps what she changed, player keeps what
they learned. Failure teaches; it never deletes progress or story.

## 1. Rules
- Respawn: last sanctuary [Canon] (95 services, 96 healing — pointers);
  full HP, shards restored per PB-D2 (identity conflict D24/D25 vs PB-D2, 123-Q1 — see flag in 02; do not pin idle count from this file); current-pocket enemies reset, cleared
  story beats never do. This file owns death loop only.
- No corpse run, no currency loss, no durability — no gear [Canon].
  Optional stakes live in difficulty presets (34), never default.
- Death causes recorded (23): repeated same-cause deaths trigger
  a hint/rest suggestion, never hidden difficulty change.
- Boss death: short return path, boss HP reset, phase knowledge
  kept by player; dialogue on retry is one line max (13).
- Non-combat failure recovers in place: objective failure → 98,
  event-ignore → 87, hazard → 90. Sanctuary return is death only.
- Wake staging: quiet beat, sanctuary light, optional NPC reaction
  capped (47); skip after first time (55).

## 2. Chapter 1 slice
Battlefield sanctuary wake teaches loop before Briarford; first
death gets Alba/Maren concern line, later deaths silent.

## 3. Ticket checklist
Respawn state matrix · pocket reset rules · cause logging · retry
dialogue cap · wake staging/skip · save integrity (20).

## 4. Gates (NOT RUN)
Owner: 92 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
DR1 0 story/quest progress lost · DR2 pocket reset correct, cleared beats stay cleared · DR3 respawn-to-control ≤5 s [Proposal], boss return path timed · DR4 hint fires after [Proposal ≥3] same-cause deaths in one pocket/session, never before (log; threshold recorded with 34) · DR5 save integrity = 20 SAV2/SAV3 (owner gate, pointer only — no duplicate criterion) · DR6 first-death line once, later deaths silent (capture).

## 5. Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — first battlefield death
- Elyra falls in the battlefield pocket before Briarford. The
  death cause is recorded (23); cleared story beats, quest
  progress, and world changes stay cleared/changed.
- She wakes at the last sanctuary (95/96 pointers) at full HP,
  with the quiet wake staging of §1 and the first-death
  Alba/Maren concern line; control returns without a corpse
  run, currency loss, or durability step.
- Re-entering the pocket, its enemies are reset while cleared
  beats remain cleared; a later death in the same pocket wakes
  silently, and repeated same-cause deaths surface only the
  §1 hint/rest suggestion — difficulty itself does not move
  unless the player chooses a preset (34).
- Identity flag only: shard restoration on respawn follows
  PB-D2, but the D24/D25 vs PB-D2 identity conflict (123-Q1,
  flag in 02) is unresolved — this file does not pin shard
  count, idle identity, or which reading wins. Resolve there,
  then update this section; do not infer it from respawn code.

### Failure modes [Proposal]
- Progress rollback: respawn restores an older quest/story
  state or re-locks a cleared beat. Catch: DR1/DR2 state
  matrix checked across save/reload (20 pointer).
- Pocket leak: reset also revives cleared-beat actors, or
  fails to reset current-pocket enemies, soft-locking retry.
  Catch: pocket reset rules exercised per pocket type.
- Punishment creep: hidden difficulty change, resource loss,
  or repeated unskippable wake/retry dialogue. Catch: cause
  log + hint threshold record with 34; dialogue cap review (13).
- Wrong recovery route: objective failure (98), ignored event
  (87), or hazard (90) routes to sanctuary as if it were
  death. Catch: non-combat failure cases recover in place.
- Identity pinning by accident: respawn implementation hard-
  codes a shard count/identity while the flag above is open.
  Catch: review respawn diff against the flag; flag stays
  open until its owning decision closes it.

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To unblock DR1–DR6, attach: respawn
state matrix, pocket-reset and cleared-beat test output,
cause-log/hint record, boss-return and respawn-to-control
timing capture against §4, save-integrity pointer result from
20, and first-vs-later death staging capture. No timing or
threshold beyond §4 is claimed here; PB-D1–PB-D15 locks apply.
