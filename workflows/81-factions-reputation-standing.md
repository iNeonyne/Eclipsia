# 81 — Factions, Reputation & Standing (memory, not meters)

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only); narrative → 13 words/system, 59 truth/reveal, 62–66 structure/arcs/scene/branching/state (roles/02+13).

> Owner (BOUNDARIES): faction standing model, reputation memory,
> faction services/hostility rules. 59 owns faction truth/culture,
> 13 dialogue/quests, 31 NPC memory bits, 65 consequence tiers,
> 82 services. Scout gap 2026-12-27: "reputation" in only 1 file.
> Labels: [Canon] [Proposal]. Gates NOT RUN.

## 0. Verdict

Eclipsia has factions with real splits [Canon: church worships the
pantheon and is split over Elyra; Selene ally; Corvin loyalists in
the payoff ledger] — but **no reputation meter, no hearts, no
faction grind**. Standing is remembered deeds: specific people and
groups remember specific things Elyra did, and the world reacts in
scenes, services, and access — never as a number the player farms.
This matches 13's no-meter relationship law and 31's 3-bit memory.

## 1. Faction roster shape

Each faction is a card (59 culture/faction cards carry truth; this
file carries standing mechanics): `id, name, home_region, public_face,
internal_split, what_they_want_from_elyra, services[], hostility_rule,
standing_flags[]`. Chapter 1 presence is light [Canon church minimal
in Ch1: traces/Veywatch only] — factions are seeded, not systems the
player manages yet.

[Proposal] Tracked groups across the game: Church (split: Selene's
reformers vs hardliners), regional authorities (West banner houses,
South beastfolk clans, East dwarf/dragon holds, North elf courts,
Center artificial-being households), sanctuary keepers, merchants/
travellers, corrupted-god cult remnants. Writers own the roster
(59/63); mechanics below apply to whoever is on it.

## 2. Standing model: deeds, not points

- Standing = set of **deed flags** per faction: `helped_<deed>`,
  `witnessed_<deed>`, `harmed_<deed>`, `promised_<deed>`,
  `broke_promise_<deed>` in the one registry (66). No numeric
  reputation value exists in save data — if a designer wants a
  threshold, they name the deeds that compose it.
- Derived tiers for authoring convenience only: `unknown → known →
  trusted → honoured` and `suspect → hostile`, computed from named
  deed sets per faction (data, 56). UI never shows tier or progress;
  players read standing from how people act (47 barks, 13 scenes).
- Deeds are **witnessed** to count (66 witness rule): secretly
  helping does not raise standing until someone learns of it —
  which can itself be a scene. Harm done unwitnessed creates
  investigation rumours, not instant hostility.
- Decay: none. Forgiveness is authored (apology quest, restitution
  project 79), never time-based. Honoured standing can be lost only
  by a named betrayal deed, telegraphed in dialogue choice (65).

## 3. What standing changes

| Channel | Example |
|---|---|
| Access | church archive door, clan camp inner circle, shortcut gate |
| Services | vendor stock depth/prices (82), inn/hearth welcome (78) |
| Information | rumours, map pins, lore tiers (59/13) |
| Safety | patrols warn vs attack; safe passage through checkpoints |
| Scenes | table invitations, festival roles, confrontation scenes |
| Restoration | faction co-funds/blocks projects (79) |

Never: combat power, skill unlocks, ending access (65 one ending),
main-path completion. A hostile faction always leaves a story path
(sneak, intermediary, Selene-style ally) — standing can make the
road harder or kinder, never closed.

## 4. Internal splits (the Eclipsia speciality)

Factions are not monoliths: helping Selene's reformers may alarm
hardliners; both are "the church". Model sub-factions as separate
standing sets with a shared parent card. Choice scenes present the
split honestly (13 choice classes): the player chooses who to help,
knowing the other side will hear of it. No optimal both-sides grind:
some deed pairs are mutually exclusive by authorship, and the
journal records the road not taken without punishment (65).

## 5. Hostility & combat rules

- Hostile ≠ attack-on-sight everywhere: hostility is placed
  (checkpoint, camp, authored ambush) and telegraphed (banner,
  warning bark, drawn weapons) before combat (07 fairness).
- Faction NPCs who turn hostile use enemy roster entries (61) with
  humanoid rigs; named characters never become generic combat fodder
  without a story beat (63). Killing faction members is a deed with
  witnesses and consequences, never a farming loop — respawn rules
  (20/61) exclude named/faction-placed actors.
- Elyra's identity reveal [Canon church scouts name her in Ch3]
  flips several standing sets at once: author as a story state
  change (66 matrix), rehearsed in dialogue, not a meter crossing.

## 6. Player communication

No reputation screen. Feedback channels: NPC barks/greetings change
(47), journal "people" entries update in words (13), service NPCs
say why stock/prices changed (82), map icons gain/lose welcome marks
(46). If a player cannot tell standing changed, the deed scene was
under-written — fix the scene, don't add a meter.

## 7. Data & validation

FactionDef + DeedDef (56): every deed has witness rule, setter
(quest/scene id), reader list (who reacts). Validator (66): deed
reachable, no tier threshold referencing unnamed deeds, hostile
states leave a main-path route, Ch1 church presence within canon
cap. Telemetry (23): deed completion rates, hostile-path usage.

## 8. Anti-patterns

Reputation bars/hearts · faction grind quests · both-sides farming ·
attack-on-sight towns · standing-gated endings/power · decay timers ·
secret deeds instantly known · named NPCs as respawning fodder.

## 9. Gates (all NOT RUN)

- FA1 faction cards + deed sets authored; no numeric rep in save.
- FA2 split-faction choice scene readable; consequences witnessed.
- FA3 hostile state leaves main path; telegraph before combat.
- FA4 standing feedback readable in barks/journal/services capture.
- FA5 Ch1 canon cap: church traces only, no faction management UI.
- FA6 save/migration + identity-reveal state flip rehearsal (66).

## 10. Worked Chapter 1 slice [Proposal]

Church = traces only: navy banner, Veywatch scout rumour, one
hardliner bark, Selene letter seed. No standing UI, no faction
quests. Deeds seeded: helped Briarford (town), witnessed at
sanctuary (keepers), trader helped (merchants). Ch3 identity reveal
is the first big standing flip; Ch1 data model must already support
sub-factions so no migration is needed then.

## 11. Ticket checklist

- [ ] Faction cards + sub-factions; deed sets named, no numeric rep
- [ ] Every deed: witness rule, setter, reader list (66)
- [ ] Tier thresholds reference named deeds only (validator)
- [ ] Standing channels: access/service/info/safety/scenes only
- [ ] Hostile placement telegraphed; main path always remains
- [ ] Feedback in barks/journal/services, no meter UI
- [ ] Mutually exclusive deeds authored honestly in choice text
- [ ] Save/migration + reveal-flip rehearsal; gates FA1–FA6 stated
