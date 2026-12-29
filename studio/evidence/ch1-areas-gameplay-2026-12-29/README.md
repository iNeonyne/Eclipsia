# Chapter 1 areas — gameplay flow first (candidate, 2026-12-29)

Status: **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.**
Planning evidence only. **No map built** — Unity editor not yet verified
(G0). Grey, no textures, simple layout, open isometric, soft gating/no
borders, simple 3D placeholders only, no mob/character models until user
says. Layout schematic is support; gameplay flow is the deliverable.
Method: Playbook 147 §3A (place sheets) + 148 (spine/bubble/soft gating/
streaming/QC). Canon staging reconciled from
`story/content/dialogue/chapter1-dialogue.md` header + GAME-FORMAT.md:
wake → first fight → found by Nia/Maren → first sanctuary (Dawnbrand
resonance) → naming → remnant boss → Alba meal/register → quiet close.
Playbook Gate (3) = causeway threshold before boss; Resonance (5) =
road-opening beat after boss. Where sources conflict, flagged §9, not
silently resolved.

## Images (numbered)

1. `1_bubble_graph_numbered.png` — bubble graph, spine 1–6, branches A–E,
   travel seconds, gate types.
2. `2_topdown_schematic_numbered.png` — grey top-down schematic, north,
   scale bar, districts/landmarks. **Schematic, not in-engine, not old map.**
3. `3_gameplay_flow_numbered.png` — player verbs per area.

Regenerate: `python3 make_images.py` (PIL, DejaVu).

## 0. Global gameplay rules (all areas)

- **Controls (POCO touch, 146 §6G):** left dynamic joystick; right
  Attack / Dash / Skill / Interact; Pause corner; ≥48 dp targets; one
  Input System action map shared with bridge/gamepad/rebinds. Editor
  mouse ≠ device proof.
- **One new verb/system per beat maximum** (148 §2). Tutorial is
  in-world (companions, shrine, telegraphs), no manual walls of text.
- **Companions Nia+Maren:** non-combat presences, call warnings, never
  in danger, never a fail state, never block player route/doors
  (talk-freeze/sidestep). Placeholder bodies; dialogue/portraits 2D-kept.
- **Combat:** soft auto-aim melee; RED telegraph shape+colour readable
  through fog/grey; dash is dodge/burst, never sustained travel
  (move 4.5 m/s). Danger bands rise along spine; no enemy spawns on
  sanctuary/respawn or inside town safe space.
- **Save/death:** autosave never mid-aggro (deferred, flushed when
  clear); death → last sanctuary, story/crystal/bestiary progress kept,
  boss resets full and stays defeated once beaten. Seeded test save
  per beat (146 §6H).
- **Soft gating only:** sealed interactables walk-around-able + refusal
  dialogue, danger bands, honest geography. Zero invisible walls,
  zero story-flag load gates, zero "area locked" popups. Early visits
  to later places fire defer dialogue only (GAME-FORMAT early_*).
- **Objective text** names landmark + direction, not only a marker.
  Markers-off test must pass: next landmark visible from each beat.
- **Playtime target (candidate tuning, not canon):** spine first run
  25–35 min incl. dialogue; +branches 40–60 min. Pure travel spine
  ~178 m ≈ 40 s — beats, not walking, fill the chapter. Any pure-travel
  stretch >60–90 s with no decision = shrink/loop/add beat (148 §1.4).

## 1. Bubble graph (edges)

| Edge | Dist / pure travel | Gate / beat on the edge |
|---|---|---|
| 1 Crater → 2 Sanctuary | ~41 m / ~9 s | Found dialogue at rim exit; companions lead |
| 2 Sanctuary → 3 Gate | ~29 m / ~7 s | Naming choice before causeway fight |
| 3 Gate → 4 Remnant | ~31 m / ~7 s | Companions stop at arena edge |
| 4 Remnant → 5 Resonance | ~31 m / ~7 s | Boss outro, autosave after, calm walk |
| 5 Resonance → 6 Briarford | ~46 m / ~10 s | Road opens (visible change); rooftops sightline |
| 5 → 2 shortcut | ~95 m / ~21 s | Opens after resonance; return shorter than first trip |
| A Millow ↔ 6/ford | branch | Second Bowl carry route, loop/rejoin, no spine flag |
| B Veywatch ↔ 6 | branch | Scouts/register defer; no required flag |
| C Banner Shrine ↔ 3/4 | branch | Optional fight/inspect, rejoins ahead |
| D Graves ↔ 1/2 | branch | Inspect/lore; Names Tomas Sold hook |
| E Corruption ↔ 4/5 | branch | Danger band, reward, never required power |

