# Role 03 — Level / Town Design (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: level/town layout and playable space; coverage 69, 72, 73, 75, 79, 80, 85, 87, 89–91, 95, 97, 99, 102, 107, 111. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this role; unblock = body evidence.

**Project frame (brief):** Eclipsia — HD-2D dark-fantasy action RPG:
detailed 2D cast (256×384, PB-D1) in a 3D isometric town
(Blender-authored town/props, never a 3D cast), Blazium/Godot,
mobile-only Android, built by an agent team.
**Topic workflows:** `../06-level-town-design.md` (craft detail),
`../01-godot-3d-isometric.md` (camera/engine), `../07-combat-design.md`
(encounters), `04-gameplay-combat.md` (this folder, the sister role).
**Number discipline:** **(L)** locked Eclipsia rule, **(S)** sourced starting
point to tune, **(T)** to-tune placeholder invented for a first test. Never
present (S)/(T) as canon. Locked inputs (topics own the numbers):
telegraph floor **0.45 s**, **≤6 enemies alive**, attack-token pool
**1 Ch1 / 2 standard / 3 late** (07/17; ≤3 telegraphs is the
separate ceiling), boss phases **66% / 33% HP**, weapon = **Dual
short pure-crystal daggers, separate combat-only layer, idle
hidden, 0 floating crystals** (LEDGER D24/D26; Sword/Scythe +
12-shard assembly paused/spec-ready, no chapter schedule) —
**Ch1 kit = Dual + Dawnbrand only** (49/70). **No borders (D28):**
sealed gates are walk-around-able; gating = `sealed_by_story`
interactable locks + quest refusal + band scaling only, never a
border/wall ring or story-flag load gate; streaming is
proximity-only. No hard RAM cap (D27 guides, BOUNDARIES).
**Maker ≠ QC.** The agent who builds a level never passes its own gate.
Independent QC, integrator, and Neonyne gates (publish / canon-identity /
device verdict) sit outside this role.

---

## 1. Purpose

Own the **playable space**: every town, route, arena, dungeon room and vista
the player traverses, from one-sentence identity to a dressed, navigable,
performant scene that independent QC can pass.

A level designer does not design a place; they design a *sequence of
experiences* and build a place that reliably produces it (GameDesign.gg, S).
For Eclipsia that sequence must satisfy four contracts at once:

1. **Readability contract** — from the fixed isometric camera, within 1–2 s of
   seeing a space the player can answer: *where can I go, what can hurt me,
   what matters here* (S).
2. **Place contract** — a town reads as a lived-in settlement with a reason to
   exist (livelihood → support jobs → buildings → routines), not props on a
   flat grid.
3. **Combat contract** — every fight pocket is sized from dash/telegraph
   metrics, keeps exit lanes clear, and makes the ≤6 / ≤3 caps (L) feel
   generous rather than cramped.
4. **Production contract** — layout is proven in greybox before art money is
   spent; art dressing never breaks the greybox's readability, navigation, or
   mobile frame budget.

If a beautiful level produces the wrong experience it has failed; an ugly
greybox that produces the right one has succeeded and merely is not dressed
yet (S). This role is judged on the experience evidence, not on screenshots.

### What this role is not

- Not environment art: it specifies masses, silhouettes, districts and
  storytelling beats; Blender/prop/texture roles author final assets.
- Not systems design: it consumes verbs (dash, Dual daggers, skills) defined by
  gameplay/combat; it does not invent new mechanics to fix a layout.
- Not narrative writing: it stages beats and reserves nodes for them; writers
  own dialogue/canon.
- Not its own QC, and not a publisher: no push/release/APK/distribution
  without explicit Neonyne approval.

---

## 2. Responsibilities

### 2.1 Own end-to-end (accountable)

