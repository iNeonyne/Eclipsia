# Eclipsia — Chapter 2 Prep Report (The Marble Ruin)

Date: 2026-12-27 · Team: CH2 PREP (parallel prep only)
Status: **PREP ONLY.** Chapter 1 first (master directive; doc 06 §7 C2 =
OUTLINE-ONLY, Gate 1A not passed). Nothing in this report authorises
building Ch.2, generating art, or drafting Ch.2 dialogue (not authorised;
ask again in the C1 gate-pass digest, doc 06 §11 #12). No canon changes,
no publish/push/APK. Companion: `ASSET_LIST_CH2.md` (same folder).

Sources read: master directive + reconciliation rulings; canon
`gdd-canon.md` Ch.2/Cinder Halo/Sword-Ember sections (§7.3.1, §22.6, §25.1,
§27, §28.1/§28.4, §30, §31, §32, plus §5.7 enemy law); handoff docs
01/02/03/06; Ch.1 asset list (format/rules); live code audit of
`~/workspace/Eclipsia-Godot/scripts/` (evidence cited by file, 2026-12-27
tree — re-verify at C2 brief, the tree is moving under Ch.1 work).

## 1. What Chapter 2 is (canon, one paragraph)

West, deeper: Aldenmere's diegetic lock opens, outer districts (scavengers,
church villages, relic traders) and inner streets (remnant soldiers,
corruption pools) become explorable inside the open West; ordinary shared
life continues and Nia's place in Briarford is shown, with Nia taking a
small risk for someone else (§28.4). Boss the **Gate-Widow of Aldenmere**
(corrupted marble gate-warden statue, face worn smooth by mourners' hands,
corruption pooled in the gate shrine, tolls a cracked gate bell, brings
masonry down on the road). **Sword (Ember) assembles mid-fight; Cinder
Halo's first success shields Nia from anticipated falling masonry** —
brief, local, anticipated, limit taught in the same fight; form-switching
learned in the aftermath as Elyra choosing how to hold herself (§28.1).
Aftermath: statue laid down as a grave marker, not looted; scavengers stop
selling gate relics. Side quest `sq_west_names_tomas_sold` opens (West
2/2 then full). Expected end level ≈9 (tuning data). Acceptance (doc 06
C2): Cinder shield readable + limit taught in play; Aldenmere morphology
(districts, street hierarchy, landmark navigation) passes level QC; West
streaming/scaling bands re-proven at enlarged scope; inherited §8 bar.

## 2. Counts (headline)

| Item | Count |
|---|---:|
| New art manifest entries (`ASSET_LIST_CH2.md`) | **63** (Ground 8, Buildings 12, Props 14, Vegetation 6, Characters 6, Enemies/boss 5, VFX sets 4, UI 8) |
| Priority split | P0 31 · P1 24 · P2 8 |
| Audio reserve (1 music + 12 SFX sub-cap, not listed) | 13 |
| Chapter manifest total vs ≤80 cap | **76 / 80 (4 contingency)** |
| New enemy base families / main boss / optional boss | 2 / 1 (Gate-Widow) / 0 |
| Side quests newly unlocked | 1 (Tomas; West total 2/2) |
| Newly speaking characters | 1 (Tomas; 1 slot unspent) |
| New settlements / sanctuaries | Aldenmere counts in C2 / ≤1 (decision-gated) |
| POIs added in C2 greybox plan | +12 (West 17 → 29; C3 owes ≥+3 to reach 32–47) |
| Code prep tickets proposed (§4) | **18** (C2-CODE-01…18) |
| Docs update proposals (§6) | 9 (none applied — proposal only) |
| Dialogue drafted | **0** (not authorised) |

## 3. Code gaps audit — Cinder unlock, form switch, enemies, region

Verdict key: **EXISTS** (in tree, evidence) · **PARTIAL** (logic exists,
integration/proof missing) · **MISSING** (no code path found) ·
**DECISION** (spec/owner call owed before code). Audit is read-only;
no tests were run for this prep (headless proof belongs to the tickets).

### 3.1 Sword / Cinder Halo / form switch

