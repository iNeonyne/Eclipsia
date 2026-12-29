# 42 — Interaction System & Interactables: Talk, Doors, Pickups, Sanctuary, Quest Objects

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 42 — Interaction System & Interactables: Talk, Doors, Pickups, Sanctuary, Quest Objects. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

> Summary: 1. Charter and the one invariant; 2. Taxonomy — every interactable is one of these; 3. Architecture (Blazium/GDScript, per 40); 4. Proximity detection; 5. Priority and overlap — choosing the one target; 6. Prompt UI; 7. Input: press, hold, buffer, fall-through; 8. State machines; 9. Per-class playbooks; 10. Interaction during combat; 11. Soft-lock checks — the matrix; 12. Prompt accessibility — IN SCOPE; 13. Performance budget; 14. Authoring workflow (per interactable); 15. QA gates and checklists; 16. Anti-patterns (instant review flags); 17. Open decisions (studio/Neonyne, not assumed); 18. Sources (accessed 2026-12-27, own-wording synthesis).

**Gate ownership:** owner = 42 playbook maker; checker = independent agent for code/technical proof (maker ≠ checker), user look verdict for art (no art-QC gate); every gate measurable (count/threshold/capture/device rung) with evidence path, else **NOT RUN** with unblock condition. Budgets = BOUNDARIES.md pointer.
## 1. Charter and the one invariant

Interaction is where story, world and thumbs meet. Most interaction bugs
players remember are not crashes: the prompt named the door but opened the
chest, Talk flickered between two NPCs, a tap that ended dialogue fired an
attack, a quest lever worked once and never again after death. Each is a
broken promise between what the screen said and what the game did.

> **Charter: one current target, honestly labelled, reachable by the right
> thumb, executed exactly as shown — or visibly refused with a reason.**

**The invariant `[Proposal, Sourced pattern]`:** at any moment there is at
most **one current interactable**. The world marker, the highlight, the
Interact button label and the executed action all read that same object.
If they can disagree, they eventually will. A prompt system should gather
candidates in reach, drop blocked/hidden ones, score the rest, keep the
current one with a persistence bonus so it does not flicker, and on press
use exactly what is shown `[Sourced §18.3]`. Separating the interactable
contract from prompt UI — object exposes id/position/radius/priority/
availability/label, a manager decides what to display, the object acts
only on a validated command — prevents every chest and NPC growing its own
UI logic `[Sourced §18.2]`.

Success, testable:

1. Standing between an NPC and a door, a fresh player can say which one
   Interact will use *before* tapping, from the label alone.
2. Walking a boundary between two interactables changes the prompt at most
   once per crossing — no flicker, no rapid label swapping.
3. No tap ever falls through: ending dialogue, closing sanctuary menu or
   cancelling a hold never becomes Attack/Dash/Ultimate.
4. Every main-quest interactable survives leave / die / fast-travel /
   save-reload / app-kill and still completes (§11 soft-lock matrix).
5. Interaction code costs ~nothing: no per-frame group scans, no raycasts
   against the whole town (§13).

Non-goals: combat targeting/soft auto-aim (`07`/`29` own it; §10 only
defines how interaction coexists with combat), tap-to-move (rejected as
primary in `29`), inventory/gear systems (`[Canon]` no conventional gear).

## 2. Taxonomy — every interactable is one of these

Classify before building. The class decides press vs hold vs automatic,
whether combat blocks it, and what persists. New classes need a row here
first, not a one-off script.

| Class | Verb label `[Proposal]` | Activation | In combat? | Repeatable | Persists |
|---|---|---|---|---|---|
| NPC talk | `Talk · Maren` | Press | No — barks only | Yes, state-aware | Quest/dialogue flags |
| Door / physical gate / portal (never a region/border gate, D28) | `Open`, `Enter`, `Locked` | Press (auto-open §9.2) | Yes if unlocked | Yes | Open/locked delta by id |
| Pickup (press) | `Take · Emberroot` | Press | Yes | No (consumed) | Taken-id set |
| Pickup (auto) | — no prompt | Walk-over / magnet | Yes | No | Taken-id set |
| Sanctuary | `Rest`, then menu | Press → menu | No (safe zone) | Yes | Attuned, checkpoint, save |
| Shrine / lore object | `Examine` | Press | Yes, short | Yes | Seen-flag (codex) |
| Quest object (lever, seal, carry item) | `Pull`, `Break seal`, `Take` | Press or hold | Per quest | Per stage | Quest stage + object delta |
| Container / chest | `Open` | Press (hold only if costly) | Yes | No | Opened-id set |
| Sign / notice | `Read` | Press | Yes | Yes | Seen-flag optional |
| Fast-travel point | via Sanctuary menu | Menu only | No | Yes | Unlocked set `[Canon]` |

Rules that fall out of the table:

- **Cheap, frequent, reversible → press. Costly, irreversible or
  accident-prone → hold with visible progress, or press → confirm menu.**
  Do not put a costly action on the shared Interact button where a
  mis-tap fires it, and do not require a long hold for something done
  hundreds of times `[Sourced §18.3]`. Sanctuary rest/fast-travel is
  press-then-menu, never hold-to-teleport.
- **Automatic actions get no prompt.** Do not show a prompt for what
  happens by itself `[Sourced §18.3]` — auto-pickups get a toast/sparkle,
  not an Interact label competing with Talk.
- **One verb per object per state.** A door is `Open` *or* `Locked`, never
  a menu of verbs on the button. Multi-verb NPCs (talk/shop/quest) resolve
  inside dialogue choices (`13`/`16`), not as three prompts.
- `[Canon]` White crystal = sanctuary/Elyra/Dual dagger crystal only
  (PB-D5; daggers combat-only, idle hidden, PB-D2/D26); sanctuary prompts
  and markers may use crystal-white/gold, generic pickups must not borrow that
  language or players will read every pickup as a checkpoint.

## 3. Architecture (Blazium/GDScript, per `40`)

Composition, scene-local director, no new autoload (40 §4.2 allowlist,
40 §4.3 signal tiers, 40 §4.7 groups/layers). Four pieces, each replaceable:

