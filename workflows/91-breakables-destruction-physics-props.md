# 91 — Breakables, Destruction & Physics Props

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: this file owns breakables/physics props (03 prop craft, 60 physics, 79 restoration state). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 91 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Destruction is authored and small: pre-fractured swaps,
not runtime fracturing. Breaking things should feel good and mean
something (clearing corruption, opening a path) — not loot confetti
in people's homes.

## 1. Rules
- Tiers: smashable dressing (crates/pots, pooled debris) is the
  Ch1 scope; structural (cracked wall/bridge — authored state
  change, saved) is exactly the 1 Ch1 wall below; physics props
  (barrels/logs, ≤12 awake, sleep fast — 53 floater budget kin)
  are [Proposal, post-Ch1 scope] unless a roadmap ticket pulls
  them in — no runtime fracturing in any tier.
- No breaking NPC property without consequence (81); town props
  respawn on rest, structural breaks persist (79/20).
- Rewards: materials/paths/secrets, never gear [Canon]; no farm
  loop — respawned breakables drop nothing.
- Shard forms break by job (70): Sword cracks, Scythe sweeps
  dressing, Dual Blades fastest — same result, different feel.
  No breakable may require a form the player does not yet have
  on the main path (optional secrets only, 80).
- Perf: debris pooled, no per-piece rigid bodies beyond budget,
  worst-view capture (08/52); collision swaps with visual (60).

## 2. Chapter 1 slice
Battlefield authored crates (map-data list) + exactly 1 cracked ruin
wall (secret, 80). Briarford: corruption-clearing breakables only, 0 in plaza.

## 3. Ticket checklist
Tier table · pre-fracture assets · save/reset rule · reward audit ·
debris pool · perf capture.

## 4. Gates (NOT RUN)
Owner: 91 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
BR1 state persists/resets per §1 tier rule (save/reload + rest-reset test) · BR2 respawned breakables drop 0 loot · BR3 Ch1 leg NOT RUN = pooled debris within 52 budget (capture/log); BR3 DEFERRED leg (physics props post-Ch1 scope, §1) = ≤12 awake physics props, pooled debris within 52 budget · BR4 collision matches visual in both states (capture + 60 sweep) · BR5 (DEFERRED — no NPC-property breakable in Ch1 slice, §2) NPC-property break sets 81 deed · BR6 break response ≤2 frames from hit, debris pooled (capture/log).

## 5. Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — battlefield crates, ruin wall
- Elyra sweeps authored battlefield dressing with the Scythe
  form (70): the intact prop swaps to its pre-fractured state,
  pooled debris plays and returns to the pool (118 pointer),
  and collision swaps with the visual (60) so the cleared
  space is actually walkable.
- Any reward is materials/path/secret within §1 — never gear;
  after rest the dressing respawns and drops nothing, so the
  route cannot become a farm loop.
- The cracked ruin wall is the structural case: Sword form
  cracks it, the authored broken state persists through
  save/reload (79/20), and the secret beyond (80) stays
  optional — no main-path breakable requires a form not yet
  held. Briarford plaza stays clear of breakables; only
  corruption-clearing breakables appear there (§2).
- Physics props remain post-Ch1 [Proposal] scope unless a
  roadmap ticket pulls them in; this example needs none.

### Failure modes [Proposal]
- Visual/collision split: prop looks broken but blocks, or
  looks intact but is passable. Catch: BR4 capture + 60 sweep
  in both states.
- Farm loop: respawned dressing drops loot again, or rest
  resets a structural break. Catch: BR1/BR2 save/reload and
  rest-reset tests per tier.
- Debris blowout: per-piece rigid bodies or unpooled debris
  spike the worst view. Catch: pooled-debris capture/log
  against the 52 budget (BR3 Ch1 leg); physics-prop leg stays
  DEFERRED with its §1/§4 budget until scope changes.
- Form gate on main path: progress needs a shard form the
  player cannot yet have. Catch: main-path audit vs 70/80.
- Town vandalism without consequence, or corruption props in
  the plaza. Catch: §2 placement audit; NPC-property deed
  leg (81) stays DEFERRED while Ch1 has none (BR5).

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To unblock BR1–BR6, attach: tier
table with save/reset rule per tier, reward audit, save/reload
+ rest-reset test output, both-states collision capture,
worst-view debris capture/log, and hit-response capture
against §4. No asset is approved or included by this section;
PB-D1–PB-D15 locks apply.