| # | Finding | Verdict | Evidence |
|---|---|---|---|
| A1 | Sword kit data complete: basic 90/100/140% 3 hits/1.16 s, Cinder Halo 160% CD 8 s, Emberfall 220% CD 9 s, Forgeheart 120% CD 12 s, Ember edge, idle-white | EXISTS (candidate-labelled) | `scripts/shard_forms.gd` FORMS[sword], status `"candidate"` |
| A2 | Per-skill behaviour implemented in CombatKit and **integrated into Elyra** (preload): Cinder ring (9 shards leave, 0.45 s, rejoin), Emberfall burning zones 3 s, Forgeheart shield 14% max-HP/5 s + burst, shield absorb before HP | PARTIAL | `scripts/combat/combat_kit.gd`; `scripts/elyra.gd` CombatKit preload + `absorb_damage`. Header comments in both files still describe older stub/integrator states — stale, see docs proposal D6 |
| A3 | Form switch mechanics: 0.35 s morph, 1.0 s switch cooldown, cancels basic recovery only, no i-frames, cooldowns persist/tick across forms, shared ult gauge, ult form-lock, switch-denied signal | EXISTS (CF-2, headless) | `shard_forms.gd` try_switch/morph; doc 06 CF-2 DONE 2026-12-26, placeholder art, **no device feel proof** |
| A4 | `unlock_form()` exists (grants form + Skill 1) but **has no caller in game code** — the mid-Gate-Widow Sword assembly beat, Cinder first-success staging, and aftermath switch-teaching have no trigger, sequence or flag | MISSING | grep: definition only in `shard_forms.gd`; `main.gd` only special-cases Dawnbrand (`_apply_dawnbrand_unlock`) |
| A5 | **Save cannot persist Sword**: save stores only current `form` string + `chapter`; unlocked forms and per-form skill counts are not saved. On load, form restores only if `is_form_unlocked()` — which defaults to Dual-only — so a Sword save would silently revert to Dual Blades. Dawnbrand survives only via its flag special-case | MISSING (critical) | `scripts/save_game.gd` default state; `main.gd` `_load_save_at_start` form restore |
| A6 | Strike contract drops element/skill identity: Elyra re-emits strikes without `skill_id`; Main resolves damage with `e.take_damage(damage)` (neutral) and guesses audio by radius. So Ember weakness ×1.35 / resist ×0.65, Cinder interrupt/knockback, and per-skill audio **do not reach enemies in the main world**, even though `CorruptedRemnant.take_damage(amount, element)` and `elyra.last_strike_element()` exist. Burn ticks likewise call `take_damage(amount)` (noted in-code as integrator gap) | PARTIAL (critical) | `elyra.gd` attack/skill signals + `_on_forms_strike`; `main.gd` `_on_elyra_strike`; `combat_kit.gd` burn loop comment |
| A7 | **Cinder Halo does not protect anyone yet**: it emits a 360° strike around Elyra + ring visual. No ally/Nia shield volume, no falling-masonry interception, no knockback/interrupt application to enemies (no knockback code found outside ult immunity). Canon Ch.2 beat is *protect a person/place*, so this is the chapter's core mechanic gap, not polish | MISSING (critical) | `combat_kit.gd` cinder_halo branch; grep knockback/interrupt/ally |
| A8 | Form button/HUD: FORM touch button and form label are always present; canon says Form button **hidden until Ch.2** (§27.1). SK2/SK3/ULT buttons likewise always shown (denied on press). Skill buttons show generic SKILL/SK2/SK3 labels, not current form's kit names/icons | PARTIAL | `scripts/touch_controls.gd` `_buttons()`; `scripts/hud.gd` form label |
| A9 | Skill 2/3 unlock progression (Emberfall/Forgeheart + Dual S2/S3 timing) has no spec, costs, tree/material system, or save fields — doc 06 **AB-2 is owed before C2 production**. No level/XP/skill-tree/material code found in scripts (progression is design-only today) | DECISION + MISSING | doc 06 AB-2; grep level/xp/tree/material |
| A10 | Production form art: placeholder/procedural shard drawing only; §32 freeze-frame countable-shard QC and device feel proof owed in C2 (doc 06 C2 acceptance). Asset list C1/C2/F1/F2 cover the art side | PARTIAL | `shard_forms.gd` header (art paused, candidate); doc 06 CF-3 |

### 3.2 Enemies / boss

