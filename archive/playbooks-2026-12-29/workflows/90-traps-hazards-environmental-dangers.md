# 90 — Traps, Hazards & Environmental Dangers

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns traps/hazards placement+tells (07 telegraph law, 06 placement, 60 collision). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 90 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Hazards are readable place-danger, never invisible tax.
Every hazard teaches its tell before it can hurt, can be avoided by
movement alone, and belongs to its place (ruin mechanism, corruption
growth, battlefield remnant) — no generic spike pits in Briarford.

## 1. Rules
- Tell first: shape + sound + ground mark before damage; telegraph
  floor/caps/RED law owned by 07 (pointer — do not restate numbers);
  purple = corruption, never colour alone (accessibility).
- Classes: timed (sweep/jet), triggered (plate/collapse), zone
  (deep water 53, corruption 73), falling/debris. One class per
  screen in Ch1; hazard+telegraph stacking caps per 07.
- Damage modest + knockback to safe ground; hazard never kills from
  full HP, never blocks main path without a bypass or off-switch.
  A hazard is never a border: no hazard ring/wall or story-flag load
  gate (D28) — gating stays `sealed_by_story` interactable + quest
  refusal + band scaling; early arrival past a hazard is exploration.
- Enemies obey hazards too (17) — luring is a tactic, not an exploit;
  NPCs path around or wait (47).
- Reset state authored per map (06): story traps stay sprung,
  ambient hazards reset on sanctuary rest (95 sanctuary, 78 rest loop; pointers).

## 2. Chapter 1 slice
Exactly 3 Ch1 hazards: battlefield collapsing-cover tell, battlefield
corruption-zone edge, ford deep-water slow (53 owns depth; slow only, D28). Plaza: none.

## 3. Ticket checklist
Hazard table per map · tell/telegraph proof · bypass · enemy/NPC
behaviour · reset rule · phone-size readability capture.

## 4. Gates (NOT RUN)
Owner: 90 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
HZ1 0 damage events before tell completes (07 floor, log) · HZ2 bypass completable for all 3 Ch1 hazards · HZ3 stacking caps per 07 in log · HZ4 each hazard's authored enemy behaviour (damage or path-around, named per hazard in table) holds in test — not either/or at gate time · HZ5 reset/save correct (save/reload + reset test log) · HZ6 tell identifiable by shape+sound with colour removed (capture).

## 5. Worked example — the 3 Chapter 1 hazards [Proposal]

Walk each §2 hazard through §1; the tell, not the damage,
is what the player learns first:

| Hazard | Tell before harm | Avoidance / system truth |
|---|---|---|
| Battlefield collapsing cover | shape + sound + ground mark on the cover that will fall, RED telegraph per 07 (PB-D5) | movement alone clears it; knockback, if hit, lands on safe ground; authored enemy behaviour (damage or path-around) is named in the hazard table, not chosen at gate time (HZ4) |
| Battlefield corruption-zone edge | visible zone edge + ground mark; purple marks corruption identity, never the danger cue alone (PB-D5/PB-D11) | the edge is crossable knowledge, not a wall: entering is a readable choice, leaving is always possible, main path keeps a bypass or off-switch |
| Ford deep-water slow | depth reads before Elyra is committed (53 owns depth); deep water slows (85/53), it does not wall the ford shut (D28) | crossing slowed but completable, and a walk-around exists (HZ2); plaza stays hazard-free, so the first lesson lands where the place explains it |

Pass reading: a first-time player who watches and listens
can name what will hurt, where, and how to walk around it —
before any of the three has dealt damage.

## 6. Failure modes & recovery

- **Invisible tax:** damage lands before the tell completes, or
  the tell is colour-only → HZ1/HZ6 defect; fix the tell
  (shape + sound + ground mark, 07 floor), never soften the
  damage to hide a missing tell.
- **Blocked main path / hazard border:** a hazard gates progress
  with no bypass or off-switch, or hazards are chained into a border
  ring/story gate → HZ2/D28 defect; author the bypass in the map
  (06), never make tanking the hazard the intended route.
- **Stacked unreadability:** hazard + telegraph overlap past
  the 07 caps, or a second hazard class crowds the same Ch1
  screen → HZ3 defect; remove or re-stage, do not shrink
  telegraphs below the 07 law to fit more in.
- **Enemy/NPC exemption by accident:** enemies ignore a hazard
  the table says hurts them, or NPCs path through it → HZ4
  defect (17/47); luring stays a tactic only where authored.
- **Reset amnesia:** a sprung story trap re-arms, or an ambient
  hazard fails to reset on sanctuary rest, across save/reload
  → HZ5 defect; reset state is authored per map (06), pointers
  95/78 — never inferred from respawn.
- **Place-less hazard:** a generic trap with no ruin/corruption/
  battlefield reason, or any hazard in the plaza → §0/§2
  defect; re-theme to its place or cut it, do not reskin.

## 7. Evidence bundle (what unblocks HZ1–HZ6)

Filed together per claim: hazard table per map naming class,
tell, bypass, authored enemy/NPC behaviour, and reset rule for
each of the 3 Ch1 hazards; tell/telegraph log showing 0 damage
events before tell completion and stacking within the 07 caps;
bypass completion record for all 3; enemy/NPC behaviour test
against the table as written; save/reload + sanctuary-rest
reset log; and phone-size capture with colour removed showing
each tell identifiable by shape + sound (PB-D11/PB-D12). Name
the build/commit the log and capture came from. Until that
bundle exists for a gate, its verdict stays **NOT RUN** (§4) —
a hazard table alone passes nothing.