Streaming seams at beats, not mid-route: Gate (3), Resonance (5), town
edge (6). 64 m planning cells, Addressables remote catalog before
first build (146/148 §5). Never unload arena/sanctuary/active quest.

## 2. Per-area gameplay + place sheets

### 1 — CRATER (38×30 m) · verbs: MOVE → ATTACK → DASH
- **Feeling/landmark:** arrival, wrongness. Primary: broken rim
  silhouette; secondary: battlefield scatter/banner poles. Cold light,
  thin fog in bowl, route out reads in grey. No floating crystals.
- **Flow:** wake cutscene (skippable, state-safe) → joystick move
  tutorial in wide clear bowl → optional inspect (helmet/field objects,
  Elyra internal lines) → **solo Remnant Soldier** (frontline) rises:
  attack + soft aim taught → its RED telegraph teaches **dash dodge**
  → second enemy only after dash proven (pair max, no pack) → reach
  rim exit → **found dialogue**: Nia+Maren, "not hostile", herbs/
  sanctuary hook. Quest: survive tutorial / reach battlefield edge.
- **Placement:** spawn west facing sanctuary light (east); dash lanes
  prop-free; solo fight SE of centre; Nia/Maren at east rim exit, off
  route line until trigger. Enemies: Soldier ×1 solo, then ×2 max.
- **Fail states:** death here → respawn at spawn/sanctuary anchor with
  tutorial flags kept (no re-wake cutscene). Wedge in scatter = FAIL.
- **Proof:** fresh save, markers off, player finds rim exit by light/
  road; solo kill without damage-lock; dialogue fires once.

### 2 — SANCTUARY / DAWNBRAND (26×22 m) · verb: INTERACT / REST
- **Feeling/landmark:** safety, first warmth. Primary: shrine light
  pool (white = sanctuary); clean stone, low corruption. Exactly
  1 sanctuary in Ch1 (148 §2).
- **Flow:** companions lead in → shrine resonance cutscene: light
  answers, cracked shards brighten, **Dawnbrand resonance unlock**
  (settled trigger: sanctuary/relic/remnant resonance, NOT protecting
  Nia — older quest JSON saying "protect Nia" is stale, §9) →
  **naming choice** ("Accept the name" → Elyra) → sanctuary tutorial:
  heal / crystal repair / save / skill management; fast travel one
  line (discovered sanctuaries only, only one exists) → optional
  companion/object dialogue → exit east, Gate arch in sightline.
- **Placement:** shrine centre-north, rest point clear of aggro;
  Nia/Maren staged off route; **zero enemies inside**, aggro resets
  at boundary. Respawn anchor here for rest of chapter.
- **Proof:** rest/save/load round-trip; unlock + naming flags persist
  across death; re-interact shrine = warm repeat line, no re-cutscene.

### 3 — GATE / CAUSEWAY (20×16 m + causeway) · verbs: INTERACT + SKILL
- **Feeling/landmark:** threshold, commitment. Primary: gate arch
  framing road; Remnant arena visible through arch mouth. Framing
  device, not a wall.
- **Flow:** sealed arch interact → refusal/inspect dialogue explains
  seal → **walk-around route** (soft gate proof) → causeway ambush:
  Husk Runner (rusher, line attack) first alone, then Pool Acolyte
  (caster, target circle) — one new archetype at a time → **Dawnbrand
  Skill trial** on ambush remnant (fixed Radiance, own cooldown) →
  hit-to-reveal **analysis** prompt; bestiary opens only outside
  combat → Maren examines fallen enemy (learning-the-enemy beat) →
  optional ruins object dialogue (wooden horse) / Nia conversations.
- **Placement:** arch centre, walk-around gap both sides honest;
  ambush spawns ahead on causeway, never behind player at seal;
  companions at gate edge calling warnings. Brute (bruiser) NOT here
  — reserved branch E / later, keep tutorial load low.
- **Proof:** player can walk around seal without flag; refusal line
  plays; ambush telegraphs readable grey; bestiary locked in combat,
  open after; no autosave mid-aggro.