| # | Finding | Verdict | Evidence |
|---|---|---|---|
| B1 | One enemy class in main world: `CorruptedRemnant` (5 normals + 1 boss = 6 cap), telegraph shapes drawn=strike, phases, element multiplier (weak Radiance), respawn timers. No Aldenmere/Gate-Widow code, no falling-masonry hazard, no bell/toll mechanic | PARTIAL / MISSING boss | `scripts/corrupted_remnant.gd`; `main.gd` roster `_make_enemy` |
| B2 | Enemy role→family mapping still unrecorded (doc 06 §6.2 Q-0: ≥6 roles named in C1 material vs ≤2 families/chapter). C2's 2 new families (asset list E1/E2, [Proposal] shapes) cannot be counted honestly until Q-0 maps Ch.1 roles | DECISION (blocks cap claim) | doc 06 §6.2 |
| B3 | Threat budget / attack tokens (2 standard in Ch.2), pack composition, leash/reset, analysis/bestiary (3/8/15 hits, outside-combat only, no defeat counts): telegraph manager caps simultaneous telegraphs; token/budget/analysis systems not found as general systems (remnant has analysis hooks) | PARTIAL | `scripts/telegraph_manager.gd`, `combat/telegraph_director.gd`, `corrupted_remnant.gd` |
| B4 | Scaling: everything-scales within regional bands, displayed levels, boss scaling — no level/scaling code found; West band for Ch.2 (≈6→9) is tuning data only | MISSING | grep level/scaling; doc 03 progression |
| B5 | Rare variants (5%, subtle readable, no marker): no code found | MISSING (P2 for C2) | doc 03 Q192–Q200 |

### 3.3 Region / world / quest / save-state

| # | Finding | Verdict | Evidence |
|---|---|---|---|
| C1 | West world is one 3400×1500 layout (battlefield→Briarford), 2 sanctuaries, Aldenmere = vista/sealed gate only. No Aldenmere districts, gate-open state, inner streets, grave rows, outer camp, or Ch.2 POIs. Enlarging/replacing this layout touches save/autotest anchor contracts (spawn/shrine/boss/Briarford positions are pinned) | MISSING (expected; greybox §5) | `scripts/world/west_layout.gd`, `west_world.gd`, `main.gd` |
| C2 | Streaming: `resource_streaming.gd` exists (candidate); Aldenmere-enlarged West seam/hitch/perf proof owed (doc 06 C2 acceptance). Camera occlusion for tall marble, collision/sorting in streets: unproven at city density | PARTIAL | `scripts/world/resource_streaming.gd`; doc 06 §4/§8 |
| C3 | Chapter transition: save `chapter` field exists (clamped, strict int) but nothing advances 1→2, retires Ch.1 play-window text in live play beyond Second Bowl guards, or opens Aldenmere (`flag_west_aldenmere_outer_open` exists only in quest content paper). Second Bowl retirement in Ch.2+ is enforced in quest code — good precedent | PARTIAL | `save_game.gd`; `quest_second_bowl.gd` PLAY_WINDOW; content side-quests file |
| C4 | Tomas quest: paper only. No quest data/code, grave-row world states, cart-rut route, carry-stone/plant verbs, scavenger scatter, shortcut unlock, or completion persistence (`state_sq_west_names_tomas_sold_complete` named in paper). Dialogue/journal text quarantined until authorised — verbs/states can be prepped without lines | MISSING | `data/quests/` contains only Second Bowl |
| C5 | World-state persistence: save has `world_deltas` sanitiser (stable-ID deltas) — the right hook for gate open / Widow laid down / grave rows restored / relic tray emptied / shortcut open — but no Ch.2 delta IDs or apply-on-load paths | PARTIAL | `save_game.gd` `_sanitise_world_deltas` |
| C6 | Audio: Ch.1 wiring exists; Ch.2 needs bell toll, masonry fall/impact, Cinder ring, Emberfall burn, Forgeheart dome, form morph, Aldenmere ambience/music within 1 track + 12 SFX sub-cap. Listening verdict is a Neonyne gate | MISSING (prep list in ticket) | `scripts/audio/audio_wiring.gd` (Ch.1 cues) |

## 4. Code prep tickets (18 — paper/spec now, implementation at C2 authorisation)

Order = dependency order. Each ticket: scope · acceptance · gate.
"Paper now" = allowed during Ch.1 (doc 06 §2.5); code waits for C2 start
unless it is a Ch.1-safe fix the coordinator explicitly pulls forward
(C2-CODE-03/04 are the candidates — they fix Ch.1-visible contracts).