| Area | Accountable for |
|---|---|
| Area identity | One-sentence identity, one new idea per area, beat sheet (8–15 beats, S) |
| Spatial structure | Node graph, critical/golden/optional paths, loops, shortcuts, diegetic gating |
| Metrics compliance | Every distance derived from the locked metrics block (speed, dash, capsule, camera footprint, reach, telegraph radii) |
| Greybox | Playable blockout at true scale, collision, stairs/ramps, landmark silhouettes, spawn/ingress/interact markers |
| Town life design | Functions, owners, NPC routine anchors/paths, activity layering, environmental-storytelling list, story-state variants |
| Combat-space design | Arena size/shape, ingress staging points, safe pocket, exit lanes (with role 04) |
| Readability | Landmark hierarchy, guidance layering, visual-language consistency, occlusion (south-edge) safety, squint test |
| Navigation | Navmesh bake inputs, routine/patrol path validation per story state |
| Playtest loop | Naive-tester protocol, timestamped observations, layout fixes, decision log |
| Handoff quality | Annotated blockout spec the art roles can build from without guessing |

### 2.2 Contribute (consulted, not owner)

- Encounter composition/tuning (role 04 owns; this role owns the space it
  happens in).
- Asset list per district (prop/character roles own production; this role
  states count, silhouette, footprint, function).
- Lighting/atmosphere intent (art owns execution; this role states what must
  read: safe vs. danger, landmark pull, telegraph visibility worst case).
- Performance: layout-level culling/streaming structure (occlusion built into
  layout — corners, elevation, interiors — because it cannot be added to a
  finished open plan, S); perf role owns budgets/profiling.
- Quest/dialogue placement (writers own text; this role owns where bodies
  stand and cross).

### 2.3 Authority and escalation

- May move/resize/cut greybox geometry freely before the greybox-exit
  check (Step 7; not an art-QC gate, PB-D14); after it, layout
  changes need integrator sign-off because they invalidate
  dressed assets and navmesh.
- Must escalate, not silently decide: canon/identity changes (e.g. what
  Briarford *is*), new mechanics needed to make a space work, deleting
  canon/unique source, anything publish/send/spend.
- Must stop and report when metrics change upstream (movement/dash/camera):
  a small controller tweak is a level audit (S).

---

## 3. Inputs

Do not start geometry until these exist or are explicitly marked missing.
Missing input = write the assumption as (T) in the brief and flag it in the
report; never bury it in geometry.

| Input | From | Form it must arrive in |
|---|---|---|
| Chapter/area brief: story beats, entry/exit, target duration | Planner / writers | Node list of beats, not prose only |
| Player verbs on entry vs. exit (dash? Dual/Dawnbrand skills unlocked? — paused Sword/Scythe gate nothing, D26) | Gameplay/combat (04) | Verb list + metrics block values |
| Metrics block: run speed, accel/turn, dash distance/duration/cooldown, capsule, step height, interact radius | 04 | Measured numbers, versioned; a walkable metrics room scene |
| Camera rig: orthographic size, pitch/yaw, visible ground footprint | Engine/camera owner | Locked rig (BOUNDARIES PB-D7; screen slope is never a camera pitch) |
| Enemy roster + telegraph shapes/radii per archetype | 04 | AttackData radii; ≤6/≤3 caps (L) |
| Cast/NPC list with homes, jobs, relationships | Writers | Per-NPC function + routine intent |
| Art direction: district palettes, heraldry, danger language, asset kit list | Art lead / prop role | Visual-language table (what colour/shape means what) |
| Performance budget: target device, frame budget, draw-call/instancing limits | Perf/release role | Numbers, not "make it fast" |
| Canon constraints | `gdd-canon.md` / studio contract | e.g. corruption never in Briarford plaza; white crystal = Elyra/sanctuary only |

**Input quality gate:** if verbs/metrics/camera are unlocked, this role
delivers brief + graph + beat sheet only, and labels any greybox
*provisional — metrics not locked*. Building dressed geometry on unlocked
metrics is an anti-pattern (§9).

---

## 4. Outputs

Every output is a file/scene another agent can pick up cold. Chat claims are
not outputs.