```text
InteractableComponent (Area3D, layer 9 `interactable`)   on the object/NPC
  exports: id, verb_key, priority_band, radius, facing_rule, conditions
  signals: availability_changed, executed(result)
  func  prompt_label(ctx) -> String        # "Talk · Maren", state-aware
  func  can_interact(ctx) -> Availability  # OK / HIDDEN / BLOCKED+reason
  func  execute(ctx) -> void               # validated command only

InteractorComponent (on Elyra)             sensor + candidate list
InteractionDirector (scene-local)          scoring, current target, modes
PromptPresenter (HUD Control)              button label, marker, highlight
```

- **Contract, not inheritance tree `[Proposal]`:** one
  `InteractableComponent` + a small behaviour node per class
  (`TalkBehaviour`, `DoorBehaviour`, …) wired by the owner scene. Do not
  build `Interactable → NPCInteractable → QuestNPCInteractable` chains;
  `40` §4.1 composition over inheritance applies here first because
  interactables are where content authors copy-paste.
- **Definitions vs runtime state `[Proposal, per 40 §4.5]`:** static facts
  (id, verb, radius, band, dialogue/quest refs) in a typed
  `InteractableDefinition.tres` or exported fields for one-offs; runtime
  state (opened, taken, stage) in the owning subsystem's save slice,
  keyed by stable authored `id: StringName`. Never save node paths, never
  mutate the `.tres` at runtime.
- **IDs are forever:** 56 grammar `<kind>_<scope>_<name>` snake_case, e.g. `door_briarford_well_house` (sanctuary IDs pending LEDGER D4 — do not seed, 95) (dotted variants superseded, cf. 20 §3). Renaming an id after saves exist orphans its delta;
  validate uniqueness headless over all shipped definitions (`40` §4.5).
- **Signal tiers (`40` §4.3):** local signals for prompt/execute;
  director signal `current_target_changed(id)` for HUD; `Events` bus only
  for low-frequency cross-boundary facts already allowlisted there
  (`sanctuary_rested(id)`, `quest_flag_changed`, `dialogue_started/
  finished`, `fast_travel_requested`). A pickup toast is not bus traffic.
- **Group `interactables`** (`40` §4.7 allowlist) is for discovery/debug
  listing only. The director never calls `get_nodes_in_group()` per frame;
  candidates come from the sensor (§4).
- **Physics layers (`40` §4.7):** layer 9 `interactable`, layer 2
  `player_body`. Interactable areas sit on 9 and mask 2; Elyra's sensor
  masks 9. Layer = what I am, mask = what I scan; an Area reports a body
  only when the area's mask includes the body's layer `[Sourced §18.6]`.
  Name layers in Project Settings; no magic bit numbers in scripts.

## 4. Proximity detection

### 4.1 Sensor model `[Proposal]`

**One sensor on Elyra, not one polling script per object.** Elyra carries
an `Area3D` sensor (mask = `interactable`, radius = max prompt radius,
~3.6 m) whose `area_entered`/`area_exited` maintain the candidate list.
`Area3D` is Godot's region node that detects collision objects entering/
exiting and tracks overlaps; `body_entered`/`area_entered` require
`monitoring = true` on the detector and `monitorable = true` on the
detected area `[Sourced §18.1, §18.6]`. Per-object areas that each watch
for Elyra also work for pickups, but then *every* object needs prompt
logic — the exact coupling §1 forbids. Pickups that are purely automatic
may keep their own walk-over area; anything with a prompt goes through
the sensor + director.

Candidate lifecycle: `entered → candidate → (scored) → current → exited`.
On exit, teleport, death, cell unload or mode change, candidates are
rebuilt, never trusted stale (§11). `get_overlapping_areas()` is a
once-per-physics-frame snapshot — use it to *repair* the list after
teleports, not as the per-frame source of truth `[Sourced §18.6]`.

### 4.2 Radius, hysteresis, height `[Proposal — tune vs Elyra height]`

| Class | Prompt radius (enter) | Drop radius (exit) |
|---|---|---|
| Talk | 2.4 m | 2.9 m |
| Door / examine / sign | 1.8 m | 2.3 m |
| Press pickup / container | 1.6 m | 2.0 m |
| Sanctuary | 3.0 m | 3.6 m |
| Quest object | 1.8–2.4 m by size | enter + 0.5 m |

- **Hysteresis is mandatory:** drop radius > prompt radius, so standing on
  the boundary does not blink the prompt. Same reason scoring keeps a
  current-target bonus (§5).
- **Distance is horizontal (XZ) plus a height gate:** iso towns have
  stairs, bridges, balconies. Ignore candidates with |Δheight| > ~1.2 m
  `[Proposal]` unless the object is authored `allow_height_diff` (a lever
  below a ledge you are meant to reach from above is a design decision,
  recorded on the definition, not an accident of a big sphere).
- **Shape:** cylinder/sphere sensor is fine; per-object area shapes should
  hug the *approach side* — a door's area sits in front of the door, not
  centred in the wall where it triggers from the next room.

### 4.3 Facing and line-of-sight — soft, not strict `[Proposal]`

First-person games gate on crosshair/facing; a touch iso ARPG must not.
Elyra's facing is joystick-driven and often points away from the NPC she
stands beside. Rules:

- **No hard facing gate for Talk/Examine/Sanctuary.** Proximity is intent
  enough. Facing only *scores* (§5) and Elyra/NPC turn to face each other
  on execute (§9.1).
- **Line-of-sight ray only to disqualify through-wall candidates:** when
  ≥2 candidates compete, or a candidate is behind `world_static`, cast
  one ray Elyra→candidate anchor against layer 1; blocked = ineligible.
  Ray budget: candidates only, staggered (§13) — never a town-wide scan.
  Glass/grates that should allow talk are authored `los_exempt`.
- **Occlusion is a prompt problem too:** if the current target is behind a
  roof/wall fade (`24` occlusion), the marker still shows at its anchor;
  a prompt for an invisible object with no marker reads as a bug.

### 4.4 Availability filtering, in order `[Sourced pattern §18.2]`

1. Enabled and visible (not consumed/opened-away/streamed-out).
2. Inside radius + height gate.
3. LOS/facing rules satisfied.
4. Game state allows it (mode §8, combat rule §2, quest stage).
5. Not blocked by modal menu/cutscene/dialogue.