1. **C2-CODE-01 · AB-2 Skill 2/3 progression spec (paper now).** Exact
   crystal/tree milestones for Dual S2/S3 + Sword S2/S3 (and Scythe timing
   statement), costs, respec, proof no node gates story or requires rare
   drops, no boss requires a Skill 2/3. Acceptance: spec reviewed against
   §27 invariants by independent checker (doc 06 AB-2). Gate: before C2
   production; blocks 09/10 balance.
2. **C2-CODE-02 · C2 chapter brief + cap ledger freeze (paper now).**
   Denominator brief per doc 06 §2.8: zones/POIs/dialogue triggers
   (count only, no text)/sanctuary+settlement disposition, asset ledger
   from `ASSET_LIST_CH2.md` (63+13=76/80), enemy family mapping incl.
   Q-0 debt closure plan, speaking ledger 1/2. Acceptance: counts frozen,
   >90% warnings named. Gate: C2 start.
3. **C2-CODE-03 · Strike contract: element + skill_id end-to-end.**
   Elyra signals carry skill_id + element; Main resolves
   `take_damage(amount, element)`; burn ticks carry Ember; audio keyed by
   skill_id, not radius heuristic. Acceptance: headless tests — Ember vs
   weak/resist/neutral multipliers, basics neutral, Dawnbrand unchanged
   (Gate 1A regression). Ch.1-safe; coordinator may pull forward.
4. **C2-CODE-04 · Save: unlocked forms + skill counts + migration.**
   Persist unlocked forms, per-form skill counts, current form; load
   validates against chapter + unlock flags (hand-edited save cannot
   grant Sword in Ch.1 or Scythe in Ch.2); migration from Ch.1 saves;
   Dawnbrand flag path folded into the general system without breaking
   existing saves. Acceptance: save corpus tests (fresh, Ch.1-complete,
   tampered, interrupted-unlock). Blocks 05.
5. **C2-CODE-05 · Sword unlock beat wiring (no dialogue).** Mid-fight
   trigger → `unlock_form(SWORD)` + Cinder Skill 1, assembly presentation
   hooks (F2), flag persistence (proposed `flag_sword_unlocked`; reconcile
   naming at brief), aftermath form-switch teaching state, Form button
   reveal. Acceptance: unlock once-only, death/reload mid-beat cannot
   soft-lock or double-grant, switch denied reasons readable.
6. **C2-CODE-06 · Cinder Halo ally protection.** Shield volume that
   intercepts falling masonry (and enemy strikes) over Elyra + protected
   ally in radius; brief/local/anticipated limit made playable (duration/
   radius/cooldown teach the cap that Ch.3 will test); knockback +
   interrupt application to enemies in ring. Acceptance: scripted
   masonry-over-Nia test passes/fails legibly, telegraphs never obscured,
   no parry timing introduced. Core C2 mechanic — prototype in greybox.
7. **C2-CODE-07 · Gate-Widow boss.** Statue boss: dormant→toll→
   masonry-call volleys (E5 telegraphs, 39–60 tick big-hit band),
   sweep, stagger/interrupt points, phases 66%/33% with punish window,
   scaling, laid-down aftermath swap (P7) + pool drain + relic-tray
   world delta. No loot. Acceptance: beatable in Dual-only (pre-unlock
   phase) and either form after; ≤3 telegraphs; death/respawn resets
   boss, never the unlock flag once granted.
8. **C2-CODE-08 · Two new enemy families + pack system.** Marble gate
   husk (shield/front-line) + pool crawler (swarm) per asset E1/E2;
   threat-budget pack composer (8–12 standard, 14–18 peak, ≤6 live,
   ≤2 same-answer, ≤1 support/summoner), attack tokens = 2, leash/reset,
   analysis hooks. Acceptance: family ledger recorded (Q-0 closed),
   telegraph floor ≥0.45 s never shortened.
9. **C2-CODE-09 · Emberfall/Forgeheart production pass.** Burning-line
   ground truth (drawn = damaging), shield dome readability over ally,
   burst rules, VFX budget vs telegraphs, DPS parity ±10%/60 s Dual vs
   Sword incl. skills. Gate: AB-2 (01) for unlock timing.
10. **C2-CODE-10 · Progression/scaling slice.** Level/XP curve to ≈9,
    West regional band scaling (enemies + boss, displayed levels),
    materials/tree minimal slice only as AB-2 requires — no gear, no
    fourth resource. Acceptance: story XP ≈40%, farming never required,
    no form mandatory.
