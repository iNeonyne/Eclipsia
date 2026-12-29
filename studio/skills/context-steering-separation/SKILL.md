---
name: context-steering-separation
description: Move Eclipsia mobs and NPCs with context steering — interest/danger direction maps, separation, wander, and surround/attack slots — so packs flow around obstacles and each other without stacking, jitter or stunlocking the player. Use when enemies overlap into one blob, push each other, get stuck on corners, surround unfairly, or all attack at once. Not for deciding what an enemy wants (behaviour/utility), long-range pathfinding, or combat timing.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: gameplay-movement
  domain: enemy-ai
---

# Context Steering & Separation

## Purpose

Give every mob a readable, physical-feeling way to *move*: toward what it wants, away from what would hurt or block it, spaced from its pack-mates, and slotted around the player so a pack threatens without becoming a single stacked sprite or an inescapable stunlock ring.

Context steering replaces fragile force-summing (seek + avoid + separate vectors cancelling into jitter) with two direction maps sampled around the agent. The decision layer says *what* the agent wants; this skill turns that into a heading each tick.

## When to use

- Enemies stack into one blob, overlap sprites, or shove each other through walls.
- Mobs jitter, oscillate, or freeze when seek and avoidance forces cancel.
- A pack surrounds the player with no escape gap, or every mob attacks simultaneously.
- Agents need idle wander that stays in an area and doesn't clump.
- Local obstacle avoidance (props, walls, other mobs) in Briarford-style top-down scenes.

Do not use it to choose goals/states, plan routes across the map, or time attacks — see ownership below.

## Owns vs adjacent skills

| Concern | Owner |
|---|---|
| **This skill: steering movement** — interest/danger maps, separation, wander, surround/attack slots, slot claiming/release, anti-stunlock spacing, pack movement tuning | `context-steering-separation` |
| Decisions: FSM / behaviour tree / utility scoring, perception, state choice ("chase", "flee", "attack now") | `game-ai` / `ai-behavior-trees-utility-ai` |
| Long-range pathfinding: navmesh bake, `NavigationAgent2D`, routes around buildings | `blazium-navigation` |
| Whether simultaneous attacks are *fair*: attack tokens, response windows, pack composition | `gamedev-craft-encounters` |
| Attack timing once in slot: startup/telegraph/recovery rows | `combat-frame-data` |
| Hitbox/hurtbox, damage, i-frames | `godot-combat-system` |

Boundary rule: navigation supplies a *path point*, decisions supply a *desired behaviour + target*, this skill supplies the *heading*. If an agent can't reach a room at all, that's navigation; if it reaches the player but stacks/jitters/stunlocks, that's here.

## Context steering core

Sample `N` directions evenly around the agent (8 for cheap mobs, 16 for heroes/bosses/dense packs). Each tick (or staggered, see performance):

- **Interest map** `interest[i]`: how much direction *i* serves the current desire. For a target direction, `interest[i] = max(0, dot(dir[i], to_target))` raised to a power to sharpen focus; wander and slot-seeking write interest the same way.
- **Danger map** `danger[i]`: how bad direction *i* is — obstacle proximity (raycast/shape query per direction, or distance to known obstacles), separation pressure, hazard zones, leaving the leash area.
- **Mask, don't subtract**: where danger is high, zero (or heavily scale down) interest in that direction *and its neighbours*. Subtracting forces is what causes cancellation jitter; masking keeps a clear best direction.
- **Pick** the highest remaining interest direction; blend with the previous heading (turn-rate limit) so movement is smooth, and scale speed by remaining interest so agents slow when boxed in instead of vibrating.

```text
# pseudocode — docs only, implement in GDScript against Blazium APIs
every steering_tick(agent):                 # staggered, e.g. 10–20 Hz per agent
    interest = [0]*N; danger = [0]*N
    add_interest(interest, desired_dir(agent), weight=1.0)      # from decision layer / nav path point / slot
    add_interest(interest, wander_dir(agent),  weight=wander_w) # idle only, small
    for obstacle in nearby(agent):                              # walls, props, hazards
        add_danger(danger, dir_to(obstacle), strength_by_distance(obstacle))
    for other in neighbours(agent, separation_radius):
        add_danger(danger, dir_to(other), separation_strength(other))   # separation = danger
    for i in N:
        if danger[i] > danger_threshold: interest[i] = 0        # mask, plus falloff to i±1
    best = argmax(interest)
    if interest[best] <= epsilon: desired_velocity = 0          # boxed in: stop, don't jitter
    else: desired_velocity = dir[best] * speed * clamp(interest[best], 0.3, 1.0)
    agent.velocity = turn_toward(agent.velocity, desired_velocity, turn_rate * dt)
```