Each candidate resolves to **OK**, **HIDDEN** (pretend it does not exist:
future quest object, taken pickup) or **BLOCKED + reason** (show prompt,
refuse with reason: `Locked — needs the mill key`). Choosing HIDDEN vs
BLOCKED is a writing/design call per object: locked doors teach the map
(BLOCKED), a lever for a quest not yet accepted is noise (HIDDEN).

## 5. Priority and overlap — choosing the one target

Overlap is normal in a town: NPC beside her door beside a notice board.
Design spacing first (don't place three prompt objects within 2 m), then
make the scorer predictable.

### 5.1 Bands first, score second `[Proposal]`

Explicit **priority bands** beat distance, because intent beats geometry
for story objects; within a band, geometry decides.

| Band | Members | Why |
|---|---|---|
| 4 — critical | Main-quest turn-in / stage object, sanctuary (unattuned) | Missing it stalls the chapter |
| 3 — person | Talk (quest-available NPC), Talk | People outrank furniture |
| 2 — passage | Door/portal, sanctuary (attuned, rest) | Movement intent |
| 1 — object | Examine, sign, container, press pickup | Lowest; walk closer to choose |
| 0 — ambient | Barks, auto-pickups | Never a prompt; excluded |

A quest-available NPC and a generic NPC are both Talk: quest marker state
(`13`, optional marker toggle `[Canon]`) raises the band, not a second
prompt. If two band-4 objects can overlap, that is a level-design bug —
fix placement, don't tune the scorer around it.

### 5.2 Score within band `[Proposal, Sourced shape §18.2/§18.3]`

```text
score = band * 1000
      - (distance / drop_radius) * 100        # nearer wins
      + facing_alignment * 30                 # in front of Elyra wins ties
      + (60 if candidate == current else 0)   # persistence bonus, anti-flicker
      + (40 if authored_focus else 0)         # quest-stage focus flag
tie-break: stable id, lexicographic           # deterministic across loads
```

- The persistence bonus (60 = 60% of the 100-point distance term; sourced
  starting point is ~20% `[Sourced §18.3]`, i.e. ~20 here — 60 is a stronger
  anti-flicker proposal to tune in §15, not the sourced value) means a challenger must be *clearly*
  better to steal the prompt. Tune by walking boundaries in the test
  scene (§15), not by feel in a shipped town.
- **Deterministic tie-break by id**, never array insertion order, which
  changes with scene-load/streaming order `[Sourced §18.2]`.
- Re-score at 10–15 Hz staggered or on candidate-set change `[Proposal]`,
  not every physics tick; prompt changes are human-timescale events.
- **No cycle button in Chapter 1 `[Proposal]`.** Cycling adds a seventh
  right-thumb control (`29` cap) to solve a placement problem. If playtest
  shows unavoidable stacks (market stall: talk + goods + sign), the
  fallback is tappable secondary chips above the Interact button (§6),
  each ≥48 dp — decide from mis-interact data (§15), not pre-emptively.

### 5.3 What the player sees of the losers

Only the current target gets label + highlight. Non-current candidates may
show a small dim diamond marker (discoverability) but never a second verb
label. Two labels = two promises = one broken promise.

## 6. Prompt UI

Layout homes are locked by `16`/`29`; this section is the contract
between director and presenter.

- **Fixed Interact button, contextual label `[Canon-adjacent: 29/33]`:**
  same slot every time (right cluster, contextual slot), hit area
  56–64 dp `[Proposal per 29]`, ≥48×48 dp floor and ≥8 dp spacing
  `[Sourced §18.5]`. It appears/enables in range; its *position never
  moves* (`33`: buttons appear when taught, then never move). Label sits
  above-left of the cluster so the thumb does not cover it (`33`).
- **Label = verb + object:** `Talk · Maren`, `Open · Well House`,
  `Rest · Battlefield Sanctuary` (sole Ch1 sanctuary, 95;
  Banner Road shrine status = proposal pending LEDGER D4, 95). Verb alone (`Interact`) forces guessing
  in overlaps; object alone hides the action. ≤4 words where possible
  (`33` prompt tier a); writers own the words, checked against canon
  terms (sanctuary, Dual/Dawnbrand names).
- **World marker:** small diamond glyph anchored above the current
  target, clamped inside safe area, plus a soft outline/rim on the object
  itself. Marker + outline + label are redundant cues — never colour
  alone (`16` §10). Quest-available marker follows the optional-marker
  toggle `[Canon]`; the *current-target* marker is not optional, it is
  the promise.
- **States (`16` §10.1 five states):** hidden (no candidate) → available
  (label + marker) → pressed (same-frame squash/highlight) → holding
  (progress ring fills, §7) → blocked (label + lock glyph; tap = shake +
  reason toast, never silent refusal) → cooldown/executing (dimmed until
  the action resolves). Every tap answers within one frame visually;
  audio/haptic confirm after (`16`: visual → audio → haptic).
- **Town/combat dimming (`29`):** in town, skills dim and Interact is
  prominent; in combat, Interact shrinks to marker-only unless the target
  is combat-legal (§10). Dimming changes opacity, never position.
- **No centre-screen prompts, never over Elyra or a telegraph** (`33`).
  Prompt text is HUD, not a modal: movement stays live while it shows.
- **Dialogue/menu modes hide the prompt entirely** and disable the button
  (§8); a prompt visible behind a dialogue box invites the fall-through
  tap `29` warns about.

## 7. Input: press, hold, buffer, fall-through

### 7.1 Press-down, one owner `[Proposal per 29]`

- Interact fires on **press-down** (custom touch handling by finger index,
  not plain `Control` mouse-emulation release events — `29` multi-touch).
  Acknowledge same frame; resolve the action ≤~100 ms or show executing
  state. Slide-off/slide-on does not re-trigger; a second finger landing
  (joystick thumb) never cancels or duplicates the press.
- **Input modes own the tap.** Exactly one mode is active: `EXPLORE`,
  `COMBAT` (same controls, §10 rules), `DIALOGUE`, `MENU` (sanctuary/
  pause/journal), `CUTSCENE`, `TRANSITION` (door/streaming/fast travel),
  `DEAD`. Mode transitions are director-owned; HUD buttons only emit
  intents. Godot input order helps if respected: `_input` → GUI
  `_gui_input` (controls may `accept_event()`) → `_unhandled_input`;
  gameplay taps belong in `_unhandled_input` or mode-gated handlers so GUI
  can intercept first `[Sourced §18.4]`. Prompt/marker Controls use
  `mouse_filter = IGNORE` so they never eat world taps.
- **Fall-through trap `[29, mandatory]`:** the tap that ends dialogue /
  closes a menu / finishes a hold must not become Attack. On mode exit,
  swallow gameplay input 200–300 ms or until all fingers lift, whichever
  is later. Same on entering dialogue from combat. Test it explicitly
  (§15) — it is the single most reported mobile-ARPG interaction bug class.

### 7.2 Hold interactions

Reserve holds for: breaking a seal, pulling a heavy lever under threat,
reviving-style channels if ever added, hold-to-skip (`16`). Spec per hold:

| Field | Starting point `[Proposal]` |
|---|---|
| Duration | 600–1200 ms by stakes; >1500 ms needs design sign-off |
| Progress | Ring on button + marker; fills linearly, no fake easing |
| Cancel | Release, leaving radius, dash, taking damage (per object), mode change |
| On cancel | Progress drains fast (not instant-reset if >50% and object allows resume — authored) |
| Feedback | Rising tick/haptic at 25/50/75%, confirm pulse at completion |

Hold threshold guidance from control-spec research: below ~300 ms holds
trigger by accident, above ~500 ms a *threshold* (tap-vs-hold decision)
feels ignored `[Sourced §18.7]` — that is about distinguishing tap from
hold on one button. Eclipsia avoids tap-vs-hold on Interact entirely:
an object is press *or* hold, shown by a ring glyph on the label
(`Hold · Break seal`), so there is no threshold to misread.

### 7.3 Input buffer — interaction slice

`[Canon]` Input buffer is 200 ms (studio decision; `16`/`29`/`33`). Note
`29` flags 200 ms is above the sourced 83–133 ms combat starting range
`[Sourced §18.7]` and proposes A/B on device for skills — that debate is
combat's; interaction rules below hold at any buffer length:

- A press with a current target executes (or starts hold) immediately;
  buffering never delays a legal interaction.
- A press *just before* entering radius / just as a prompt appears is
  remembered as **intent {target_id, expiry = press + buffer}** and fires
  when that same target becomes current within the window. This forgives
  the run-up-and-tap rhythm instead of eating the tap.
- **Revalidate at fire time:** target still candidate, still OK, mode
  still EXPLORE/COMBAT-legal. A buffered intent never fires on a
  *different* object than the one intended/shown — if the target changed,
  drop the intent. Buffered dialogue-advance never buffers into Attack
  (mode swallow, §7.1, wins over buffer).
- Buffer is in **milliseconds, not frames** (`29`: 60/90/120 Hz devices),
  timestamped on press-down.

### 7.4 Direct world tap (secondary, optional) `[Proposal]`

Tapping the highlighted object/NPC in the world may act as Interact when
it is already the current target (touch pattern: fixed contextual button
or direct tap on highlighted object `[Sourced §18.2]`). It must never
select a non-current or off-screen target, never move Elyra (no
tap-to-move), and never be the only path — the button is primary because
the finger occludes what it taps `[Sourced §18.5]`. Ship button-only in
Chapter 1 unless playtest asks for it; if added, it reuses the same
validated command path.

## 8. State machines

Per `40` §4.4: small parallel FSMs, one `transition_to()` gate each,
enum+match until a state needs its own timers/data. No boolean soup
(`is_talking && is_resting && can_interact`).

### 8.1 Interaction FSM (director-owned)

```text
IDLE ──candidate OK──▶ FOCUSED ──press──▶ EXECUTING ──done──▶ COOLDOWN ─▶ IDLE/FOCUSED
  ▲                      │  ▲                  │                    (150–300 ms [P],
  └──no candidate────────┘  └──blocked tap──▶ REFUSED (shake+reason)  anti double-fire)
FOCUSED ──hold press──▶ HOLDING ──complete──▶ EXECUTING
HOLDING ──release/leave/damage──▶ FOCUSED (progress drains)
any ──mode change/death/teleport──▶ IDLE (candidates rebuilt, intent dropped)
```

- `EXECUTING` locks re-entry: mashing Interact during a door swing or
  dialogue start fires once. Idempotency guard per execute (§11) is the
  second line of defence, not the first.
- Elyra movement lock is a **counted token** (`add_block()/remove_block()`
  style), not a bool: dialogue + cutscene + door transition can overlap
  locks; movement returns when the count reaches zero. Every lock has a
  named owner and a debug assert if held >10 s outside dialogue/menu.

### 8.2 Per-class FSMs (summary; detail §9)

| Class | States |
|---|---|
| Door | `CLOSED ⇄ OPENING ⇄ OPEN ⇄ CLOSING`, plus `LOCKED`, `sealed_by_story` (D28) |
| NPC talk | `IDLE/BARK → TURNING → DIALOGUE → RETURNING → IDLE` (+`UNAVAILABLE` in combat/cutscene) |
| Sanctuary | `UNATTUNED → ATTUNING → ATTUNED ⇄ MENU_OPEN`, rest/travel as transactions |
| Pickup | `PRESENT → MAGNETISED → COLLECTED` (auto) / `PRESENT → TAKEN` (press) |
| Quest object | Mirrors quest stage (`13` §4.4): `HIDDEN/AVAILABLE/ACTIVE/DONE` + object-local state |
| Container | `CLOSED → OPENING → OPEN_EMPTY` (never re-lootable) |

Animation is presentation (`40` §4.4): door logic state changes on
gameplay timers, the swing animation follows. A door whose *logic* waits
for an animation-finished signal soft-locks when the cell streams out
mid-swing (§11).

## 9. Per-class playbooks

### 9.1 Talk (NPC dialogue)

- **Range/facing:** §4.2 radius, no facing gate; on execute Elyra and NPC
  turn to face each other over ~200 ms `[Proposal]`, NPC pauses patrol/
  work animation, returns to it after (`RETURNING`). If the NPC is
  mid-path and cannot stop (escort), Talk is BLOCKED with reason or the
  NPC stops — authored per NPC, never emergent.
- **Barks vs dialogue (`13` §3.4):** proximity barks (<8 words each, 13; ≥3 variants,
  priority + cooldown, never overlap prompts) are ambient band 0. Talk
  prompt appears regardless; bark text never sits where the label sits.
- **Quest state in the label:** `Talk · Maren` vs marker state for
  available/turn-in; after turn-in the same NPC offers repeat/small-talk
  lines (`13`), never a dead prompt that opens an empty box. An NPC with
  literally nothing to say is HIDDEN, not a trap.
- **Combat:** Talk unavailable while enemies are aggroed on Elyra in
  radius `[Proposal: aggro within 8 m]` — prompt hides, NPC cowers/flees
  per character. Exception: scripted mid-fight dialogue is a cutscene
  mode, not Talk. This prevents dialogue-as-pause exploit and the
  fall-through death.
- **Exit:** dialogue end returns mode to EXPLORE with input swallow
  (§7.1), camera/HUD restore (`16` dialogue HUD state), quest flags
  committed at authored commit points (§11), log updated (`16` §6).
- **Essential NPCs cannot be absent:** if a quest stage needs Maren, the
  stage definition names his location/schedule override; director debug
  (§15) lists quest-critical interactables not currently reachable.

### 9.2 Doors, physical gates, portals (no region gates, D28)

- **Press vs auto:** interior doors in safe areas may auto-open on
  approach (no prompt, §2) `[Proposal]`; doors that change interior, lock,
  seal (`sealed_by_story`), or start interior streaming are press-to-open so the player chooses the
  transition. Never auto-open a door into a combat arena.
- **Locked/sealed:** BLOCKED prompt with reason (`Locked · Mill key`,
  `Sealed · Corruption`); tap = shake + reason + optional objective hint.
  The reason is written by writers (`13`), names the key/condition, and
  updates when the condition is met — a stale reason is a bug.
- **Transition doors** (interior/exterior only — there are no region
  gates, D28): press → `TRANSITION` mode → fade → destination interior
  ready (`40` §4.8 streamer; open-world region load/unload stays
  proximity-only, 155 m / 225 m, regardless of story flags — a door
  never force-loads or story-gates a region) → place Elyra at authored
  spawn marker facing into the room
  → reset physics interpolation → fade in → EXPLORE. Spawn marker must
  not overlap another interactable's radius or the first prompt in the
  new room is an accident.
- **Physical door body:** `AnimatableBody3D` moved by code/animation so
  it pushes/blocks correctly; navmesh/obstacle updates on open/close so
  NPCs/enemies path through open doors and not closed ones. Door closing
  on Elyra pushes her to the authored side, never traps her in the frame;
  test standing in the doorway (§15).
- **One-way shortcuts** (drop/ledge/unlock-from-behind): return path must
  exist using only guaranteed verbs (Dual/Dawnbrand, PB-D2) and key
  items obtainable beyond it — paused Sword/Scythe are never the
  return path — or the shortcut is
  clearly one-way with a sanctuary/fast-travel escape `[Sourced §18.8
  softlock audit]`. Lock graph before geometry for `sealed_by_story`
  interactable locks (D28 soft gating only — never a border/wall ring
  or story-flag load gate; paused Sword/Scythe, PB-D2, gate nothing).

### 9.3 Pickups

Decision tree `[Proposal]`:

```text
Is it story/key/quest-critical or a choice? ──yes──▶ press pickup, labelled
Is it frequent currency/consumable drop?    ──yes──▶ auto + magnet, toast
Is inventory-full / carry-limit possible?   ──yes──▶ press (refusal needs a moment)
Otherwise examine/lore item ──────────────────────▶ press `Examine/Take`
```

- `[Canon]` No conventional gear: pickups are consumables, coin, key
  items, lore objects (never crystal/dagger material — Dual daggers
  are Elyra's combat-only layer, PB-D2/D26, not a pickup economy). No equipment
  definition system (`40` §4.5) — a pickup grants via the owning
  subsystem (economy/progression `19`), interaction only delivers intent.
- **Magnet (auto):** attract radius ~2.5 m, collect ~0.9 m `[Proposal]`,
  currency/consumables fly to Elyra (no floating crystals gather around
  her — idle is 0 crystals, D24), toast aggregates
  (`+3 Emberroot` once, not three toasts; `16` toast queue max 2).
- **Duplicate guard:** collected flag set *before* granting, area
  monitoring disabled deferred (`set_deferred`) — overlap signals fire
  during the physics step and changing physics state inside the callback
  errors; `queue_free()` is deferred so the node can be collected twice
  without a guard `[Sourced §18.6]`. Grant is idempotent by pickup id.
- **Persistence:** taken-ids in save delta; respawn rules authored per
  pickup (world pickups once, enemy drops session-only, gathering nodes
  on sanctuary rest if adopted). Whether death discards unsaved deltas is **unresolved** (20-Q2: checkpoint-
  rollback vs progress-persists; interim build = progress-persists, BLOCKED
  until decided) — state per class what the shipped reading does to a pickup
  taken since last rest, and make the toast/journal agree.

### 9.4 Sanctuary

`[Canon]` Sanctuaries are checkpoints: death returns Elyra to the last
sanctuary; rest = checkpoint + heal + fast-travel unlock; free
sanctuary-to-sanctuary fast travel (Ch1 has exactly 1 sanctuary, 95 —
live pair DEFERRED Ch2, 46). Death-rollback scope is unresolved 20-Q2. Interaction spec:

- **First attune is a beat, not a menu:** press `Attune` → short
  sanctuary-crystal sequence (Elyra idle stays 0 floating crystals,
  D24; skippable, state commits even if skipped — `33` skip
  rule) → attuned state, marker/label becomes `Rest`. Tutorial teaches
  Interact here or earlier (`33` first-5-minutes); never teach sanctuary
  and a new combat verb in the same beat.
- **Rest menu:** `Rest` (heal + save + world reset per design),
  `Cook` (Ch1 sanctuary hearth only, buffs never heal, PB-D9/78;
  closed service list 95), `Leave`. `Fast travel` row appears only
  from the second sanctuary (Ch2) — absent in Ch1 (exactly 1
  sanctuary, 95/46), never a greyed promise. Menu rows
  ≥56 dp `[29]`, Back closes one level, never instant-exit. Resting is a
  **transaction**: heal, save write (atomic, `20`), enemy/world reset and
  checkpoint move commit together or not at all; app-kill mid-rest loads
  either the old or new checkpoint, never a half state (§11).
- **Safe zone:** enemies do not aggro into sanctuary radius; if one is
  dragged in, Rest is BLOCKED (`Enemies near`) rather than a free heal
  mid-fight — or design explicitly allows it and balances for it. Pick
  one, write it here when decided (open decision §17).
- **Shrine ≠ sanctuary (proposal pending LEDGER D4, 95):** Banner Road shrine status is not settled — proposed shrine grammar is Examine/lore (§9.5),
  with different marker language so players don't expect a save.

### 9.5 Quest objects, examine, containers, signs

- **Quest object state mirrors quest stage** (`13` §4.4 state machine:
  Unavailable → Available → Active stages → Completed/Failed). The
  object's availability, label and effect are functions of stage, defined
  in quest data, not hand-wired per scene. Out-of-order completion is
  designed: if stage B's object can be used before A, both funnel to a
  valid state with dialogue variants `[Sourced §18.9]`.
- **Examine** opens a short text card (lore tier 2, `13` §5.2) or starts
  dialogue-mode narration; repeatable, cheap, never blocks progress if
  skipped. **Signs** same, shorter. Neither may contain the only copy of
  critical instructions (lore is optional, `13`).
- **Containers:** press (hold only if trapped/costly), loot granted once
  by id, lid state persists, empty container prompt becomes HIDDEN.
  Contents follow no-gear canon (§9.3).
- **Levers/seals/chains:** a lever that opens a door elsewhere shows its
  effect (camera nudge/sound/marker pulse on the door) — cause and effect
  must be perceivable or players re-pull forever. Chain state (both
  levers pulled) is quest/object data with a debug view, not two bools
  in two scenes.
- **Carry objects** (if adopted): press to lift (Elyra carries —
  Dual daggers are hidden outside combat, PB-D2/D26, so her gloved
  hands are free; §17), movement/dash rules while
  carrying stated on the prompt, drop is same button, death/fast-travel
  returns the object to its authored home (§11).

## 10. Interaction during combat

- Combat-legal: unlocked doors, press pickups, containers, examine,
  quest objects authored `combat_ok`. Combat-blocked: Talk, sanctuary
  rest, fast travel, long holds unless authored as under-threat beats.
- Prompt in combat: marker + short verb only, button stays in its slot
  (§6); no label reading required mid-telegraph (`33`: words wait for the
  rest beat). If a telegraph covers the target, prompt yields — survival
  tier 0 (`16` §4) outranks interaction.
- Dash cancels HOLDING and EXECUTING-approach, never a committed
  transaction (rest/save/dialogue commit). Taking damage interrupts holds
  per object (§7.2); it never interrupts a press already executed.
- Interact and Attack are different buttons in different slots (`29`
  cluster); no context button ever *becomes* Attack. The classic
  one-button context scheme is rejected for Eclipsia: Dual combat is too
  fast for verb ambiguity.

## 11. Soft-lock checks — the matrix

A soft-lock is progression impossible without crash or game-over:
state misalignment, missing resource, absent NPC, consumed key
`[Sourced §18.9]`. Every main-quest interactable and every new class
passes this matrix in design review, then in the harness (§15). For each
cell: what happens, and how the player recovers **within two corrective
steps** `[Sourced §18.9 success definition]`.

| Disruption | Required behaviour |
|---|---|
| Player leaves mid-dialogue/hold/quest stage | Stage persists; re-approach resumes or restarts cleanly; no half-committed flags |
| Elyra dies (→ last sanctuary `[Canon]`) | Quest stage valid from sanctuary; quest object reset or still usable; no item lost that gates progress |
| Fast travel away and back | Object/NPC state from save delta, not scene memory; schedule overrides re-applied |
| Save → quit → reload at each stage | Reload lands in a named state; guards re-evaluated; no reliance on runtime-only flags |
| App kill / call / lock mid-execute | Transaction commits fully or not at all; reload = old or new state, never between |
| Cell streams out mid-door/hold/dialogue | Logic state already committed (§8.2); on stream-in, object rebuilds from delta |
| Steps done out of order / early | Funnels to valid state or object is HIDDEN until its stage; never consumes the reward early |
| Quest enemy/NPC killed, absent, moved | Essential NPCs unkillable/absent-proof (§9.1); quest enemy respawns or stage auto-advances |
| Key/consumable spent, sold, dropped | Quest-critical items unsellable/undroppable, or reissue/alternate route exists `[Sourced §18.9]` |
| Door closes / one-way drop behind player | Return path or sanctuary escape (§9.2); lock-graph audit `[Sourced §18.8]` |
| Double execute (mash, buffered intent, duplicate area signal) | Idempotent by id; second execute is a no-op with feedback |
| Dialogue skipped / choice refused | Refusal is a designed branch (`13` harness covers refusal paths); quest re-offerable |
| Prompt target freed while focused | Director drops to IDLE same frame; button hides; no call on freed node |
| Inventory/carry full on press pickup | Refusal with reason; object remains; no partial grant |

Design rules behind the matrix:

- **Guards + recovery pairs:** every transition guard (has key, spoke to
  NPC, stage = X) is written with its recovery (hint, alternate route,
  reissue) at authoring time `[Sourced §18.9]`. A guard without recovery
  is a soft-lock waiting for a player creative enough to find it.
- **Commit points are explicit:** dialogue/quest flags commit at authored
  nodes, sanctuary rest commits as one transaction, pickup grant commits
  with taken-id. "It probably saved" is not a commit point.
- **Observable state:** debug overlay shows current target id, band/score,
  mode, FSM state, quest stage, last transition + guard results. If you
  cannot observe a state change, you cannot validate it `[Sourced §18.9]`.
- **Reachability pass** for `sealed_by_story`-locked areas (D28: the
  only gating; open traversal/loading is never reachability-gated):
  start with the guaranteed kit only (Dual/Dawnbrand, PB-D2;
  no paused Sword/Scythe) at the entry region, mark reachable,
  collect keys/flags, repeat; anything
  unmarked is unreachable from cold start `[Sourced §18.8]`. Run on paper
  before geometry, in harness after.

## 12. Prompt accessibility — IN SCOPE

Accessibility is in scope (header lock): these are requirements,
measured in §15 gates (owner 42), not a minimal floor.

- Target ≥48×48 dp, Interact 56–64 dp, ≥8 dp spacing `[Sourced §18.5]`;
  hit area ≥ visual, never smaller.
- Label text contrast ≥4.5:1 on its panel (`16`), marker + outline +
  label redundant — never colour alone; blocked state has lock glyph +
  words, not just red.
- Hold alternative: a settings toggle converting holds to press
  (press-to-complete / press-again-to-cancel) is the sourced pattern for
  hold interactions `[Sourced §18.10]` — `[Proposal]` ship it with the
  first hold object, since it is cheap once holds are data-driven (§7.2).
  Hold-to-skip/confirm for destructive actions stays hold by design.
- Prompt never requires simultaneous joystick + tap + reading (`33`
  two-thumb reality); button size/opacity settings from `29` apply to
  Interact like every cluster button.

## 13. Performance budget `[Proposal]`

Interaction must be invisible in the frame budget (`08`/`29`/`40` §7):

- Candidate list from sensor signals only; scoring 10–15 Hz or on change;
  LOS rays ≤2 per scoring pass, candidates only.
- No `get_nodes_in_group()`, no `get_overlapping_*()` polling, no string
  building for labels except on target/label change (cache label per
  state). Prompt presenter updates on `current_target_changed`, not
  per frame; marker anchor projection per frame is one transform.
- Cap: if candidates >8 in sensor radius, that is a placement bug to log
  in debug, not a runtime cost to absorb silently.
- Areas with `monitoring` off when streamed out / consumed (deferred);
  a town of 200 interactables costs sensor overlaps, not 200 scripts.

## 14. Authoring workflow (per interactable)

1. **Classify** (§2) and fill the definition: id, class, verb label,
   band, radius, combat rule, press/hold/auto, persistence, commit point.
   Empty field = blocker, same contract discipline as `16` §2.
2. **Place** with approach space: Elyra can stand in radius without
   overlapping another prompt radius (or overlap is intentional and
   band-ordered, §5); door areas on approach side; spawn markers clear.
3. **Write** label/reason/examine text with writers (`13`); verb + object,
   canon terms, reason names the missing condition.
4. **Wire** behaviour node + quest/dialogue refs by id; conditions as
   data (stage/flag/item), not scene-specific `if` chains.
5. **Soft-lock review** against §11 matrix rows that apply; guards get
   recovery notes in the quest/object doc.
6. **Test** in harness scene + in place (§15); independent QC for
   main-quest interactables (makers never self-QC, studio rule).
7. **Record** PASS/FAIL/NOT RUN/BLOCKED per gate (§15.2) in the ticket.

Definition template (copy into ticket/definition comments):

```text
id:            door_briarford_well_house
class:         door (transition)
label:         Open · Well House     blocked: Locked · Well-house key
band/radius:   2 / 1.8 m (drop 2.3)  combat_ok: yes   activation: press
conditions:    key item OR quest stage flag (56 IDs)
effect:        TRANSITION -> interior_briarford_well_house spawn marker A
persists:      delta door.state by id; commit on transition start
soft-lock:     key reissued by Maren if lost; interior exit door always OK
```

## 15. QA gates and checklists
**Gates (2026-12-28): NOT RUN;** owner = 42 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

Proof ladder per `27`/`40` §6.3: headless logic → harness scene → device
thumbs → cold playtest. Report the highest rung reached; a headless pass
is not a device verdict (device/listening verdicts are Neonyne gates).

### 15.1 Automated / harness tests `[Proposal]`

Build one **interaction test scene** (greybox room, per control-spec
practice of a 60-second test level with named stations `[Sourced §18.7]`):
NPC+door overlap, two NPCs boundary walk, locked door, hold seal,
auto-pickup cluster, sanctuary, quest lever chain, doorway stand,
through-wall candidate, height-difference candidate.

- Scoring: scripted positions assert current target id; boundary walk
  asserts ≤1 prompt change per crossing; tie-break stable across reload.
- FSM: execute-once under mash; hold cancel by release/leave/damage;
  mode swallow — dialogue-end tap produces no Attack intent; buffered
  intent fires only on intended id, drops on target change.
- Persistence: save/reload at every quest stage; taken/opened deltas
  survive; duplicate execute is no-op; corrupt/missing delta defaults
  safely (`40` §4.8).
- Soft-lock matrix §11 as scripted scenarios for main-quest objects:
  die, fast-travel, kill-app (simulate), out-of-order, refuse choice.
- Data validation headless: unique ids, labels present, radii sane,
  every BLOCKED state has a reason string, every guard has recovery note
  field non-empty for main quest.

### 15.2 Gates
**Gates (2026-12-28): NOT RUN;** owner = 42 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

| Gate | Pass condition |
|---|---|
| I0 Contract | Definition complete (§14), class/band/commit point named |
| I1 Harness | §15.1 scenarios pass headless/in-scene, debug overlay shows state |
| I2 Overlap | Boundary walks in test scene + densest town spot: no flicker, label = executed action 20/20 taps |
| I3 Fall-through | Dialogue/menu/hold exits ×20 on device: zero Attack/Dash leaks |
| I4 Soft-lock | §11 matrix rows signed for main-quest objects; refusal + death + reload paths played |
| I5 Device | Real thumbs, small + large phone, both landscape rotations, notch/safe area (`29` matrix): Interact reachable, label readable, mis-tap log reviewed |
| I6 Cold player | Fresh player talks, opens, rests, takes quest object unaided (`33` funnel); maker does not coach |

Metrics to log in playtest `[Proposal]`: mis-interacts (executed ≠
intended, ask or infer from immediate cancel/backtrack), prompt flicker
count (target changes/sec while standing still — must be 0), blocked-tap
rate per object (high = reason/label unclear), time-to-first-success per
verb (`33`). Instrument before playtest, not after.

### 15.3 Per-interactable checklist (ticket items)

- [ ] Class/band/radius/activation from §2/§4.2, or deviation justified
- [ ] Label verb+object; blocked reason written and state-updated
- [ ] Overlap neighbours checked; band order intentional
- [ ] Combat rule set; prompt behaviour in combat verified
- [ ] Execute idempotent; commit point named; delta keyed by stable id
- [ ] §11 applicable rows answered with recovery
- [ ] Marker/outline/label redundant, safe-area clamped, thumb-clear
- [ ] Harness scenario added or existing one covers it
- [ ] Independent QC for main-quest/sanctuary/transition objects

## 16. Anti-patterns (instant review flags)

- Per-object prompt UI, or prompt logic inside dialogue/quest scripts —
  the director owns selection, presenter owns pixels, object owns effect.
- Distance-only selection (nearest wins) with no bands/persistence —
  flicker and wrong-target execution `[Sourced §18.3]`.
- Two verb labels on screen, or label ≠ executed action, ever.
- Context button that becomes Attack; tap-vs-hold ambiguity on Interact.
- Silent refusal: blocked tap with no shake/reason; HIDDEN used where
  BLOCKED would teach (locked door that looks decorative).
- Facing-cone hard gate in a joystick iso game; prompt through walls;
  radius spheres centred in walls/next rooms; height-blind candidates.
- Bool-soup state (`can_interact`, `is_talking`, `menu_open` checked in
  five places) instead of mode + FSM (§8).
- Logic waiting on animation-finished; physics state changed inside
  `body_entered` without deferred; grant before collected-flag.
- Save by node path; runtime-mutated definition `.tres`; id renamed
  after ship.
- Quest guard with no recovery; essential NPC who can be absent; key
  item sellable; one-way drop with no return/escape.
- Hold for frequent actions; press for irreversible ones; prompt for
  automatic actions; modal tutorial explaining Interact instead of a
  placed NPC and a label (`33`: fix the room before the text).
- Polling groups/overlaps per frame; LOS ray per candidate per frame.

## 17. Open decisions (studio/Neonyne, not assumed)

1. Sanctuary rest while enemies near: BLOCKED vs allowed-and-balanced
   (§9.4). Affects combat tuning; decide before first sanctuary ships.
2. Interior doors auto-open vs all press (§9.2) — feel call, device test.
3. Direct world-tap as secondary Interact (§7.4): ship or button-only.
4. Secondary chips for stacked interactables (§5.2) if mis-interact data
   demands; otherwise placement discipline only.
5. Carry objects (§9.5): Elyra carries (daggers hidden idle, PB-D2)
   or no carry verb?
6. Buffer length A/B (200 ms canon vs sourced 83–133 ms) is combat's
   call (`29`); interaction intent rules (§7.3) adapt to either.
7. Enemy-drop / gathering-node respawn on rest (§9.3) with economy (`19`).

## 18. Sources (accessed 2026-12-27, own-wording synthesis)

1. Godot `Area3D` class docs — region detecting entering/exiting collision
   objects, overlap tracking, `body_entered`/`area_entered` need
   `monitoring`: https://docs.godotengine.org/en/4.1/classes/class_area3d.html
2. Interaction prompt system design — separate contract from prompt UI,
   candidate filtering order, scoring with persistence bonus + stable
   tie-break, fixed contextual button vs direct tap on mobile:
   https://gameportalscript.com/blog/html5-2d-interaction-prompts
3. Interaction prompts agent brief — one current interactable read by
   prompt/highlight/button, ~20% current bonus, press cheap / hold costly,
   no prompt for automatic actions, distance-alone pitfall:
   https://gamedevsuperpowers.com/lessons/interaction-prompts/agent/
4. Godot InputEvent propagation — `_input` → GUI `_gui_input`/
   `accept_event()`/`mouse_filter` → `_unhandled_input` for gameplay:
   https://github.com/godotengine/godot-docs/blob/master/tutorials/inputs/inputevent.rst
5. Mobile touch controls — 48×48 dp Material floor, hit area larger than
   icon, thumb zones, finger occlusion/no hover, feedback above finger:
   https://egmatic.com/blog/mobile-game-touch-controls-design-for-thumbs
6. Godot collision layers/masks — layer = identity, mask = attention,
   Area detection direction, `monitoring`/`monitorable`, deferred changes
   inside physics callbacks, duplicate-collect guard:
   https://bugnet.io/blog/fix-godot-collision-layer-mask-not-working
7. Control-spec timing numbers — input buffer 200 ms (LOCKED), hold threshold
   350–450 ms, cancel windows, greybox input test level:
   https://gamedesignerx.com/blog/coyote-time-and-the-input-buffer-writing-a-control-spec-instead-of-guessing
8. Locked-map softlock audit (applied here to `sealed_by_story` locks
   only, D28) — gate graph, reachability pass,
   one-way geometry return paths, consumable reissue:
   https://gamedesignerx.com/blog/locks-keys-and-shortcuts-designing-an-ability-gated-map-that-never-softlocks
9. Branch-safe quest design — explicit states/guards, recovery paths,
   soft-lock definition, two-corrective-steps success, observable state:
   https://pulsegeek.com/articles/branch-safe-quest-design-to-prevent-softlocks/
10. Simplified inputs (hold alternatives) — press/hold setting replacing
    hold and repeated-press interactions, toggle for stateful actions:
    https://philippstenger.com/research/game-accessibility/simplified-inputs/

Internal sources: `13` quest state machine/barks/lore tiers, `16` HUD
tiers/prompt states/dialogue, `29` touch layout/buffer flag/fall-through
trap, `33` prompt tiers/teaching, `40` architecture/signals/layers/save
boundary. Canon facts (sanctuary death/save/fast travel, no gear, text
dialogue, 200 ms buffer, optional quest marker, mobile-only) from the
master directive / canon record as summarised in `README.md` companions.