### 4 — REMNANT ARENA (Ø32 m) · verb: BOSS COMBAT
- **Feeling/landmark:** threat. Primary: Corrupted Remnant silhouette
  + banner/ruin backdrop; purple corruption = danger only; flat clear
  telegraph floor, dressing pushed to rim.
- **Flow:** boss intro dialogue (Maren: left side drags, cut where
  corruption gathers) → Phase 1: melee + spear-rib RED circles with
  dodge window, never under companions → **66% Phase 2:** Banner Lash
  wide sector, core exposed seconds = Dawnbrand window (taught, **not
  required** for victory; shard melee still works) → **33% Phase 3:**
  faster chains, same telegraph language, no new unreadable shapes →
  outro: shrine light steadies, memory fragment, autosave after.
- **Placement:** entrance/exit both visible; no props in dodge lanes;
  Nia/Maren outside arena edge, vocal, untargetable; boss aggro
  isolated from ambient spawns. Phase visuals = parts/material states
  planned from start (sprite-era phase art was unbound — do not repeat).
- **Fail states:** death → sanctuary, boss full reset, progress kept;
  victory persistent across rest/reload. TTK target candidate
  90–150 s first clear (tuning, prove on device, not canon).
- **Proof:** scripted + human kill; telegraphs readable at game size
  grey; companions never hit/block; no wedge on rim props.

### 5 — RESONANCE GATE (22×18 m) · verb: ACTIVATE / OPEN (no new verb)
- **Feeling/landmark:** wonder, mechanism. Primary: white/blue crystal
  gate structure, ring/echo motif; sparse gold interactable. Distinct
  from sanctuary white and corruption purple.
- **Flow:** calm post-boss walk → resonance interact (same Interact/
  Skill language, sound cue) → **visible world change:** gate opens,
  road to Briarford clear, **shortcut back toward sanctuary opens**
  → rooftops/shrine sightline names next destination → optional
  corruption pocket (E) branch from here.
- **Placement:** crystal gate centre, interact point clear; shortcut
  path north loop; no enemies on first activation (calm beat), danger
  band only inside branch E.
- **Proof:** gate state persists save/load; shortcut walk 5→2 no
  teleport/wedge; early arrival before boss = sealed + refusal, walk-
  around geography honest, meal flags cannot fire early.

### 6 — BRIARFORD (72×58 m) · verbs: EXPLORE → MEAL → CLOSE
- **Feeling/landmark:** lived-in town, home. Primary: shrine terrace
  over roofs; secondary: plaza well/banner pole, market, ford.
  Dark banners + small red cross civic identity; house/inn/shop/barn
  never identical boxes; warm lamps/windows guidance (colour later).
- **Districts:** plaza/well (arrival read), market, inn/Alba kitchen
  (meal hero interior), shop, barn/orchard edge, ford, well-house,
  shrine terrace.
- **Flow:** arrival plaza → free explore, NPC routes, talk/inspect →
  **Alba first meal** (gated naming + remnant done; early visit =
  defer dialogue, Alba does not speak before meal) → soup dialogue,
  first food, **register** ("Elyra. Just Elyra.") → recipe promise →
  **night close:** roof/door/bed, autosave, chapter-complete state →
  post-close free roam + optional Second Bowl opens.
- **NPC placement:** Alba inn/kitchen door; Nia/Maren escort then town
  staging; ambient 6 detailed (Shrine Keeper, Guard Captain,
  Innkeeper, Scout Cartographer, Smith, Messenger Boy — unnamed/
  non-canon, do not name without ruling) on short readable routes;
  villagers ×3 variant kit; Millow Repairer + Ford Trader are branch
  speakers, not town blockers. Nobody in doorways/arena lanes/
  streaming boundaries; talk-freeze/sidestep everywhere.
- **Enemies:** none inside town safe space. Ford edge = Second Bowl
  route danger pocket only, outside safe radius.
- **Proof:** meal fires once, skip-safe, quit-mid-close recovers via
  Alba; register flag persists; NPC routes 5 min no player block;
  plaza worst-view draws/tris/FPS on POCO or NOT RUN.

## 3. Optional branches (never required, loop/rejoin)