`add_interest`/`add_danger` write a lobe: full value at the nearest sampled direction, falling off to neighbours (e.g. ×0.5 at ±1 slot for N=8). Tune lobe width before tuning weights.

## Separation

Separation is danger from pack-mates, not a push force:

- Radius ≈ 1.2–1.6× body diameter for same-size mobs; larger for big mobs. Inside radius, danger rises as distance shrinks (linear or squared falloff).
- Separation must not overpower danger from walls: an agent squeezed between a wall and a pack-mate stops or slides along the wall, never clips through either. Masking handles this if both write danger.
- Different priorities: a mob in its attack slot separates weakly (holds ground); a mob travelling to a slot separates normally; fleeing mobs separate strongly (no fleeing blob).
- Cap neighbour checks: spatial hash / grid buckets, check only same+adjacent cells, max ~6 neighbours considered. No O(n²) over the whole pack every frame.

## Wander

For idle/patrol mobs with no target: pick a wander heading that drifts slowly (small random turn each steering tick, or a target point re-picked every 2–5 s inside a home radius), write it as low-weight interest, and let danger (walls, pack-mates, leash edge) mask it. Rules: wander speed ≤ 40% chase speed; home-radius edge is danger, so mobs mill around their post instead of migrating; wander pauses cleanly when perception (decision layer) acquires a target — steering never decides that itself.

## Surround & attack slots (anti-stunlock)

A pack around the player is organised by **slots**: positions on a ring around the target at attack range.

- Ring radius = attack range + small margin, per mob type. Slot count is data (e.g. 6–8 around Elyra); more mobs than slots wait on an outer ring (second radius, wander/strafe interest) instead of stacking on the inner ring.
- Each mob claims the nearest free slot (claim = mob id + timestamp); claims release on death, state change, target loss, or timeout if unreachable. Two mobs never hold one slot; a mob whose slot is taken re-picks, it does not push.
- Slot position moves with the target but is smoothed (slots lag slightly), so the ring flows instead of teleporting when the player dashes.
- **Leave an escape gap**: never fill every slot at once in Chapter 1 packs — cap simultaneously-filled adjacent slots (e.g. max 3 adjacent, at least one contiguous gap of ≥2 slots) so the player can always dash out. Which mobs may *attack* from their slot is gated by attack tokens (`gamedev-craft-encounters`) and timed by `combat-frame-data`; holding a slot ≠ permission to swing.
- **No stunlock**: after a mob attacks, it yields — backs to outer ring or strafes — during its recovery/cooldown, freeing its slot; the next attacker comes from a different slot after a beat. If the player is hit, nearby mobs' attack permission pauses briefly (token rule) while steering keeps spacing, so one hit never chains into a ring of hits with no input window. Player i-frames/dash-cancel are the other half (`godot-combat-system`, `combat-frame-data`).
- Ranged mobs use a wider ring and prefer slots with line-of-sight; melee prefer slots nearest their approach side (no running through the player to reach a far slot).

### Starting candidate parameters (tune — not approved values)

| Parameter | Candidate | Notes |
|---|---:|---|
| Directions N | 8 (16 for boss/large) | 8 is enough top-down; 16 halves angular error at 2× cost |
| Steering tick | 15 Hz/agent, staggered | Movement integrates every physics frame; maps refresh slower |
| Separation radius | 1.4× body diameter | Danger falloff squared |
| Danger threshold (mask) | 0.65 | Above this, interest zeroed |
| Turn rate | 540°/s travelling, 180°/s in slot | Snappy travel, stable ring |
| Inner slots / max adjacent filled | 8 / 3, gap ≥ 2 | Chapter 1 packs; revisit per encounter |
| Outer ring radius | Inner + 1.5 body diameters | Waiting mobs strafe slowly, don't idle-stack |
| Wander speed / re-pick | 35% chase / 2–5 s | Inside home radius |
| Slot claim timeout | 2.5 s unreachable | Then release + re-pick, never push |