| # | Output | Contents | Done when |
|---|---|---|---|
| O1 | **Area brief** (1 page) | Identity sentence, one new idea, verbs in/out, beats, functions, entry/exit graph, duration + intensity sketch | Reviewer can state the area's idea in one sentence |
| O2 | **Node graph + beat sheet** | Nodes/edges, critical vs. golden vs. optional paths, loops, gates, combat pockets, 8–15 beats (S) | No dead end without payoff; return trip designed |
| O3 | **Greybox scene** (Blazium/Godot) | True-scale primitives/CSG, collision, landmark silhouettes, markers (spawn, ingress, interact, routine anchors), flat grey + one interactable accent | Playable start→finish in-engine, gameplay camera, no noclip/teleport |
| O4 | **Metrics compliance note** | Which metrics-block version sized which distances; off-grid exceptions marked loud | Every distance traces to the block |
| O5 | **Town-life spec** | Building→function→owner table, routine anchor table (named anchors, not raw coordinates, S), activity layers, storytelling prop list per node, story-state variants | Routines cross at nodes; every usable place has an everyday function |
| O6 | **Combat-pocket spec** (per fight) | Arena bounds, ingress order/points, safe pocket, exit lanes, max alive/telegraphs vs. caps (L) | Role 04 can author EncounterData from it without asking |
| O7 | **Playtest log + decision log** | Tester timestamps (hesitations, wrong turns, beat times), fixes made, before/after note per layout change (S) | Structural issues either fixed or explicitly accepted with reason |
| O8 | **Art handoff spec** | Annotated blockout: district silhouettes/materials, landmark hierarchy, what must not move, occlusion constraints, asset counts/footprints | Art role can dress without redesigning layout |
| O9 | **Dressed-scene verification** | Post-art squint test, occlusion walk, navmesh bake + path test per state, perf spot-check result | Readability survived dressing; evidence attached |
| O10 | **Gate report** | PASS/FAIL/NOT RUN per §8 gate with evidence links (scene path, capture, log) | Independent QC can re-run the checks |

File hygiene: greybox and dressed scenes are separate; never dress the only
greybox copy. Routine anchors are named (`forge_anvil`-style) and owned by
level design so moving a building does not break schedule rows (S).

---

## 5. Workflow

Core loop per area: **Brief → Graph → Greybox → Playtest → Fix →
Greybox-exit check → Dress → Verify → QC.** Iterate greybox↔playtest many times; changing a grey
box is minutes, changing a finished set-piece is days (S).

### Step 0 — Brief before editor
Write O1. Name the one new idea; if you cannot, the area does not have one
yet (S). Sketch the intensity curve as a rising sawtooth (build → spike →
release; troughs are where players think, loot, process story — cutting them
makes a level exhausting, S). Teaching order: introduce → develop → twist →
conclude; show a thing from safety ~3–8 s before asking the player to act on
it (S).

### Step 1 — Lock metrics, build/refresh the metrics room
Confirm metrics-block version with role 04. The metrics room physically
contains every measurement (door widths, dash gap, telegraph radii rings,
camera footprint) to walk (S). Grid discipline: one base unit (e.g. 1 m with
0.5 m halves, T), snap everything, fixed doorway-width set, off-grid marked
loud (S).

### Step 2 — Graph before geometry
Draw nodes/edges (O2). Check: critical path legible, ≥1 loop, dead ends pay
off or are cut, gating diegetic with the reason visible before the block,
combat pockets are nodes with ingress + safe pocket. Urban structure first —
paths, edges, districts, nodes, landmarks (Lynch, S); urban functions
(commerce, housing, transport, culture, food/water, health) are the most
important thing to get right in a believable town (S).

### Step 3 — Greybox
Untextured primitives at true scale; CSG fine for prototype, replaced/baked
for production (S). Place terraces, building masses (silhouette only),
collision, stairs/ramps, landmark silhouettes, markers, routine waypoints.
Play **in-engine with physics + gameplay camera**, never judge from editor
top-down (S). Walk every street both directions; at every node run the 1–2 s
test. Small level playable within a day is the sourced heuristic (S) — if
greybox takes longer, scope or metrics are wrong; report it.