11. **C2-CODE-11 · HUD/touch Ch.2 states.** Form button hidden pre-unlock,
    skill buttons show current form kit (icons U1/U2), locked S2/S3
    states, cooldown sweeps per skill across forms, switch-denied +
    ult-lock reasons, boss bar for Gate-Widow. Acceptance: phone-size
    readability, safe-area, left-handed layout unchanged.
12. **C2-CODE-12 · Aldenmere greybox world.** Layout data for §5 zones
    (outer districts, gate complex, inner streets, plaza, grave rows,
    cistern court) extending West without breaking pinned Ch.1 anchors;
    blockers = visible causes; collision foot-boxes; sorting/occlusion
    for tall marble. Acceptance: greybox walk-test + route heatmap
    (dead-time p90 ≤45 s meaningful POIs) before art.
13. **C2-CODE-13 · Streaming/perf at enlarged West.** Cell seams at gate/
    district boundaries, LOD/proxy discipline, delta persistence by
    stable ID, hitch budget, 120 FPS/60 Hz sim on device target.
    Acceptance: real-renderer capture + device proof distinguished from
    desktop/headless (master §12).
14. **C2-CODE-14 · Chapter transition + world-state deltas.** Chapter
    1→2 advance point (decision at brief), Aldenmere outer-open flag
    (reconcile `flag_west_aldenmere_outer_open`), Ch.1 play-window
    retirement in live play, delta IDs + apply-on-load for gate/Widow/
    grave rows/relic tray/shortcut. Acceptance: Ch.1-complete save
    carries forward; late Second Bowl waits for authorised aged pass,
    never replays Ch.1 text.
15. **C2-CODE-15 · Tomas quest verbs/states (no text).** Quest data +
    state machine: rut route, investigate 3 rows, scavenger scatter
    (no required fight), carry stones, plant flowers, shortcut unlock,
    completion persistence, sequence-break rules from paper. All
    dialogue/journal/bark slots empty/quarantined until authorised.
    Acceptance: completable Ch.2–3, finishable-later state safe,
    Severance never required/shortcut.
16. **C2-CODE-16 · Sanctuary disposition + B3.** Record Banner Road
    demote-vs-grandfather decision; implement at most 1 new Aldenmere
    approach sanctuary (respawn/rest/repair/reset/fast-travel), gate
    shrine explicitly non-node, no-aggro radius. Acceptance: West total
    ≤3, respawn cannot trap player inside boss arena.