- **A Millow — The Second Bowl** (after meal, `flag_first_meal_done` +
  `flag_region_west_open`): take Alba's pot → **carry** (no dash while
  carrying) → deliver bowl Millow repairer family → deliver bowl Ford
  trader camp → **push** repaired cart home → **sit/eat** shared table
  (skippable after first). No fail/timer; dropping pot returns it to
  Alba; completion persists shared table + cart parking + family meal
  placement. Reward: soup codex + visible table. Early Millow visit
  changes nothing.
- **B Veywatch:** scouts/register post; early solo/escort defer
  dialogue; observation/landmark branch, no spine flag, retired
  register quest not built.
- **C Banner Shrine:** optional inspect + contained fight (Banner
  Warden shield sector candidate — archetype unassigned, ruling owed
  before spawn use); reward material/lore, rejoins ahead.
- **D Graves:** inspect rows, Names Tomas Sold hook (track ruts,
  investigate 3 rows, confront scavengers scatter, no kill required);
  Grave Mite swarm candidate only if archetype assigned.
- **E Corruption pocket:** danger band above spine (Brute slam circle
  candidate), crystal/repair reward, never required power; exit
  always visible, no lock-in.

Branch rule: reward = knowledge/material/world change, never spine
flag, never meal/close gate, never required power.

## 4. Quest/dialogue beat map

| # | Quest beat | Area | Player action | Flag out |
|---|---|---|---|---|
| Q1 | Awakening | 1 | move/attack/dash, reach rim | tutorial done |
| Q2 | Found + A Name | 1→2 | dialogue, accept name | named |
| Q3 | First Sanctuary | 2 | rest/save, Dawnbrand resonance | sanctuary + unlock |
| Q4 | Causeway/Gate | 3 | interact, ambush, skill, analysis | gate passed |
| Q5 | Remnant of the Field | 4 | boss phases | remnant broken |
| Q6 | Resonance road | 5 | activate, shortcut | region west open |
| Q7 | First Meal/Register | 6 | eat, register | first meal done |
| Q8 | Chapter Close | 6 | sleep, autosave | chapter complete |
| S1 | Second Bowl (opt) | 6→A→ford→6 | carry/deliver/push/sit | table persists |
| S2 | Names Tomas Sold (opt) | D | track/investigate/confront | graves restored |

Dialogue nodes exist as Ink/JSON candidate (`ch1_wake`, `ch1_found`,
`ch1_sanctuary`, `ch1_naming`, boss intro/outro, `ch1_briarford`,
`ch1_close`, early_* defer). Unity: Yarn `.yarn` in git, node naming
`ch1_<scene>_<beat>`, localisation IDs from first line (146 §6G);
quest flags only via declared commands mapping to save schema.

## 5. Enemy/NPC placement summary

Enemies (production archetypes): Soldier frontline (1 solo, 3 pack),
Husk Runner rusher (3), Pool Acolyte caster (3), Battlefield Brute
bruiser (E branch only Ch1), Corrupted Remnant boss (4, 66/33%).
Unassigned identities Grave Mite / Banner Warden / Standard Remnant:
**no spawn until archetype ruling** — candidate branch use only above.
Story-pack names Hollow Soldier/Ash Hound/Plaza Wraith ≠ shipped ids;
shipped ids are production list, arc1 names proposals.

NPCs: named Nia, Maren Holt (he/him), Sister Alba, Millow Repairer,
Ford Trader; ambient detailed 6 unnamed; villagers 3. All placeholder
bodies in grey; no character models until user says.

## 6. Unity grey rebuild brief (after G0 editor verified)

- Scenes area-prefixed: `Ch1_Crater_Grey`, `Ch1_Sanctuary_Grey`,
  `Ch1_Gate_Grey`, `Ch1_Remnant_Grey`, `Ch1_Resonance_Grey`,
  `Ch1_Briarford_Grey` (or one scene + Addressables cells — integrator
  decides, seams at 3/5/town edge either way). One Muse per scene/
  prefab; integrator owns main scene/ProjectSettings/Packages/
  Addressables/Input (137 §9). Never hand-edit Unity YAML; `.meta`
  travels with assets.