Isometric specifics while greyboxing:
- **Occlusion is a design bug.** Tall masses north/west/east of play space;
  south edges low (fences, stalls, hedges) or fade/cutaway. Walk the south
  edge of every building.
- **Footprint readability:** an object's base and its occupied ground must
  read at normal play size before surface detail (S).
- **Verticality needs a visible riser** (steps, terrace wall, ramp) + contact
  shadow cue; a flat colour change does not read as a level change.
- **Secrets reward observation:** every secret has a tell visible from a
  normal route; only the reward is hidden, never the route's existence.

### Step 4 — Town-life pass (still grey)
Assign function + owner + routine anchors per building (O5). Schedules as
data slots (NPC, day set, start, named anchor, activity, priority), layered
overrides (story > event > routine) instead of branching scripts (S). Decide
what schedules are *for* first — ambience (low fidelity, fake offscreen),
access gating (medium, must be legible), or puzzle (high, exact) (S); Eclipsia
towns are ambience + light gating (T). Layer simultaneous activity (work +
delivery + children + patrol); stagger so time-of-day/story state changes the
town. Environmental storytelling: wear on the used route, shuttered shop,
repairs, offerings — subtle, uncaptioned (S).

### Step 5 — Combat-space pass (with role 04)
Per pocket (O6): arena sized from dash + telegraph radii; cover spacing ~one
dash apart produces movement, further apart produces camping (S); ingress
staged, not everything at once; safe pocket in longer fights; telegraph
markers readable on this ground, in this lighting, worst case (night /
corruption tint / orchard shade); exit lanes obstacle-free, no prop in a door
lane (S).

### Step 6 — Playtest at grey, iterate
Naive tester, silent observation, timestamps not opinions (S): where they
stopped (failed communication), where they went unexpectedly, time per beat
(a beat 10× its neighbour = difficulty cliff), what they say the area is
about vs. the one new idea. Three external testers at grey stage; structural
failure shows on the first player (S). Self-runs first (sourced bar: ≥3 self
+ 1 naive before art, S) — that bar, not Gate A3's external count,
  is the Ch1 greybox-exit leg; external-tester legs are NOT RUN
  until testers are actually recruited/run (27). Fix the blockout, not the player. Log decisions
attached to the area doc (O7).

### Step 7 — Greybox-exit check, then dress (not an art-QC gate; PB-D14)
Nothing textured/lit until §8 Gate role03 A passes. Dress in layers, re-checking
readability after each: ground system (macro terraces/roads → medium paving/
desire lines → micro wear; irregular transitions, object-ground contact —
decorations do not fix flat ground) → architecture (culture-reflecting,
clustered varied silhouettes, not gridded) → props/storytelling → lighting →
ambient motion. Re-run squint + occlusion after dressing.

### Step 8 — States, navigation, performance
Story-state variants (festival / threatened / after) as toggled node groups
on one layout; verify collision + routines per state. Bake navmesh from final
collision with agent radius/height matching the capsule (bake shrinks the
mesh so paths respect body size, S); test NPC/enemy paths per state.
NavigationAgent3D never moves its parent — scripts move the CharacterBody3D
(Godot docs, S) — so path failures are split with role 04, not assumed.
Layout-level perf: instancing for repeated props, culling sanity from the iso
camera, streaming boundaries at natural transitions (gates, elevation,
doorways) planned early (S). A town that only runs in the editor is not done.

### Step 9 — Report
One digest entry: gate table (§8), evidence paths, known cuts/open questions,
what changed since last cycle and why. Honest PASS / FAIL / BLOCKED / NOT RUN;
never present internal checks as chapter readiness.

---

## 6. Checklist (per area, copy into the ticket)