17. **C2-CODE-17 · Audio Ch.2 set (≤1 music + 12 SFX).** Bell toll,
    masonry telegraph/fall/impact, Cinder ring/burst, Emberfall, Forge-
    heart, morph, unlock assembly, pool ambience, plaza ambience, quest
    plant/carry. Acceptance: telegraph sound cue distinct per shape;
    listening pack to Neonyne (gate — verdict is Neonyne's).
18. **C2-CODE-18 · C2 test/QC pack.** Autotest/Autowork coverage: unlock
    beat, save migration/tamper, element multipliers, Cinder protection,
    boss phases/telegraph caps, pack budgets, quest states, chapter
    carry-forward; freeze-frame countable-shard capture check (§32.6);
    independent QC (makers never self-QC). Acceptance: PASS/FAIL/NOT RUN/
    BLOCKED reported honestly per master §12/§19.

## 5. Level greybox plan — Aldenmere inside the open West

Greybox-first, authored anchors before scatter (doc 06 §4/§6.1). All
positions are **greybox proposals**, not canon map facts (exact layout is
open, doc 01). Existing West (3400×1500, battlefield→Briarford) stays
freely roamable; Aldenmere extends the West as the C2 field, not a
separate level. If extension breaks pinned anchors/perf, the fallback is
a streamed Aldenmere cell entered through the grand gate — same greybox,
seam at the gate (ticket 13 decides with evidence).

### 5.1 Zones (anchor → field)

| Zone | Tier | Function | Greybox notes |
|---|---|---|---|
| Briarford (revisit) | Anchor (existing) | Ordinary-life hub; Nia's place shown; Alba table/garden states (B11/P14/V6) | No new anchor; density via states, not area |
| Millow (revisit) | Major (existing) | Tomas stall (B12), quest start | Rut route leaves Millow toward outer districts |
| Banner road → gate approach | Major (new) | Approach procession; mourner offerings; B3 sanctuary niche (decision-gated); vista of bell tower = landmark navigation | Road width ≥ Ch.1 grammar (110, gate openings ≥180); first Widow silhouette read, dormant |
| Aldenmere outer districts | Anchor (city replaces vista) | Scavenger camp, relic market, church-village houses, cooking/laundry life | District morphology: market lane, camp court, housing row — clustered, varied, no grid; loops, not corridors |
| Grave rows | Major (new) | Tomas quest field; disturbed→restored states | Ordered rows as navigation rhythm; confrontation clearing with scatter exits |
| Grand gate + gate shrine + bell tower | Anchor (new) | Story lock opened; boss threshold; pool shrine (non-node) | Gate gap walkable once opened; shrine pool visible before arena commits player |
| Gate road arena | Anchor (boss) | Gate-Widow fight; falling masonry; Cinder protection beat; laid-down aftermath | See §5.2 geometry |
| Broken plaza + arcade | Major (new) | Inner-district combat/exploration; plaza tree; empty plinths | Cover + sightlines; pack arena with 2 approaches |
| Inner streets (×2 loops) | Major/minor (new) | Remnant packs, pool ecotones, townhouse shells, dome hall | Street hierarchy: processional street > lanes > alleys; shortcuts back to plaza/gate |
| Cistern court | Minor (new) | Water infrastructure, quiet beat, minor secret | Dead-time filler with purpose; P2 art |
| Scavenger shortcut (Millow↔outer) | Minor (quest reward) | Corrected-map route opens on Tomas completion | Visible cause (cleared rut track), persistent delta |

POI accounting: **+12 in C2** = anchor +1 net (Aldenmere city replaces
gate-vista anchor; gate arena counted inside city anchor complex),
major +4 (gate approach, grave rows, broken plaza, inner streets),
minor +4 (cistern court, shortcut, camp court, dome hall), micro +3
(offerings, fallen statue, plinth row). West 17 → **29**; anchor+major
share falls toward the 25–35% target as field grows; C3 owes ≥+3
(minor/micro-led) to reach the 32–47 completed-region budget. Dead-time
p90 ≤45 s between meaningful POIs proven on heatmap before art; if it
fails, shrink the field — never stretch spacing or wallpaper micros.

### 5.2 Gate-Widow arena + Cinder beat geometry (the chapter's core)

- **Teach before it matters:** falling masonry (E5) appears first as
  environmental hazard on the gate approach (anticipated, avoidable,
  no Nia), then in boss volleys, then over Nia. Same telegraph language
  all three times: shadow disc = strike disc, dust cue, bell toll,
  39–60 tick big-hit windup.
- **Protection staging:** Nia's position is authored and visible;
  masonry telegraph centres on her with enough windup for the player to
  reach Cinder radius and fire — the verb is *get there and protect*,
  not a DPS race and not a cutscene. Sword assembles in this moment
  (shards leave for the halo, reassemble as Sword, §28.1). Failure
  handling must be decided at brief without breaking canon success:
  recommended greybox rule — the beat retries the volley (boss holds
  toll) rather than Nia being harmed; limit is taught by a second,
  larger volley the halo visibly cannot cover whole, forcing movement/
  positioning. **Decision owed (coordinator/writer), not assumed here.**
- **Arena shape:** road-width arena with plaza widening; Widow anchored
  at gate/shrine end (statue, limited locomotion — sweep + call, not
  chase), player space with 2 cover lines (fallen masonry/arcade edge)
  that never block telegraph reads; escape/reset leash clear; sanctuary
  respawn outside arena. ≤3 simultaneous telegraphs including masonry
  discs; pack adds, if any, ≤ threat budget and never during the
  protection volley.
- **Aftermath state:** Widow laid down along road edge (P7), pool
  drained (G6 state), bell silent, offerings renewed, relic tray emptied
  (B9/P8 states), scavenger camp packed-up variant. All as world deltas
  (ticket 14), persistent through streaming/save, revisit-safe in Ch.3/Ch.9.

### 5.3 Form-switch teaching (aftermath)

Quiet plaza/street encounter after the boss designed for switching:
shield husk (Ember-weak, wide-arc answer) + rusher pack (Dual answer)
in sequence, then mixed — teach→develop→combine without text dependency.
Switch cooldown/morph vulnerability readable; no encounter requires a
specific form (§27.4), weakness rewards switching.

### 5.4 Greybox acceptance (before art)

Uncoached walk: Briarford→Millow→outer→gate→plaza→inner loop→shortcut
return without markers; landmark navigation (bell tower, plaza tree,
sanctuary light) verified; no invisible walls (every blocker drawn);
camera follow + tall-marble occlusion check; collision/sorting walk-test
(foot-boxes only); combat spaces checked for sightlines/chokepoints/
escape; heatmap dead-time; real-Blazium-renderer capture inspected
internally (sent to Neonyne only on ask).

## 6. Docs update proposal (9 — none applied by this prep)

Apply only when coordinator authorises C2 paper work; canon
(`gdd-canon.md`) needs **no changes** for Ch.2 prep — everything above
traces to existing canon. Handoff doc 06 remains canonical roadmap;
mirror second; Docs Space updated after doc changes (standing rule).

| # | Target | Proposed update |
|---|---|---|
| D1 | Doc 06 §7 C2 | Replace OUTLINE-ONLY stub with brief pointer: asset ledger 76/80, POI +12, tickets C2-CODE-01…18, acceptance unchanged. Only at C2 authorisation — until then keep OUTLINE-ONLY + add prep-report reference line |
| D2 | Doc 06 §6.2 | Record sanctuary disposition (Banner Road demote vs grandfather) + enemy role→family mapping (Q-0) — both block honest C2 cap claims |
| D3 | Doc 06 AB-2 | Attach completed Skill 2/3 progression spec when ticket 01 lands; note Dual S2/S3 timing vs C1 balance |
| D4 | Doc 03 | Add Cinder ally-protection contract + falling-masonry hazard language once ticket 06 prototypes (mechanics detail, no canon change); correct any "shield" wording that implies Elyra-only |
| D5 | Doc 02 / 01 | No story/lore changes. Optional: cross-reference Gate-Widow aftermath world-states + Tomas quest window in chapter outline margin (traceability only) |
| D6 | Code headers | Fix stale comments: `shard_forms.gd` "spec-stub" vs CombatKit reality, `combat_kit.gd` "integrator: preload…" (already integrated in Elyra), `elyra.gd` form notes. Prevents next audit re-deriving A2 |
| D7 | `ruinlight-design/story-asset-list.md` | Add Ch.2 pointer to `ASSET_LIST_CH2.md` + counts; keep planning-list status label |
| D8 | Eclipsia Docs Space | Refresh after D1–D3 land (roadmap lives in Docs; no separate Roadmap Space) |
| D9 | Final Assets Space | Nothing added — no Ch.2 asset is final/production; placeholder form art never enters Final Assets |

## 7. Open decisions / risks (for coordinator, not Neonyne spam)

1. **Cinder-beat failure rule** (§5.2) — retry-volley vs other; must keep
   canon success + limit lesson. Writer/coordinator decision at brief.
2. **Sanctuary disposition** (B3/ticket 16) and **enemy family mapping**
   (Q-0) — cap honesty blockers, paper decisions.
3. **AB-2** — Emberfall/Forgeheart reachability inside Ch.2 vs Arc I;
   asset priorities U2/F1 assume icons/VFX ready, unlock timing may lag.
4. **World extension vs streamed cell** — evidence decision (ticket 13);
   pinned Ch.1 anchors + save contracts are the constraint.
5. **Chapter-advance point** — when `chapter` becomes 2 and Ch.1 text
   retires in live play; interacts with late Second Bowl aged pass.
6. Risk: Ch.1 art/cap overrun (116-entry list vs ≤100) must not be
   "solved" by borrowing C2's 4 contingency silently — borrowing names
   its repayment chapter (doc 06 §6.2 ledger rule).

## 8. Validation / evidence statement

Completed: canon/handoff/master read; Ch.2 asset list (63 entries, lore
look + variations + key colour + priority per entry); code gaps audit
(read-only, file evidence); 18 prep tickets; greybox plan; 9 docs
proposals. Not run: no code executed, no tests, no renderer capture, no
art generated, no dialogue drafted, no docs/canon edited, nothing
published. Counts above are counted from the asset list rows and this
report's tables. Next highest-value prep (paper, Ch.1-safe): AB-2 spec
(ticket 01) + Q-0 family mapping + sanctuary disposition.