## Workflow

1. **Name the movement failure** (stacking / jitter / stuck / surround-stunlock / clumping) and capture it at game size.
2. **Check the boundary first**: is the goal wrong (decisions), the route missing (navigation), or the heading wrong (here)? Fix in the owning skill.
3. **Set data**: N, tick rate, separation radius, slot count/gap, speeds — per mob type, in one table.
4. **Implement maps + masking** per pseudocode; separation and obstacles both write danger.
5. **Add slots** only once plain steering is stable; test pack sizes 1 → 3 → 6 → 10.
6. **Tune one parameter at a time** against the failure capture; log before/after.
7. **Independent QC** (maker ≠ QC) runs the proof scenarios below.

## Performance (POCO-class Android)

Steering is cheap if staggered: 30 mobs × 8 directions × 15 Hz is trivial; 30 mobs × per-frame raycasts in 16 directions is not. Prefer distance checks against known nearby obstacles/neighbours over raycasts where the scene allows; stagger agents across frames by id; sleep steering for off-screen/far mobs (decision layer wakes them); keep neighbour search in a spatial hash. Measure on device before raising N or tick rate — and until that run happens, report device NOT RUN.

## Eclipsia locks (override generic advice)

- Chapter 1 first: Briarford/west-route packs, high top-down 2D, movement readable at game size on a phone. Simple, legible pack behaviour beats clever flocking.
- Blazium + GDScript, Android, POCO X6 Pro 5G (12 GB) class target; touch controls mean the player turns/dashes less precisely than with a mouse — escape gaps and no-stunlock spacing are mandatory, not difficulty garnish.
- RED telegraphs belong to attacks (`combat-frame-data`); steering must never move a mob so its telegraph shape stops matching its harm area — a mob in active/telegraph phases holds position unless its frame-data row says it moves.
- Elyra A-114 (one crystal blade, shards attack-only) is unaffected by mob steering; do not add steering-driven shard/idle-crystal behaviour.
- **QC ≥ 70 to pass, maker ≠ QC. Candidate ≠ done**: done requires QC pass, integration, device proof and the user's verdict. Until device testing runs, **device NOT RUN**.
- Docs-only, free, no scripts in this skill; implementation lives in the game repo.

## Pitfalls

- **Force-summing instead of masking**: seek − avoid − separate cancels into jitter or wall-sliding freeze.
- **Separation as physics push**: mobs shove each other (and the player) through geometry; use danger, let collision stay collision.
- **All slots filled / no escape gap**: surround becomes stunlock, especially on touch.
- **Slot = attack permission**: whole ring swings at once. Tokens gate attacks; slots only position.
- **Re-picking slots every tick**: ring churn, mobs crossing through the player. Claim, hold, timeout.
- **Steering deciding goals**: wander/chase/flee choices belong to the decision layer; steering only executes a desired direction.
- **Per-frame raycasts for every mob**: battery/FPS cost on phone for no visible gain; stagger and use distance checks.
- **Tuning with one mob**: separation/slots only fail in packs — always proof at max pack size.
- **Danger lobe too narrow**: agent picks the direction between two obstacles and clips both; widen falloff before adding weights.

## Proof

With PASS / FAIL / NOT RUN stated plainly, at game size:

- [ ] Pack of max Chapter 1 size converges without stacking/overlap (capture, 10 s).
- [ ] Mobs flow around a prop/corner without jitter or permanent stuck (capture).
- [ ] Surround test: ring forms, escape gap exists, player dashes out 8/10 attempts.
- [ ] No-stunlock test: player hit once can act/dash before next hit lands, 10/10.
- [ ] Wander test: idle pack stays in home area, no clumping, 30 s.
- [ ] Performance: steering cost measured; device run on POCO-class hardware — or explicitly **device NOT RUN**.
- [ ] Independent QC score ≥ 70 (maker ≠ QC); user verdict before anything is called done — until then, candidate.