**Readability / navigation**
- [ ] 1–2 s test passed at every node (go / hurt / important) (S)
- [ ] Squint/thumbnail test passed; critical path, threat, objective separate (S)
- [ ] Primary landmark visible from most of the area *and* from return routes (S)
- [ ] Landmarks mutually distinguishable; districts differ in silhouette/material/props
- [ ] Visual language unbroken: danger / interactable / safe-route cues never borrowed by decoration (S)
- [ ] No false affordances (fake doors, gaps, ledges) (S)
- [ ] Guidance layered (light + motion + leading lines + framing) at costly wrong turns; strength scales with wrong-turn cost (S)
- [ ] Return trip is a loop/shortcut, not a retrace (S)

**Town life**
- [ ] Reason to exist stated; livelihood → support jobs → buildings derived (S)
- [ ] Every usable place: everyday function + owner; one memorable shop > four interchangeable (S)
- [ ] Routines are data slots on named anchors; crossings create natural meetings (S)
- [ ] Activity layers overlap; town differs by time/story state
- [ ] Storytelling props per node, subtle, uncaptioned (S)
- [ ] Services findable by landmark + signage (no live minimap in Ch1, 46)

**Isometric / technical**
- [ ] Designed and tested from locked camera rig (pitch/yaw/size in metrics block)
- [ ] South-edge occlusion walk passed for every tall mass; fade/cutaway where needed
- [ ] Height changes have risers + contact cues; footprints read at play size (S)
- [ ] Collision chamfered at street corners; no knee-height snags, no invisible walls where geometry implies passage (S)
- [ ] Doorways comfortably wider than capsule; only fixed doorway widths used (S)
- [ ] Navmesh baked + paths tested in every story state
- [ ] Greybox gate (§8 role03 A) passed before any art (S)

**Combat space**
- [ ] Arena from dash/telegraph metrics; exit lanes clear; safe pocket present (S)
- [ ] Ingress staged; composition mixes archetype questions (with 04) (S)
- [ ] Markers readable worst-case lighting/ground; ≤6 alive / ≤3 telegraphs (L) fits the space

---

## 7. Handoffs

| Direction | Partner | You give | You need back | Failure mode if skipped |
|---|---|---|---|---|
| In | Planner / writers | — | Beats, cast, functions, canon constraints | Pretty town, nowhere for story to happen |
| In | Gameplay/combat (04) | Arena/pocket specs, marker list | Metrics block, verb list, telegraph radii, EncounterData | Arenas sized by eye; unfair fights blamed on combat |
| Out | Environment/prop (Blender) | O8 art handoff: masses, footprints, silhouettes, counts, must-not-move list | Dressed assets at agreed footprint/scale | Art breaks sightlines/occlusion; rework |
| Out | Character/animation | Routine anchors, activity tags, talk radii | NPCs that can perform the activities | Statue NPCs; routines unperformable |
| Out | Audio | Node list: ambience zones, landmark sound cues, danger edge | Cues that reinforce guidance/danger language | Guidance loses a channel |
| Out | UI/UX | Interact points, signage needs, map-node names | Prompts/markers consistent with visual language | Marker-dependent navigation (layout failure, S) |
| Out | Perf/release | Layout structure, instancing candidates, streaming boundaries | Budget verdict on target device | Editor-only town |
| Out | Independent QC | O1–O10 + gate report | PASS/FAIL with reproduction evidence | Maker self-QC (forbidden) |
| Out | Integrator / coordinator | Digest entry, decision log, open questions | Merge order, conflict resolution with parallel areas | Two areas, two metrics versions |

Handoff rule: a handoff is complete only when the receiver can work without
asking what you meant. "See scene" is not a spec; O5/O6/O8 tables are.

---

## 8. QC gates — PASS / FAIL criteria

Gates are binary. FAIL blocks the next stage; NOT RUN is reported as NOT RUN,
never rounded up to PASS. Evidence = scene path + capture/log a QC agent can
reproduce. Internal real-renderer captures are mandatory evidence for visual
claims; mock/concept substitutes never count.