- Assets: 59 M2 GLB candidates via **glTFast**, shared grey materials
  per role (146 §6G palette, no per-object variants), `_LOD0/1/2` +
  `_COL` naming, simplified colliders, NavMesh baked+checked.
  Per-place mesh shortlist: 1 cliff_rock/rock/boulder*/banner_pole/
  broken_wall; 2 shrine_stone/altar/lamp_post/path_stone; 3 gate/
  gatehouse/broken_arch/arch_ruin_variant/pillar; 4 banner_pole/
  ruin_wall/column_fallen/crystal_cluster (rim only); 5 crystal_cluster/
  arch_ruin_variant/pillar/platform; 6 house/inn/shop_front/barn
  (variety fix owed), market_stall/counter/crate_variant/barrel_variant/
  cart/well_house/well_accessories/fence/signpost_variant/lamp_post/
  tree/oak/pine. *Weak identities bush/hay/door/tree/boulder/fern/
  flowers/vine = fix lane pending, judge vs place sheets, ≥90% QC.
  Old different models = variants, keep, never delete to tidy.
- Systems order (proof slice first): contracts/save schema → player
  move/dash/attack + touch → camera iso → dialogue Yarn → sanctuary/
  save → enemy archetypes/telegraphs → boss → quest flags → NPC
  routes → Addressables update + rollback → bridge screenshot/get_state.
- Budgets (BOUNDARIES single-source): draws design ≤120 / target
  ≤150 / ship-block >300; 60 FPS design, stable 30 floor proof;
  visible tris ≤250k pre-shadow; report PSS/draws/tris/frame time on
  POCO or NOT RUN. Worst views = far whole-route + plaza, not close-up.

## 7. Proof criteria (PASS/FAIL/NOT RUN per leg)

1. Bubble graph + numbered schematic current with build. [this doc]
2. Spine walk 1→6 bridge/scripted, no teleport, max step recorded,
   zero wedges; branch walks + 5→2 shortcut; markers-off landmark
   check each beat. NOT RUN (no Unity build).
3. Fresh-save quest spine Q1→Q8 to meal/close, no soft-lock; early-
   visit defer dialogue at 5/6/A/B; meal skip/quit recovery. NOT RUN.
4. Combat: solo→pack→boss telegraph readability grey at game size;
   death→sanctuary loop; autosave never mid-aggro; boss persistence.
   NOT RUN.
5. NPC routes 5 min no block; sanctuary respawn safe; town safe space
   enemy-free. NOT RUN.
6. Streaming seams at beats, no thrash; Addressables small update +
   deliberate bad-patch rollback without reinstall/save loss. NOT RUN.
7. Worst-view FPS/draws/tris/memory on POCO X6 Pro; touch controls
   device proof; listening; fresh-player playtest. NOT RUN.
8. Same-angle screenshot set numbered by date+build (far, plaza,
   arena telegraph, dialogue/HUD, landmark sightlines); independent
   QC rerun (maker ≠ QC); **user look/feel/layout verdict** — final.
   NOT RUN.

Candidate ≠ done. 100% only validator + review + integration + user
verdict. Gate 1A stays 0/18 until legs actually pass in Unity/device.

## 8. Open rulings / conflicts (do not silently resolve)

1. **Dawnbrand trigger:** settled resonance (sanctuary/relic/remnant),
   not protecting Nia; `quests.json` Q3 still says protect Nia — stale,
   sync owed. Cinder Halo Ch2 keeps first protection choice.
2. **Weapon presentation:** dialogue staging has Dual Blades assemble
   at sanctuary; user rule current MC no weapon / daggers parked.
   Gameplay attack/skill placeholder vs visible blades = user ruling.
3. **Gate/Resonance canon:** playbook layout beats vs story scenes
   (village ruins/causeway). This doc maps Gate=causeway threshold,
   Resonance=post-boss road opening — candidate mapping, writer/user
   confirm before building dialogue around it.
4. **Unassigned enemies** Grave Mite/Banner Warden/Standard Remnant
   archetype + spawn role; ambient NPC naming; Millow/Ford portraits.
5. **Halo canon** full→damaged→break vs broken segmented candidate —
   concept sheets label state, never resolve silently (147 §2).
6. **Maren suspicion** only, not certain recognition; exact reveal
   timing unresolved in story draft.

## 9. Sources

Playbooks 147 §3A, 148, 146 §6G/§6H; story dialogue header +
GAME-FORMAT staging; side-quests Second Bowl/Names Tomas Sold;
npc-enemy-mesh-needs cast/enemy lists; M2 59 GLB inventory on disk
`game/assets/models/m2_ch1/` (59 verified 2026-12-29). No map built,
no assets/code touched, no push/APK.
