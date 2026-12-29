# Chapter 1 NPC / enemy characters — mesh needs order (docs only)

Date: 2026-12-29. Scope: Chapter 1 only. No models/textures made here.
Style context: user chose 3D detailed anime 2026-12-29; existing cast is
HD-2D sprite candidate art, strictly-final art 0, user look verdict NOT RUN.
Mesh order below is for later, after Elyra MC mesh lock. Mesh only first,
grey+wire, separate parts, fit base, review/fix loop, user verdict.

## Needed NPCs (14 staged ids)

### Named / story (5) — mesh first
1. Nia — child companion, names Elyra, tutorial presence.
2. Maren Holt — travelling healer, staff.
3. Sister Alba — Briarford / well-house door, Second Bowl quest.
4. Millow Repairer — Millow, fixes gear, Second Bowl speaker `repairer`.
5. Travelling Trader (Ford) — merchant/cart, Second Bowl speaker `trader`.

Current state: all 5 have candidate 8-dir idle+talk sprite sets
(`game/assets/characters/cast_ch1/*_cast8dir_*`, 256x384) bound over
low-poly kit placeholder bodies in `npc_staging.gd` / `npc_sprite_layer.gd`;
kit body = cloak cone + capsule torso/arms + sphere head + hat/hair variant,
vertex-colour, candidate staging only. No walk art for named cast.
Portraits: candidate neutral only for Nia/Maren/Alba; Millow/Ford none
(name-plate only). No 3D character mesh for any NPC.

### Detailed ambient (6, unnamed/non-canon) — mesh second, can share base
6. Shrine Keeper, 7. Guard Captain, 8. Innkeeper,
9. Scout Cartographer, 10. Smith, 11. Messenger Boy.

Current state: candidate detailed sprite sets
(`game/assets/npc_detailed_ch1/`, 8-dir idle/talk, walk authored
s/se/e/ne/n + mirrored sw/w/nw), enabled, lazy-bind, route loops in
Briarford. No nameplate/dialogue/quest role. Candidate portraits exist.
No kit body, no 3D mesh. Do not name/canonise without writer/user ruling.

### Villager ambient (3) — mesh last, variant kit
12. Villager Woman, 13. Villager Man, 14. Villager Child.

Current state: NO sprite set (path "" in npc_sprite_layer SPECS);
visible body is the low-poly kit placeholder only, with route loops.
Weakest current read in town.

## Needed enemies (8 sprite identities, 5 combat archetypes)

Combat archetypes in code (`remnant_dummy.gd`): frontline, rusher,
caster, bruiser, boss. Sprite identities in `cast_ch1/manifest.json`:

1. Remnant Soldier (frontline) — first/tutorial enemy.
2. Husk Runner (rusher) — fast line attack.
3. Pool Acolyte (caster) — target-circle caster.
4. Battlefield Brute (bruiser) — slam circle, large.
5. Corrupted Remnant (boss) — Chapter 1 boss, phases at 66%/33% HP.
6. Grave Mite (swarm, small circle) — sprite set exists, NO archetype
   mapping; reachable only via per-spawn `sprite_id` override.
7. Banner Warden (shield, wide sector) — same, override only.
8. Standard Remnant (support/buff ring, derived from Soldier+banner) —
   same, override only; not a unique base design yet.

Current state: all 8 have candidate 8-dir idle/walk/attack/hurt/death
sprite sets (cycle19 full), bound over capsule+crystal-dressing
placeholder dummy; missing/invalid art falls back to capsule, never
invisible. Boss p2/p3 phase looks exist single-direction only, NOT
bound (would break 8-dir). Damage-tier overlays: none, fallback base.
Atlas alpha FAIL (palette-quantized) + older-4 sets art FAIL per
studio/CURRENT.md; look/device/playtest NOT RUN. No enemy 3D mesh.
Story-pack names (Hollow Soldier / Ash Hound / Plaza Wraith in
story/content/arc1) do not match shipped sprite identities — treat
shipped cast_ch1 ids as production list, arc1 names as proposals.

## Mesh needs order for later

Batch A (story-critical, unique meshes): Nia, Maren, Alba,
Millow Repairer, Ford Trader. Child proportions for Nia; staff for
Maren as separate part; repairer/trader role props separate.
Batch B (combat-critical): Remnant Soldier, Husk Runner,
Pool Acolyte, Battlefield Brute, Corrupted Remnant boss
(+ phase variants as separate parts/overlays, not new base).
Batch C (unassigned enemies — decide archetype/spawn use first):
Grave Mite, Banner Warden, Standard Remnant (unique base, not
Soldier derivative).
Batch D (ambient): 6 detailed NPCs from shared adult base +
role outfit/props; then villager woman/man/child variant kit.

Per mesh later: concept/ref lock, grey+wire quad + same-sides,
separate outfit/hair/prop parts, fit-to-base, game-size read,
review/fix loop, user look verdict before texture/rig.
Reuse Elyra pipeline lessons: mesh first, textures later, rig after
mesh lock, retopo/UV before texture.

## Gaps / rulings owed
- Millow/Ford portraits missing; named-cast walk missing (sprite era).
- Grave Mite / Banner Warden / Standard Remnant have no combat
  archetype or authored Chapter 1 spawn role in code.
- Detailed ambient 6 are unnamed/non-canon; naming is a writer/user call.
- Boss phase + damage-tier visuals unbound in sprite system; in 3D
  plan as phase parts/material states from the start.