### Gate A — Greybox → Art (all must PASS)
| # | Criterion | PASS | FAIL |
|---|---|---|---|
| role03 A1 | Metrics traceability | Every distance in metrics block (version named) | Any distance sized by eye |
| role03 A2 | Playability | Start→finish in-engine, gameplay camera, no teleport/noclip | Any softlock, snag, invisible wall |
| role03 A3 | Naive testers | ≥3 self-runs + 1 naive tester completed (S); hesitations logged + addressed (external-tester expansion NOT RUN until run, 27) | Fewer, or testers briefed/hinted |
| role03 A4 | Duration | Time-to-complete within ±30% of target (S) | Outside band without accepted reason |
| role03 A5 | One new idea | Stated in one sentence in O1; testers can echo it | Cannot state it / testers describe a different area |
| role03 A6 | Grid | All geometry on-grid; no loud off-grid markers remain | Off-grid geometry unmarked |
| role03 A7 | Readability | 1–2 s + squint tests pass at every node | Any node fails |
| role03 A8 | Combat space | Pockets meet §6 combat checklist; caps (L) fit | Exit lane blocked; no safe pocket in long fight |
| role03 A9 | Known cuts | Cuts/open questions written down | Silent scope loss |

### Gate B — Dressed scene → Integration
| # | Criterion | PASS | FAIL |
|---|---|---|---|
| role03 B1 | Readability survived art | Squint + 1–2 s tests still pass dressed | Art merged path/threat/objective |
| role03 B2 | Occlusion | South-edge walk: player/NPC/telegraph never hidden (or fade works) | Any hidden telegraph/interactable |
| role03 B3 | Visual language | Danger/interactable/safe cues unborrowed; heraldry consistent | Decorative use of danger colour/shape |
| role03 B4 | Navigation | Navmesh baked from final collision; routine/patrol paths pass per story state | NPC/enemy stuck, corner-cutting through geometry |
| role03 B5 | Town life | Routines run unassisted one full cycle; crossings occur; services reachable | Statues, blocked anchors, dead districts |
| role03 B6 | States | Each story-state variant toggles without breaking nav/collision/routines | Variant breaks paths or gating |
| role03 B7 | Performance | Frame budget met on target device class (perf role verdict) | Editor-only performance |
| role03 B8 | Affordance honesty | Everything that looks enterable/crossable is; secrets have tells | False affordance found by QC |

