# 81 — Factions, Reputation & Standing (memory, not meters)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns faction standing/deed model (59 truth/culture, 13 dialogue, 82 services). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: FA1/FA5/FA6 NOT RUN, FA2–FA4 DEFERRED (2026-12-28); owner = 81 maker; unblock = §9 evidence.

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
| Access | `sealed_by_story` interactable locks only (D28): church archive door, clan camp inner circle, shortcut door — never region/border traversal |
| Services | vendor stock depth/prices (82), inn/hearth welcome (78) |
| Information | rumours, map pins, lore tiers (59/13) |
| Safety | patrols warn vs attack; kinder road — traversal/loading never closed by standing (D28) |
| Scenes | table invitations, festival roles, confrontation scenes |
| Restoration | faction co-funds/blocks projects (79) |

Never: combat power, skill unlocks, ending access (65 one ending),
main-path completion. Standing access is a `sealed_by_story`
interactable lock / quest refusal only (D28): never a border/wall
ring, checkpoint wall, or story-flag region-load gate — traversal
and proximity loading stay open regardless of standing. A hostile
faction always leaves a story path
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
  (camp, authored ambush point) and telegraphed (banner,
  warning bark, drawn weapons) before combat (07 fairness).
- Faction NPCs who turn hostile use enemy roster entries (61) with
  humanoid 2D sprite sets (121 cast contract; cast medium is
  detailed 2D sprites, not 3D rigs); named characters never
  become generic combat fodder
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
(46; shape + label, never colour alone — PB-D11, role 09). If a player cannot tell standing changed, the deed scene was
under-written — fix the scene, don't add a meter.

## 7. Data & validation

FactionDef + DeedDef (56): every deed has witness rule, setter
(quest/scene id), reader list (who reacts). Validator (66): deed
reachable, no tier threshold referencing unnamed deeds, hostile
states leave a main-path route, Ch1 church presence within canon
cap. Telemetry (23): deed completion rates, hostile-path usage.

## 8. Anti-patterns

Reputation bars/hearts · faction grind quests · both-sides farming ·
attack-on-sight towns · standing-gated endings/power · standing-
gated region traversal/loading (D28) · decay timers ·
secret deeds instantly known · named NPCs as respawning fodder.

## 9. Gates (FA1/FA5/FA6 NOT RUN; FA2–FA4 DEFERRED)
Owner: 81 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.

- FA1 faction cards + deed sets authored; no numeric rep in save.
- FA2 (DEFERRED — no faction quests/standing UI in Ch1, §10; runs with first split-faction choice) split-faction choice: ≥4/5 testers in the 27 playtest cohort (pool/method owned by 27) state who gains/loses standing; witness deed logged (66).
- FA3 (DEFERRED with FA2 — no hostile faction state in Ch1) hostile state leaves main path; telegraph before combat.
- FA4 (DEFERRED with FA2 — no standing change to capture in Ch.1) capture shows the 3 named feedback channels changed: bark + journal entry + service line (map welcome marks, §6, checked separately where a map surface exists).
- FA5 Ch1 canon cap: church traces only, no faction management UI.
- FA6 save/migration rehearsal (66); identity-reveal state flip DEFERRED to Ch3 reveal (§10).

## 10. Worked Chapter 1 slice [Proposal]

Church = traces only, exactly: 1 plain undyed banner (undyed cloth, no white/purple/red field; not town heraldry — that stays #14101C + small red cross, 30 §4.1; white/purple/red reserved by colour law), 1 Veywatch scout rumour,
1 hardliner bark, 1 Selene letter seed. No standing UI, no faction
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