### Gate C — Area done (chapter integration)
- role03 C1: Gates A+B PASS by **independent** QC (maker's own run = NOT RUN).
- role03 C2: Decision log + playtest log archived with the area; metrics version
  recorded so future movement changes trigger re-walk.
- role03 C3: No placeholder geometry/assets remain labelled `production`;
  `blockout / candidate / production` status (58 §11A.1) and Neonyne look
  verdict stated plainly, separately.
- role03 C4: Open issues are tickets with owners, not chat memory.

---

## 9. Anti-patterns

- **Art before layout.** Weeks on a cathedral that plays as an 11-second
  corridor (S). Dressing first makes every fix expensive.
- **Props on a flat grid.** Repetitive, random-looking layout; no spatial
  identity, focal point, circulation, terrain integration. Design districts,
  streets, plazas, transitions before placing assets.
- **Flat ground + decorations.** Ground is a macro/medium/micro system;
  scattering props does not fix it.
- **Identical landmarks / random banners.** Orientation dies either way. One
  civic identity, varied within the family.
- **Designer blindness.** The builder knows where everything is; readability
  failures are invisible to them (S). Naive testers or it did not happen.
- **Marker-dependent navigation.** If it needs an arrow to be navigable, the
  layout is the bug (S).
- **Cutting the troughs.** No release beats → exhausting pacing, story beats
  with no room to breathe (S).
- **South-side occlusion** hiding player/telegraphs behind roofs/trees.
- **Secret with no tell** (wall-hugging) or **tell with no secret** (false
  affordance) — both burn exploration trust (S).
- **Town as facade:** shops with no livelihood, NPC statues, buildings nobody
  would build there. Functions and routines first (S).
- **Schedule over-engineering:** second-accurate simulation where ambience
  fidelity would do; branching condition scripts instead of priority layers (S).
- **Combat pocket as leftover space** between buildings, sized from the editor
  camera instead of dash/telegraph metrics.
- **Movement changed, levels not re-walked.** Metrics version drift silently
  invalidates every arena and gap (S).
- **Self-QC / screenshot-as-proof.** A capture proves it renders, not that it
  plays, reads, or performs.

---

## 10. Eclipsia specifics — Briarford

**Identity (T, for the brief):** Briarford is a ford-and-orchard market town:
plaza and market at its heart, a shrine terrace above it (identity pending LEDGER D4, 95 — shrine ≠ sanctuary), orchard rows feeding
its livelihood, a river ford as its reason to exist, corruption pressing the
east edge — safety and threat readable from one screen.

### District / node plan
| Node | Role | Landmark / identity | Functions |
|---|---|---|---|
| Plaza | Central node, meeting place, quest crossings | Well + banner poles; #14101C banners, red cross (heraldry, PB-D4) | Market stalls, notice board, NPC crossings, festival state |
| Shrine terrace | Primary landmark, vista over town (shrine ≠ sanctuary; identity pending LEDGER D4, 95) | Shrine silhouette above roofs, warm light, steps as leading line | Lore, key dialogue only — rest/sanctuary + Dawnbrand resonance are at the battlefield sanctuary (06 §7.2, 95), never here |
| Orchard | Livelihood district, calm trough, secret space | Ordered tree rows vs. organic streets; press/barrels | Pickers' routines, side quest, hidden-path tell between rows |
| Ford | Edge/transition, reason the town exists, exit to wilds | Water motion/sound, ford-warden post, cart ruts | Travel gate, deliveries, first-combat staging on far bank |
| East edge | Threat edge, corruption gradient | Corruption colour/shape language *only* here; dead trees, motes | Warning beats, patrol post, later-state advance |
| Residential lanes | Housing, routines, storytelling | Varied house silhouettes, gardens, laundry, repairs | Named-NPC homes, overheard lines, small secrets |

Circulation: plaza hub; loop plaza → shrine steps → orchard lane → ford road
→ plaza, so no return is a retrace. Main street widest, banner-lined,
lamp-lit (guidance); residential lanes narrower/quieter (district contrast).
**Corruption never in the plaza** — the plaza must read safe at a glance;
corruption is an east-edge gradient (clean → stained → overgrown) so the
danger language is taught by walking toward it. White crystal is
Elyra/sanctuary only, never generic decoration.

### Beat sheet sketch (first visit, T)
Canon spine is owned by 06 §7.2 — do not restage it here: wake at the
battlefield, first fight, battlefield sanctuary (Dawnbrand resonance,
naming), Remnant boss, then Briarford first meal / Second Bowl. Ford,
orchard and the Banner Road shrine (pending LEDGER D4, 95) are
explorable branches, not the arrival route; an earlier ford-arrival +
Dawnbrand-at-the-shrine draft is superseded (06 §7.2). This role stages
the Briarford branches once the canon spine lands: plaza crossings,
orchard calm/secret tell, east-edge corruption gradient, return loop.

### Combat staging the layout must support (with role 04)
- **Plaza:** no combat in normal state — readable safety is town design.
  Scripted variant fights only with exit lanes to shrine/orchard kept clear.
- **Ford (first combat):** teach alone — one archetype, one attack, generous
  wind-up (≥0.45 s L; start ~0.8 s T), open ground, safe pocket on town bank;
  then two of same; then +ranged on far bank; then mixed pair at east edge.
- **Orchard:** fodder among rows; rows break line of sight, so ranged enemies
  telegraph with audio + ground marker, never from hidden positions; canopy
  occlusion test with markers active.
- **East edge:** corruption archetypes introduced one question at a time along
  the gradient; decorative corruption must not borrow the exact damage-marker
  shape/colour.
- **Shrine terrace:** no boss/sanctuary staging is settled here (identity
  pending LEDGER D4, 95; Ch1 boss is the battlefield Remnant, 06 §7.2).
  If a later ruling makes it an arena, verify markers on terrace stone
  and that south geometry never hides player or marker first.

### Briarford-specific checks
- [ ] From plaza and the ford branch (not an arrival route, 06 §7.2) the
      shrine is visible; from shrine, plaza + orchard + east edge all
      identifiable. No sanctuary services/respawn seeded at the shrine
      (pending LEDGER D4, 95).
- [ ] #14101C + red-cross heraldry consistent on banners, gate, warden post;
      corruption palette absent from plaza/orchard.
- [ ] Orchard canopy never occludes player/telegraphs (height/fade test).
- [ ] Ford reads crossable (shallows, stones, ruts); gating state visible
      before the player commits.
- [ ] East-edge gradient teaches danger language before any fight there.
- [ ] Festival/threatened/after variants toggle without breaking nav/routines.
- [ ] Ch1 shard-form reach (Dual Blades close + Dawnbrand arc only;
      Sword/Scythe reach legs DEFERRED to Ch2/Ch4) fits plaza-adjacent
      pockets without clipping stalls/props — verified with role 04's
      reach metrics, not by eye.

---

## 11. Sources

- Level Design Principles: The Complete Guide (GameDesign.gg) — readability
  1–2 s test, squint test, Lynch vocabulary, pacing/teaching:
  https://gamedesign.gg/articles/level-design-principles/?utm_source=share&utm_medium=social&utm_campaign=article-share&utm_content=level-design-principles
- Level designer role, greybox workflow, metrics, handoff to environment art
  (Setupp): https://setupp.me/roles/level-designer
- Level Designer responsibilities (IIM): https://www.iim.fr/en/careers/level-designer/
- Planning of Video Game Cities (80 Level) — urban functions/structure:
  https://80.lv/articles/planning-of-video-game-cities
- Greybox First: blockout workflow (GameDesignerX):
  https://gamedesignerx.com/blog/greybox-first-a-level-blockout-workflow-that-saves-months-of-rework
- NPC schedules that make a town feel alive (GameDesignerX) — schedule slots,
  named anchors, priority overrides, fidelity choice:
  https://gamedesignerx.com/blog/where-is-everyone-at-3-pm-designing-npc-schedules-that-make-a-town-feel-alive
- What Makes a Virtual City Feel Lived-In (GamersDen):
  https://gamersden.tv/blog/2026/06/02/what-makes-a-virtual-city-feel-lived-in/
- How to Create a Fantasy Town That Feels Alive (The Quest Ledger):
  https://thequestledger.com/articles/how-to-create-a-fantasy-town-that-feels-alive.html
- What makes an isometric battlefield easy to read? (Journey of the Bit) —
  footprint readability, occlusion vs. visibility rules:
  https://journeyofthebit.com/journal/what-makes-an-isometric-battlefield-easy-to-read/
- Encounter Design (Hayao Design Codex) — ingress, safe pocket, exit lanes:
  https://hayao.dev/docs/codex/system-encounter-design
- Using NavigationAgents (Godot docs) — agent never moves parent; avoidance:
  https://docs.godotengine.org/en/4.2/tutorials/navigation/navigation_using_navigationagents.html
- Camera3D class reference (Godot docs) — orthographic projection:
  https://docs.godotengine.org/en/4.0/classes/class_camera3d.html
- Alabaster Dawn press kit (Radical Fish Games) — reference: isometric,
  settlements that develop, exploration:
  https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Internal: `../06-level-town-design.md`, `../07-combat-design.md`,
  `../../studio/OPERATING-CONTRACT.md` (locked
  numbers, maker≠QC, capture and publish gates).

*Research note: web sources above were consulted for this role definition;
no signup, spend, install, or publish action was taken. Sourced numbers are
starting points to tune against Eclipsia playtests, not canon.*
