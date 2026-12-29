# 46 — Map / Navigation UX, Fast Travel & Quest Tracking

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 46 — Map / Navigation UX, Fast Travel & Quest Tracking. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D24–D28 audit sync (2026-12-28):** map/guidance never depicts idle crystals or shard forms — idle **0 floating crystals** (D24), Elyra marker/identity per D25 (no ear/chest core, blue spine core back, purple scarf <15%), live weapon = Dual pure-crystal daggers, separate combat layer, Sword/Scythe paused (D26). Map-memory figures in §12 are proposals read against D27 guides (no hard RAM cap; 12 GB class first, over-guide = WARN debt). D28: **no borders** — fog/undiscovered means unknown, not closed; sealed gates are `sealed_by_story` interactable/shortcut refusals that can be walked around, early arrival is exploration (no story/fast-travel unlock), and loading is proximity-only regardless of story flags.

**Gate ownership:** owner = 46 playbook maker; checker = independent agent for code/technical proof (maker ≠ checker), user look verdict for art (no art-QC gate); every gate measurable (count/threshold/capture/device rung) with evidence path, else **NOT RUN** with unblock condition. Budgets = BOUNDARIES.md pointer.
## 0. Cross-references — what this file does NOT duplicate

| Topic | Owner | This file adds |
|---|---|---|
| HUD tiers, touch targets, pause IA, journal layout, icon atlas, settings shell | `16-ui-ux.md` §4, §7, §8, §13 | The map screen itself, guidance layers, marker rules. §7.3 of 16 is a 7-line stub; this file supersedes its detail, not its IA (Map stays under Pause, ≤3 taps `[Proposal, from 16]`). |
| World structure, attractor/triangle rule, beat cadence, soft gating, routes | `21-world-design-open-world.md` | How the player *reads* that world: map, fog, compass, guidance. No-marker navigation playtest in 21 becomes a QC gate here (§13). |
| Save schema, stable IDs, streaming cells, transition pipeline claim→load→verify→move→release | `20-save-streaming.md` §4–§12 | Map/POI/discovery data model (§11) plugs into that schema; fast-travel UX (§8) wraps that pipeline, never replaces it. |
| Quest structure, journal/objective writing, colour law in lore | `13-game-writing-story-dialogue-lore-quests.md` §4.5 | Marker precision, tracking state machine, objective guidance channels. Writers own words; this file owns where/when a marker may point. |
| Mobile budgets, thumb zones, renderer, thermal | `29-mobile-only-android.md`, `08-mobile-performance-godot.md` | Map-specific perf/memory budget (§12). Note: 29's HUD sketch shows a minimap top-right; §3 below proposes removing it — if adopted, 29's sketch must be updated in the same cycle. |
| Level/town layout, interiors/roof occlusion | `06-level-town-design.md`, `43-interiors-roof-occlusion-transitions.md` | Interior/sub-area map behaviour (§5.6). |
| Tutorial/onboarding beats | `33-tutorial-onboarding.md` | Which navigation verbs Ch.1 must teach, and in what order (§9.4). |
| QA/playtest method | `27-qa-playtest.md` | Navigation-specific gates and metrics (§13). |

**Authority:** Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer per BOUNDARIES. Where this file proposes resolving an ambiguity in canon wording (notably §8.1 origin
rule), it says so and lists it as an open decision (§14) instead of deciding silently.

## 1. Charter

> **The world is the primary navigation interface; the map is memory, the
> marker is a fallback.** A player who never opens the map should still reach
> the next story beat by landmarks, roads, light and NPC direction. A player
> who opens the map should answer three questions in one glance: *Where am
> I? What have I found? Where was I going?*

Testable outcomes:

1. New player reaches Ch1's sole sanctuary (battlefield, 95 — Briarford shrine is not a sanctuary) and the first tracked objective with markers **off**, using in-world cues only (§9, §13 Gate N1).
2. Returning player after 7 days away re-orients in ≤30 s `[Proposal]`: open map → sees position, tracked objective, nearest sanctuary.
3. No player is ever soft-locked by navigation: every tracked objective has a journal direction in words, even with markers off (§7.4).
4. Fast travel never lands Elyra in an unloaded/unsafe cell, and never becomes the fastest way to *explore* — only to *return* (§8).
5. Map screen opens to interactive in ≤100 ms `[Proposal, inherited from 16 §13 menu latency]` and pans/zooms at display refresh on the test phone.

Non-goals: route lines / GPS pathfinding to objectives, minimap radar of enemies, collectible checklist map, percentage-complete exploration
score (reject, §2.5), player-placed travel points.

## 2. Reference games — take / adapt / reject

Benchmarked ≥3 as required; five used because each isolates one variable.

### 2.1 Alabaster Dawn / CrossCode (Radical Fish) — closest structural cousin

Facts `[Sourced]`: Alabaster Dawn is a 2.5D/isometric action RPG successor to CrossCode; its store copy promises a world map to "place
reminders, fast travel between landmarks/checkpoints and mark objectives" with player-chosen guidance amount. CrossCode fast travel is free,
to discovered landmarks only, from the map/menu, unavailable mid-battle/story beat; reviewers note the map entry point itself was
unintuitive when buried in a combat wheel.

- **Take:** free travel to *discovered* points only; guidance amount is a player setting, not a difficulty judgement; player reminders/pins on map.
- **Adapt:** their landmark = our sanctuary, but sanctuaries are fewer and story-loaded (respawn, rest, humanity beats per `13`), so discovery must feel like arrival, not touching a pole (§8.3). Map entry must be one obvious tap from HUD/pause (16 IA), never buried in a combat radial.
- **Reject:** CrossCode's screen-by-screen area maps as the primary model — Eclipsia is one connected continent (`21`); a single continent map with region zoom (§5) fits streaming cells (`20`) better than per-screen pages. Also reject "teleport from anywhere with no fiction" *until* §14 (46-Q1) is decided; CrossCode can do it because its fiction is an MMO.

### 2.2 Hollow Knight — earned cartography

Facts `[Sourced]`: no map until you find/buy the area map from Cornifer (audible humming + paper trail lead to him); map only redraws at
benches with the Quill; player position arrow is a separate charm (Wayward Compass); pins/markers are bought per category and only mark
already-discovered things.

- **Take:** discovery is layered — *seen → mapped → annotated*; pins only ever show what the player has already found (no spoiler icons); an audio/ visual trail can lead to a navigation-relevant NPC/place (adapt: sanctuary crystal light + chime, §9.2); benches/sanctuaries as the moment the map "settles" is emotionally right for Eclipsia.
- **Adapt:** position arrow is **always on** in Eclipsia. Hollow Knight can withhold it because rooms are distinctive silhouettes; an iso phone screen shows a small, similar-looking slice of fields/roofs, and withholding position punishes short mobile sessions. Earned-ness moves to *fog reveal and POI annotation*, not to "where am I".
- **Reject:** buying basic map function with currency, per-region map purchase, and map-updates-only-at-rest as a hard rule. On mobile, a player who explores, dies, and finds their map unchanged reads it as a bug. Eclipsia: fog reveals live (§6); sanctuary rest adds *annotation* (names, rumours), which is reward without withholding.

### 2.3 Zelda: Breath of the Wild — reveal + player authorship

Facts `[Sourced]`: map starts blank except region outlines; activating one of 15 Sheikah Towers fills that region and the tower/shrines
become travel points; up to 100 stamps (map-only notes) + 5 pins (directional beacons, auto-removed on arrival); landmarks auto-add, some
only when visited.

- **Take:** blank-with-silhouette start (matches 16 §7.3 "fogged but silhouetted"); two pin classes — persistent *stamps/notes* vs temporary *go-here pin* that clears on arrival; region reveal tied to a place you physically reach, making reveal a journey beat.
- **Adapt:** no towers. Reveal is by *walking* (fog radius, §6) plus a larger reveal "pulse" on first sanctuary attunement in a region — the sanctuary does the tower's job inside Eclipsia fiction (white crystal light). Stamp/pin counts shrink for touch (§5.5).
- **Reject:** scope/binocular pinning (no first-person scope in iso), and Hero's-Path-style full route recording as a shipped feature — storage and clutter cost on phone for a feature that mostly serves completionists; keep only a short "recent trail" option if playtests demand it (§14 (46-Q7)).

### 2.4 Genshin Impact — mobile map at scale, and its failure modes

Facts `[Sourced]`: tap minimap to open full map; teleport waypoints/statues unlocked by interaction, then selectable on map; statue
activation reveals surrounding terrain; custom pins up to 350 with names/icons; markers appear by zoom tier; multi-layer maps for
underground/interior areas with dotted indicators for off-layer targets; locked waypoint direction pointer within ~30 m. Community friction:
quest triggers placed on top of teleport points hijacking arrival.

- **Take:** zoom-tiered marker visibility (clutter control, §5.4); tap minimap/corner affordance → full map (adapted: tap compass/objective chip, §3.3); off-layer target shown dotted with layer switch (§5.6); activation reveals local terrain (our sanctuary pulse, §6.3).
- **Adapt:** waypoint density. Genshin's hundreds of waypoints suit a huge live-service map; Eclipsia is compact (`21` beat cadence) and sanctuaries are respawn/story nodes, so far fewer, each meaningful (§8.4 spacing). Pin cap 350 → 30 `[Proposal]`; nobody curates 350 pins with thumbs.
- **Reject:** minimap as always-on radar (see §3 decision), exploration- percentage per region (turns dark-fantasy wandering into a checklist; also implies collectible density we will not ship), and **quest triggers on sanctuary arrival points** — arrival radius at a sanctuary is a no-auto-dialogue zone (§8.5), a direct lesson from Genshin friction.

### 2.5 Elden Ring — guidance without a quest log

Facts `[Sourced]`: Guidance of Grace = faint golden trail from key Sites of Grace pointing in a general direction, also drawn on map after
finding the area map fragment; player beacons appear on compass + as light in world; no quest markers/log; map fragments found in-world
remove fog.

- **Take:** *directional, imprecise* guidance as a first-class layer between "exact pin" and "nothing" — this becomes our middle marker mode (§7.2); guidance drawn as a soft trail/ray on the map, not a route line; player beacon visible on compass edge (§4).
- **Adapt:** Eclipsia is story-led with an ordered main chain (`21`) and a journal (`13`, `16`), so we keep the journal and tracked objective Elden Ring refuses; guidance ray points to the *area/landmark*, journal gives words. Grace-gold becomes crystal-white/dark `#14101C` per colour law (§10) — gold stays UI trim/objective accent only (16), never a world-guidance colour that could read as loot.
- **Reject:** no-quest-log purity and map-fragment hunting as gating. Mobile sessions + story clarity beat FromSoftware opacity here; a player returning after a week must be recoverable (§1 outcome 2).

### 2.6 Synthesis — the Eclipsia guidance stack

Five layers, each independently switchable, ordered world-first:

```text
L0 World      landmarks, roads, light, smoke, NPC directions (always on, level design)
L1 Journal    objective in words: verb + place/person          (always on, 13 §4.5)
L2 Map        fog, discovered POIs, sanctuaries, player pins   (on open, §5–§6)
L3 Compass    edge ticks for tracked objective / pin / sanctuary (§4, toggleable)
L4 Marker     exact objective pin on map + edge indicator      (canon toggle, §7)
```

Design rule: **each layer must be sufficient alone for the main quest.** If L4 off breaks progression, L0/L1 are under-built — fix the
world/text, do not force the marker back on.

## 3. Minimap vs no-minimap — decision for iso phone

### 3.1 Decision `[Proposal, needs coordinator sign-off §14 (46-Q2)]`

**No live minimap in Chapter 1.** Orientation = objective tracker chip (16 Tier 2) + compass edge ticks (§4) + full map on tap. Revisit only
if Gate N2 (§13) fails with data, not on preference.

### 3.2 Why — iso + phone specifics

1. **Screen budget:** landscape phone HUD already carries left stick, right skill cluster, HP/Dual-skill, objective (16 §4–§5, 29). A minimap big enough to read roads/POIs (≥22% of short edge `[Proposal]`) covers threats in the corner it sits in; smaller is decoration that still costs a render.
2. **Iso readability:** a top-down minimap of an iso world is a *different projection* — north-up squares vs diamond ground. Players must mentally rotate; a rotated (iso-aligned) minimap makes "up" ambiguous. Either way it teaches map-reading instead of landmark-reading, against canon preference and `21` attractor design.
3. **Perf:** a live minimap is a second render pass (SubViewport + overhead camera, `UPDATE_ALWAYS`) `[Sourced: Godot SubViewport guidance, §17]`. On a thermally limited phone (29) that pass competes with combat VFX exactly when orientation matters least. A static-texture map (§5) costs ~nothing per frame (§12).
4. **Behaviour:** always-on minimaps train corner-staring and marker- chasing (anti-pattern, `21`); Eclipsia's compact scale + beat cadence (micro-beat 30–45 s `[Proposal, 21]`) means the next attractor is usually on-screen or one bend away — the minimap solves a problem the world design already solves, if we hold `21` to its QC.
5. **Combat clarity:** telegraphs and the Dual-dagger combat layer (D26; idle 0 crystals D24) own the periphery in fights (16 Tier 0/1). Orientation is Tier 2 — occasional, not continuous.

### 3.3 What replaces it (so "no minimap" is not "no help")

- **Objective chip** top-centre/left (16): one line, tap → journal; long-press or map icon tap → map centred on objective.
- **Compass edge ticks** (§4): direction without a map rectangle.
- **Map button** fixed home top-right (16 §4 sketch), ≥48 dp target `[Sourced floor via 16]`, opens map centred on Elyra in ≤100 ms `[Proposal]`, world paused (16 pause rule).
- **Area name toast** on entering a named district/region (16 Tier 2), which builds the player's mental map in words.
- **"Nearest sanctuary" affordance:** in map and on death screen (16 §7.6); never a HUD arrow pointing home during exploration (that inverts dread into commuting) — compass tick for sanctuary only when tracked/pinned or HP-critical prompt accepted (§4.3).

### 3.4 If a minimap is ever added (pre-agreed constraints)

Static map texture cropped in a shader/Control, **not** a live SubViewport render; north-up; player arrow + tracked objective + sanctuary
only (no enemy dots, no POI soup); auto-hide in combat/boss/dialogue; setting default off. Any proposal breaking these needs new playtest
evidence.

## 4. Compass & edge indicators

### 4.1 Form `[Proposal]`

No top compass *strip* (Skyrim-style) — in iso, camera yaw is fixed, so screen direction already encodes world direction; a strip adds a
second frame of reference to learn. Instead: **edge indicators** — small ticks clamped to a safe inset rectangle around the screen edge,
pointing outward toward off-screen targets, sliding along the edge as Elyra moves.

- Tick = icon + optional distance band (near/mid/far chevrons, not metres; metres invite HUD-staring and expose world smallness). Exact distance lives on the map/journal only.
- On-screen target: tick fades out; if markers on, a small in-world diamond floats at the target (§7.3); if markers off, nothing — the landmark itself is the indicator.
- Edge inset respects notch/safe area (29) and never sits under thumbs: ticks on left/right edges fade to 40% opacity in thumb zones `[Proposal]` rather than disappearing (disappearing reads as a bug).

### 4.2 What may tick (hard cap)

At most **3 ticks** `[Proposal]`: (1) tracked objective, (2) player go-pin, (3) context tick — nearest discovered sanctuary *only* when
player pins it or accepts the low-HP prompt. Side quests never tick unless tracked (one tracked objective, 16 §7.2). Undiscovered POIs,
vendors, collectibles: never. A compass that ticks everything is a minimap with worse graphics.

### 4.3 Behaviour rules

- Tick direction computed from world XZ delta in camera space; because iso yaw is fixed, no smoothing lag beyond 100 ms `[Proposal]` ease on appear/disappear. No tick during dialogue/cutscene/boss (16 HUD states), except boss-arena exit if scripted.
- Markers-off mode (§7.2): objective tick becomes a **broad arc** (wide, soft, no icon precision) or disappears entirely per sub-setting "Guidance: Full / Direction / None" `[Proposal]` — default Direction. This is the Elden Ring layer (§2.5): a bearing, not a destination.
- Arrival radius: tick/pin clears within 6 m `[Proposal]` of target or on objective stage advance, whichever first; go-pin auto-clears (BotW §2.3).


## 5. World map screen — touch design

### 5.1 Layout (landscape phone)

```text
┌──────────────────────────────────────────────────────────────┐
│ [✕]  WEST — Briarford Vale        [Journal] [Legend] [◎ Elyra]│ top bar
│        (map canvas: pan / pinch-zoom, fog, icons, labels)    │
│ [filters: Sanctuaries|Quests|Places|Pins]      [＋] [－]     │
│ [selected card: name · region · danger · Travel/Track/Pin]  │ bottom sheet
└──────────────────────────────────────────────────────────────┘
```

- Full-screen, world paused (16 §7.1). One primary action at a time: nothing selected → explore map; POI selected → its card is primary.
- Top bar: region name follows map centre (not Elyra), so panning teaches geography; ◎ button recentres on Elyra; double-tap also recentres (16 §7.3). Legend is a sheet, not a permanent sidebar (phone width).
- Bottom sheet card only on selection; swipe/tap empty map dismisses. Card content per POI type (§10): name, region, one-line lore/function, danger band if relevant, actions (Travel / Track / Place pin / Close).
- Filters are *show/hide* toggles, default all on; filter state persists per save `[Proposal]`. No search box in Ch.1 (POI count small); add list view (§5.7) instead, which doubles as the fast-travel menu.

### 5.2 Pan / zoom / tap — gesture contract `[Proposal values]`

| Gesture | Action | Guardrail |
|---|---|---|
| One-finger drag | Pan, with inertia + edge resistance | Drag threshold 10 dp before pan starts, so taps stay taps |
| Pinch | Zoom about pinch midpoint, 0.6×–3.0× of region fit | Icons/labels counter-scale (§5.4); no rotation — north stays up, ever |
| Double-tap | Zoom step in; double-tap again at max → recentre Elyra | Never double-tap-to-travel (mis-tap = unwanted teleport) |
| Tap POI | Select, show card | Hit area ≥48 dp `[Sourced floor via 16]` even if icon is 24 dp; nearest-POI wins within radius, sanctuaries win ties |
| Tap empty | Deselect; second tap same spot → offer go-pin | Go-pin placement is deliberate, not accidental |
| Long-press empty | Place/move go-pin directly | Haptic tick if available; pin sheet offers stamp types |
| Two-finger tap / ＋－ buttons | Zoom out/in step | Buttons exist for one-handed play; gestures are never the only path |

- Zoom is continuous but **label/icon tiers snap** (§5.4) so text never sits at unreadable in-between sizes.
- Pan bounds: continent bounds + 10% margin; rubber-band at edge, no infinite void, no wrapping. Undiscovered continent still pans (silhouette visible, §6) — forbidding pan into fog teaches players the map is fake.
- Map opens centred on Elyra at "local" zoom (district readable), unless opened from journal objective → centred on objective with Elyra arrow edge-clamped if off-view. Remember last zoom per session `[Proposal]`.

### 5.3 Player position & facing

Elyra arrow: white crystal-diamond (a map glyph only — never a floating idle crystal, D24) with dark `#14101C` outline (§10), always visible, pulse ring on open so the eye lands on it. Facing = movement
facing mapped through the same world→map transform (§11.3); when idle, last facing. Indoors/underground: arrow moves to sub-map (§5.6); on
continent map it sits at the entrance POI with a "inside" badge — never floating over roofs.

### 5.4 Zoom tiers & declutter `[Proposal]`

| Tier | Shows | Hides |
|---|---|---|
| Continent (fit all) | Region names, capitals, discovered sanctuaries, tracked objective, go-pin | Villages' small POIs, stamps, vendor dots |
| Region (default open) | + towns/villages, named places, danger/corruption shading, quest area circles | Individual services |
| Local (max) | + services (vendor/healer/board), stamps, interior entrances, road names | — |

Rules: tracked objective + sanctuaries + Elyra visible at **every** tier (the three questions of §1). Labels never overlap icons: label
collision pass hides lower-priority labels first (priority: sanctuary > objective > capital > town > place > service). Icon size constant in
dp across zoom (counter-scaled), so zooming reveals *more*, not *bigger*.

### 5.5 Player pins `[Proposal]`

Two classes (BotW-adapted §2.3):

- **Go-pin (1):** "take me there" — compass tick (§4), clears on arrival, placed by long-press or card action. Dark `#14101C` route diamond (§10).
- **Stamps (≤30):** persistent notes, map-only, 6 types with shape+colour: danger, loot/return-later, locked/blocked, NPC, resource, question. Optional short label from preset list (no free text in Ch.1 — on-screen keyboard over map is friction; Android-only, PB-D12; revisit §14 (46-Q6)). Delete via tap → card → Remove; "clear all stamps" in legend sheet with confirm.

Pins are save data (§11), stored as map-space coordinates + type, never as scene references, so world edits cannot orphan them.

### 5.6 Interiors, dungeons, verticality

- Building interiors (43): no separate interior map in Ch.1 unless the interior is a dungeon-scale space; small interiors show "inside X" state (§5.3). Roof-occlusion already solves local readability in-world.
- Dungeon/sub-area maps: same screen, swapped canvas + breadcrumb "West › Briarford › Sunken Chapel", back = up one level (16 back rule). Objective in another layer: dotted icon at entrance + card says "Objective inside — entrance here" (Genshin-adapted §2.4).
- Multi-floor: floor selector chips only if ≥2 playable floors; target floor badge on dotted icon. Do not build a 3D map model.

### 5.7 List view (the non-map path)

Map screen toggle: Map | List. List = discovered sanctuaries (travel), tracked/available quests (track), named places (centre map on it).
This serves players who think in names, one-handed use, and fast travel without pixel-hunting a small icon. List rows ≥56 dp `[Proposal, cf.
16 inventory slots]`, sorted: sanctuaries by region then distance.

## 6. Fog, discovery & reveal

### 6.1 Three knowledge states per place

```text
Unknown ──(rumour / quest / signpost / seen landmark)──▶ Rumoured
Rumoured ──(enter reveal radius / attune sanctuary)─────▶ Discovered
Discovered ──(rest at sanctuary / talk / read)───────────▶ Annotated (name+lore on map)
```

- **Unknown:** fogged silhouette only — coastline, mountain mass, region outline (16 §7.3). No name, no icons, no "?" markers. A "?" is a promise of content and a checklist in disguise; Eclipsia does not scatter them.
- **Rumoured:** soft area circle + "rumoured" label style (italic, hollow icon) when an NPC/quest/signpost names a place Elyra has not reached. This is how quests point without exact pins (§7.3 area precision).
- **Discovered:** full icon + name; services appear when individually found/used, not on town discovery (Hollow Knight pin rule §2.2).
- **Annotated:** one-line lore/function on card; reward for rest/talk, never required for travel or tracking.

### 6.2 Fog reveal mechanics `[Proposal]`

- Reveal radius around Elyra while exploring: 60 m world units, soft edge (feathered mask), updated at 4 Hz max, written to a persistent reveal mask texture (§11.4). Roads reveal slightly wider (75 m) — travelling the road literally draws the road, reinforcing route learning.
- Reveal is **live** (not bench-gated, §2.2 reject) and **never re-fogs**. Death does not roll back discovery (Hollow Knight keeps explored rooms on death `[Sourced]`; same here — knowledge is not loot).
- Fog visual: deep dark `#14101C` wash + faint contour/silhouette, **not** black void and not parchment cloud. Discovered land uses the map art (§10.3); the contrast discovered/undiscovered must survive greyscale (16 rule).

### 6.3 Sanctuary pulse

First attunement at a sanctuary reveals a large radius (250 m `[Proposal]`, roughly its district) at lower detail: terrain + roads +
named-place silhouettes, but **not** services/secrets. Fiction: white crystal light "remembers" the land. This replaces BotW towers/Genshin
statues (§2.3–2.4) and makes each sanctuary arrival a map-progress beat. Repeat rests do not re-pulse.

### 6.4 What discovery grants (and does not)

Grants: map icon/name, fast-travel eligibility (sanctuaries), journal place reference, area-name toast on entry. Does **not** grant:
completion %, collectible counts, enemy intel, or auto-reveal of nearby secrets. Discovery toast: small, bottom-safe-area, name + icon, ≤2.5
s `[Proposal]`, queued never stacked, suppressed in combat (shown after).

## 7. Quest markers, tracking & journal integration

### 7.1 Tracking model

- One tracked objective at a time (16 §7.2). Tracking a side quest un-tracks main for guidance purposes only; main quest state untouched. "Track main quest" shortcut always in journal + map card.
- Auto-track: new main-quest stage auto-tracks; new side quest does not steal tracking (toast offers "Track" action). Stage advance keeps tracking; quest completion falls back to main quest, toast says so.
- Tracked objective surfaces in exactly four places: HUD chip, journal detail, map marker/area, compass tick. Same icon, same words (13 §4.5 objective line) in all four — divergence is a bug class (§13 Gate N4).

### 7.2 Marker modes (canon toggle, specified) `[Proposal shape]`

Setting **Quest markers: Full / Direction / Off**, default **Full** for Chapter 1 onboarding, changeable anytime in Settings + journal
header (one tap, no menu dive), applies immediately, persists per device.

| Mode | Map | Compass/edge | In-world |
|---|---|---|---|
| Full | Exact pin or area circle per precision (§7.3) | Icon tick + distance band | Small diamond at target when near/on-screen |
| Direction | Area circle / rumoured label only, no exact pin | Broad arc tick, no distance | Nothing |
| Off | No objective marker (discovered places still shown) | No objective tick (go-pin still works) | Nothing |

Off must be a *supported* way to play the whole main quest (§2.6 rule), not a punishment mode. If a stage cannot be completed in Off by a
fresh tester with journal+world cues, that stage fails QC (§13), however good Full mode feels.

### 7.3 Marker precision — authored per objective stage

Each quest stage declares precision in data (§11.2); writers + level design choose, UI renders. Default by type `[Proposal]`:

| Precision | Use for | Render |
|---|---|---|
| `exact` | Talk to named NPC in a town, interact object, boss door | Pin at target; if target moves, pin follows actor (§11.2) |
| `area` | Search, hunt, find-the-thing, rumoured place | Circle radius 40–120 m `[Proposal]` centred near, not on, the answer; shrinks once when player enters and stage allows ("narrowing") |
| `region` | Travel to a region/town not yet discovered | Rumoured label at region/town, no circle |
| `hidden` | Twist, ambush, "follow quietly", discovery beat | No marker in any mode; journal words carry it; stage must be short/local |

Anti-pattern inside precision: `exact` on a search objective converts looking into walking-to-pin. Review rule: if the fun verb is *find*,
precision is `area` or lower. If the fun verb is *reach/talk/fight*, `exact` is fine.

### 7.4 Journal as guidance (words, not just pins)

Journal detail (16 §7.2 layout) adds a **"How to get there"** line, authored per stage `[Proposal]`: relative direction from a known
landmark ("North-east of the battlefield sanctuary, past the mill ford"), updated if the stage's anchor landmark is undiscovered ("Ask in
Briarford" fallback). Writers own the sentence (13); system owns anchor validity check (§13). Completed stages keep their text —
returning-player recap (16 §7.2).

### 7.5 Objective guidance without marker-chasing (world layer)

Level/writing checklist per main-quest stage (with `21` attractor rule):

1. Destination landmark visible from stage start or from the road bend chain; if not, a nearer attractor (smoke, light, ruin silhouette) points the way.
2. Road/path exists and is the obvious line; shortcut optional/dangerous (`21` routes), never the only readable route.
3. One NPC or signpost within the start area names the destination and direction in dialogue/bark (13), even if the player skips the giver.
4. Lighting/colour: destination uses its region palette; corruption purple and sanctuary white are reserved signals (§10.2), never generic "go here" paint.
5. Arrival reads as arrival: name toast, landmark framing, NPC reaction — the player should know they arrived before the objective ticks.

## 8. Fast travel & sanctuaries

### 8.1 The origin question — canon ambiguity, flagged

Canon: "free sanctuary-to-sanctuary fast travel." Two readings: **(A) Strict:** travel only *from* a sanctuary *to* a discovered sanctuary.
**(B) Convenient:** from anywhere safe (out of combat), travel *to* a discovered sanctuary. CrossCode/Genshin use (B) `[Sourced §2.1,
§2.4]`; Dark Souls-style bonfire travel is (A).

**Proposal: (B) with fiction cover** — Elyra resonates with a discovered sanctuary's crystal (no shards: idle 0 crystals D24, Dual daggers hidden out of combat D26); she travels *to* sanctuary light,
never *from* arbitrary ground to arbitrary ground. Rationale: mobile session length, death already returns her to sanctuary (so (A) mostly
adds a walk to the nearest sanctuary before a menu), and (B) still cannot be used to explore forward — destinations are discovered-only.
**This needs explicit sign-off (§14 (46-Q1))** because it stretches canon wording; implementation must support both via one flag
`require_origin_sanctuary` (§11) so the decision can flip without rework. Until decided, build (B), label BLOCKED in QC (§13), do not
present as canon.

### 8.2 Travel flow (UX wrapper around `20` §12 pipeline)

```text
Map/List → tap discovered sanctuary → card (name, region, danger band, services,
  "last rested" if respawn point) → [Travel] → confirm only if destination is in a
  higher danger band or story-flagged (a travel-card warning only — D28: story flags never gate traversal/loading); else immediate → input lock, crystal-white
  sanctuary-light dissolve (105 owns presentation: fade ≤0.4 s each way) → loading state with destination name + one lore/tip
  line + real progress (20: threaded-load polling, never fake bar) →
  claim/load/verify (20 §12) → arrive facing sanctuary crystal, camera settled,
  autosave (20 §6) → control returns.
```

- No cost, no cooldown, no consumable `[Canon: free]`. Cooldowns on free travel are friction theatre.
- Blocked states explain themselves in the card/button, never silent grey: "In combat", "During story moment", "Undiscovered — reach it on foot first". Blocked in: combat aggro, boss, dialogue, cutscene, falling/climbing, interior dungeon unless at its entrance sanctuary.
- Cancel: during fade before claim, back cancels; after claim, no cancel (state machine integrity, `20` §12) — show progress instead.
- Failure: abort to origin sanctuary with plain message (`20` §12 verify step); never strand, never duplicate Elyra, never lose quest state.
- Loading screen is map-flavoured: destination region silhouette + route line drawn from origin (dark `#14101C` route, §10) — teaches geography while loading, turning wait into orientation. Loading screen only when a real load exceeds ~1 s (105); never fake-wait or pad to show the art.

### 8.3 Sanctuary discovery rules

- **Attune by interaction**, not proximity: reach crystal, prompt "Attune", 1.2 s channel `[Proposal]`, interruptible by damage. Proximity alone (within 25 m `[Proposal]`) marks it *seen*: hollow white icon on map, light visible in world, but no travel/respawn until attuned. Seen-but-not-attuned is a deliberate "come back" hook (BotW shrine proximity rule, adapted §2.3).
- Ch1's sole sanctuary (battlefield, 95; Briarford shrine grants no sanctuary services, identity/IDs pending LEDGER D4): scripted teach (§9.4) — attune, pulse reveal (§6.3), map opens once showing what changed, respawn explained in one line. No other forced map opens in the game.
- Attunement grants: respawn point moves here, fast-travel destination, pulse reveal (first time), autosave (`20` §6), annotation of nearby discovered places. Resting (heal/time) is a separate verb from attuning if design wants it; do not conflate in UI copy.
- Undiscovered sanctuaries are **not** shown on the map, even as "?". Rumour may name a region ("a sanctuary beyond the ford") without a pin. The crystal light column in-world is the advertisement (L0 layer).
- Corrupted/disabled sanctuary (story): icon cracks, travel blocked with reason, respawn falls back to previous sanctuary, journal notes it. Never silently remove a travel point the player relies on.

### 8.4 Spacing & count guidance `[Proposal — spacing owned by 21 §9, synced 2026-12-27]`

- Adjacent sanctuaries on the main route: **400–650 m / 89–144 s pure walk at locked 4.5 m/s /
  3–5 min experienced** (21 §9.1; the earlier "3–6 min" only cohered as
  experienced time). Any main-quest objective ≤90 s pure walk from *some*
  discovered sanctuary once discovered (D28: regions are never border-locked; early walk-in is exploration without unlocks); boss runback ≤45 s (21).
  Closer spacing makes walking obsolete; wider makes death a commute.
- West total: **3 sanctuaries** across chapters (21 spacing; Ch.1 = battlefield sanctuary, Aldenmere outer Ch.2, Millow/South-road Ch.3–4);
  **Chapter 1 has exactly 1** (95). Shrines are not sanctuaries
  — Banner Road/Briarford shrine status pending LEDGER D4, do not seed. Continent total follows region design, not a quota;
  every capital and every region entry gets one. Count is a level-design
  output, QC checks the *times*, not the count (§13 Gate N5).

### 8.5 Arrival safety

- Arrival point: authored spawn at crystal, facing outward landmark, outside NPC dialogue trigger radii — **no auto-dialogue, no quest trigger, no ambush** within 10 m / 5 s of arrival `[Proposal]` (Genshin lesson §2.4). Enemies do not aggro during fade-in.
- Time/weather on arrival: whatever world state says (`20` world deltas); fast travel is not a time-skip unless resting explicitly is.
- Companions/quest NPCs: pinned actors re-resolve per `20` §11; travel never despawns a quest-critical NPC into an unloaded cell without a journal-visible location update.

## 9. Guidance in the world (L0) — navigation level rules

### 9.1 Landmark hierarchy (with `21`)

Global (multi-region silhouette: Threnos spire), regional (one per region), local (town shrine/tower, sanctuary crystal). Map icons use the
same silhouettes as in-world landmarks (§10) so map↔world matching is visual, not verbal. A landmark that cannot be recognised from its map
icon fails review.

### 9.2 Sanctuary light & sound

White crystal light column/beam visible over roofs/trees at district scale, gentle pulse; soft chime within ~30 m `[Proposal]`, directional
enough to follow around a corner (Hollow Knight Cornifer-hum lesson §2.2). No other white light columns in the world — reserve the signal
(colour law §10.2). Corruption purple glow is the anti-landmark: visible corruption, never a destination the marker would choose; danger itself is RED (PB-D5), never purple.

### 9.3 Roads, signposts, NPC directions

- Roads are drawn on the map only where revealed (§6.2 wider reveal) and are walkable, event-bearing lines (`21`), not texture stripes.
- Signposts at route forks: carved place names + direction, readable on approach (interact shows journal-style text for phone legibility). Signpost text and map names must match exactly — one name registry (§11.1), no synonyms.
- NPC direction barks reference landmarks the player can see or has discovered; writers check anchor validity like §7.4.

### 9.4 Chapter 1 teaching order (with `33`)

Teach one verb at a time, in fiction, each immediately used:

1. Follow light/road to Briarford (L0 only, no map yet).
2. Attune sanctuary → pulse reveal → forced map open once (§8.3): "white diamond = sanctuary, arrow = you."
3. Track first objective; marker modes shown in one card, default Full, player may switch to Direction/Off right there (canon toggle taught, not buried).
4. Place a go-pin / stamp on a visible place, walk to it, watch it clear.
5. Fast travel between sanctuaries — **DEFERRED**: Ch.1 has exactly 1 sanctuary (battlefield, 95; identity/IDs pending LEDGER D4 — do not seed a Briarford sanctuary), so no pair exists to teach with; teach on first second sanctuary (Ch.2), until then the card explains travel without a live trip.
6. Rumoured place: NPC names a place, area circle appears, player finds the exact spot by looking — teaches precision (§7.3) before it matters.

No step may require reading a help page. If a tester asks "how do I…", the teach failed, not the tester (§13 Gate N1).

## 10. Map art production & icon/colour law

### 10.1 Rendered vs hand-drawn — decision `[Proposal]`

**Hybrid: rendered base for truth, hand-painted pixel pass for identity, runtime vector-style overlays for information.**

| Layer | Source | Why |
|---|---|---|
| Terrain/coast/roads base | Orthographic top-down render of the actual world (editor capture per region, north-up), then paint-over | Geography cannot drift from level design; roads/coast match walkable truth; re-render on world change is a button, repaint is not |
| Stylisation | Hand pixel paint-over: region palette, contour shading, tree/rock glyphs, corruption lobes | Pure render looks like a satellite screenshot, breaks pixel-texture identity (30-art-direction-bible); pure hand-drawn drifts and costs weeks per region |
| Icons/labels/fog/pins | Runtime Control drawing from data (§11) | Discovery state, tracking, filters, zoom tiers are dynamic; baking them into art is the classic map bug |

Production rules:

- Capture at 2× final map texture resolution `[Proposal]`; final continent texture ≤4096×4096, region tiles 2048×2048 if needed (§12). Pixel-crisp: nearest-neighbour where the art is pixel, linear only on fog feather.
- Paint-over works on a locked render underlay; any geography change (road moved, coast edited) triggers re-render + diff review — paint layer must be re-checked against diff, sign-off recorded.
- Map art is **not** a screenshot substitute for visual QC of the world (master directive: real renderer captures for world proof). Map capture is a production input, labelled as such.
- Day/night/weather do not change map art. Corruption spread by story state = separate overlay mask toggled by flag, not repainted base.
- Interior/dungeon maps: same pipeline, smaller canvas, breadcrumb (§5.6).

### 10.2 Colour law (map) `[Canon anchors + proposal assignments]`

| Colour | Means | Never means |
|---|---|---|
| **White / crystal-white** | Sanctuary, Elyra arrow, attunement light `[Canon: white crystal = Elyra/sanctuary only]` | Generic POI, loot, vendor |
| **Dark `#14101C`** | Route/go-pin, player authorship, fog wash, UI surfaces (16 identity) | Danger, corruption |
| **Purple** | Corruption, corrupted places/enemies `[Canon]` | Danger (danger is **RED**, PB-D5), quest objective, player pin, "magic" decoration |
| **Red** | Danger/hostile telegraphs `[Canon PB-D5]` | Corruption, objective, decoration |
| **Gold** | Tracked objective accent + UI trim only (16) | Currency on map, rarity, sanctuary |
| **Blue / navy** | Allowed colour (PB-D4): water/terrain and Elyra's blue segmented spine core on the back (no chest core) where shown | Danger (RED, PB-D5), corruption, objective, sanctuary — blue is never a ban/violation |
| Region palettes | Terrain/district identity (21 region sheets) | Marker semantics — a green icon must not mean "safe" by accident |

Every icon also differs by **shape** (16 greyscale rule): sanctuary = filled white diamond in ring; objective = gold diamond outline; go-pin
= dark `#14101C` teardrop; town = house glyph; capital = larger house + banner; vendor = dot-in-square; healer = cross-in-circle; danger = triangle;
corrupted = cracked diamond, purple; rumoured = hollow version of its icon; seen-not-attuned sanctuary = hollow white diamond. Greyscale
capture is a QC gate (§13), not a nicety.

### 10.3 Icon & label production

- One icon atlas for map family (16 §13), authored at 96×96, displayed 24–36 dp `[Proposal]`, mipmapped; silhouette-first design reviewed at 24 dp on a real phone in sunlight (29), not at 400% in an editor.
- Labels: text rendered runtime (never baked), parchment-white with dark `#14101C` halo/shadow, size tiers by place rank, collision pass §5.4. Region names letterspaced caps; place names sentence case; rumoured italic.
- New POI type = new shape + legend entry + filter decision + data enum (§11) in one ticket; no icon ships without its legend row.

## 11. Data model

Plugs into `20-save-streaming.md`: stable string IDs, definitions in `res://`, save holds state only, unknown IDs dropped-and-logged.

### 11.1 Registries (authored definitions)

```text
PoiDef
  id            "poi.west.briarford" / "<sanctuary_id pending LEDGER D4 — do not seed, 95>"
  kind          sanctuary|capital|town|village|place|service|dungeon_entrance|danger|landmark
  name_key      single name registry (§9.3), signpost+map+journal
  region_id     "region.west"
  world_pos     Vector3 (authored anchor; services may offset)
  icon_id       atlas key (§10.3)
  danger_band   int, for card + travel confirm (§8.2)
  reveal_radius float (discovery trigger, §6.1)
  lore_key      annotation line (§6.1), optional
  parent_poi    interior/dungeon parent (§5.6), optional
  flags         travel_destination, respawn, pulse_reveal…
```

### 11.2 Quest target binding

```text
ObjectiveStage (extends 13/20 quest stage)
  target_kind   poi | actor | area | none
  target_id     poi id / actor id (never node path, 20 §4)
  precision     exact | area | region | hidden   (§7.3)
  area_radius   metres, when precision=area
  anchor_poi    landmark for "how to get there" line (§7.4)
  direction_key authored direction sentence (13)
```

Runtime resolution: `exact+actor` → live actor position if cell resident, else actor's authored home POI, else region label (marker degrades
gracefully, never points into unloaded void — `20` §10 rule). `area` centre is authored, not computed from the answer's exact position.

### 11.3 World → map transform

One affine transform per map canvas, defined by two authored corner anchors (world XZ → map UV), stored in map definition, unit-tested:
continent corners + Ch1 battlefield sanctuary + one far POI must round-trip world→map→world within 1 m `[Proposal]`. North = −Z (or as authored,
but one convention, documented on the map definition, never per-region). Iso camera yaw does not enter the transform; map is north-up
(§5.2), compass ticks convert via camera basis separately (§4.3). Any world resize/reposition invalidates anchors → re-capture (§10.1) +
re-test.

### 11.4 Save state (per slot, extends `20` §4 schema)

```text
map_state
  discovered_poi_ids[]   seen_poi_ids[]   annotated_poi_ids[]
  attuned_sanctuary_ids[]   last_sanctuary_id (20 already owns)
  reveal_mask            compressed texture/tiles (§12), versioned
  go_pin                 {map_uv, placed_at} | null
  stamps[]               {map_uv, type, label_key?}  (≤30)
  tracked_quest_id       (quest state itself owned by 20)
  map_filters, last_zoom_tier (per save; marker mode is per device §7.2)
  require_origin_sanctuary    design flag, not player-facing (§8.1)
```

Rules: discovery/attunement writes are idempotent and autosave-triggering (`20` §6). Reveal mask versioned with map art version; on art
version bump, mask is resampled, never discarded (player knowledge survives patches). Stamps/go-pin in map UV survive world edits; if a
stamp lands in new water/cliff, it stays — it is the player's note, not truth.

### 11.5 Events (single source of truth)

`poi_seen`, `poi_discovered`, `sanctuary_attuned`, `objective_tracked`, `objective_stage_changed`, `marker_mode_changed`, `travel_requested/
arrived/failed`. HUD chip, journal, map, compass subscribe; none polls quest state per frame. Marker rendering is a pure function of (stage
precision × marker mode × discovery state) — testable headless.

## 12. Performance & memory budget `[all proposal, validate per 29]`

| Item | Budget | Notes |
|---|---|---|
| Map open to interactive | ≤100 ms | Texture + icons resident or streamed during pause fade; no hitch (16) |
| Map pan/zoom | Display refresh, 0 allocations/frame | One Control canvas, pooled icon nodes; label collision only on tier change |
| Compass ticks | ≤0.1 ms/frame | 3 ticks max (§4.2), math only, no raycasts |
| Fog reveal update | 4 Hz, ≤0.5 ms | Stamp circle into mask texture region; dirty-rect upload |
| Continent map texture | ≤4096², ≤16 MB GPU (compressed) | Region tiles streamed if continent grows; Ch.1 West-only build ships West tile + silhouette rest |
| Reveal mask | ≤1024² continent, R8, ≤1 MB GPU; save ≤256 KB compressed | Tile it if save size bites; never store per-cell booleans in JSON |
| Icon atlas | 1 atlas, ≤2048² | Shared with journal/legend (16 §13) |
| Live minimap render | **0 — does not exist** (§3) | The saving that pays for combat VFX headroom |
| Fast-travel load | Real progress; target ≤3 s sanctuary→sanctuary on test phone | Owned by `20` streaming; UX must not fake or pad (§8.2) |

Memory rule (D27: no hard RAM cap, guides/WARN debt only): map textures load on first map open and may stay resident (cheap); dungeon sub-maps unload on exit. No SubViewport for
map/minimap in Ch.1 — if §3.4 ever triggers, its budget comes from VFX, reviewed explicitly, update mode `WHEN_VISIBLE`/throttled, never
full-res `UPDATE_ALWAYS` `[Sourced engine guidance §17]`.

## 13. QC gates — PASS / FAIL / NOT RUN / BLOCKED
**Gates (2026-12-28): NOT RUN;** owner = 46 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

Maker ≠ QC (master directive). Visual proof = real Blazium renderer capture on device, inspected internally, sent to Neonyne only on ask.
Until a gate is run, its status is **NOT RUN** — never implied PASS.

| Gate | Test | PASS bar `[Proposal]` |
|---|---|---|
| **N1 First navigation** | 5 fresh testers, Ch.1 opening → battlefield sanctuary → first objective, markers Full; then repeat segment markers Off | ≥4/5 complete both without help; zero "how do I open map/travel" questions |
| **N2 No-minimap validation** | Same route, orientation questions at 3 stops ("point toward sanctuary/objective") | ≥4/5 point within 45° using world+compass; else §3 decision reopens with data |
| **N3 Map usability** | Timed tasks on phone: find sanctuary, place go-pin, track side quest, filter pins (DEFERRED leg: fast-travel task — no Ch1 fast-travel network, 95) | Each ≤15 s, ≤1 mis-tap, one-handed completion possible via list view |
| **N4 Guidance consistency** | Scripted audit: every main stage has precision, anchor, direction line; HUD/journal/map/compass strings+icon match | 100% stages pass audit; mismatch = FAIL, not warning |
| **N5 Travel spacing (DEFERRED — 1 Ch1 sanctuary, no adjacent pair to time, 95)** | Timed walks: adjacent sanctuaries; objective→nearest sanctuary | Within §8.4 bands on main route |
| **N6 Fast-travel integrity (DEFERRED with N5; origin-rule leg BLOCKED on 46-Q1)** | Every sanctuary pair, spam taps, background/resume mid-load, travel while quest actor pinned (with `20` §14) | Exactly one consistent arrival; no soft-lock, dupe, or lost state |
| **N7 Fog/discovery** | Reveal persistence across death/save/patch-mask-resample; undiscovered = no icons/names but never border-closed (D28 walk-around/early-visit, no unlock); pulse grants no services | All hold; any spoiler icon in fog = FAIL |
| **N8 Marker-off completion** | Full main quest (Ch.1) markers Off, journal+world only | Completable without external guide; stuck points logged as level/writing defects |
| **N9 Legibility** | Greyscale + sunlight + smallest phone captures: icons, labels, fog contrast, tick visibility | All §10.2 shapes distinguishable; labels readable at region tier |
| **N10 Perf** | Map open/pan, compass in worst combat view, fog update, travel load on test phone (29 method) | Within §12 budgets; thermal soak no regression |

**BLOCKED** examples: N6 origin-rule portion until §14 (46-Q1) decided; any gate needing a second region before West is built; device gates
without device access — report BLOCKED/NOT RUN honestly in the digest (approved update format), never estimate a PASS.

## 14. Open decisions (need coordinator / Neonyne where marked)

> Namespace: local decisions in this file are **46-Q<n>** (renamed from this file's former local PB-D<n> labels, Playbook cycle 3); **PB-D<n>** alone always means the BOUNDARIES locks PB-D1–PB-D15.

| # | Decision | Proposal in this file | Owner |
|---|---|---|---|
| 46-Q1 | Fast-travel origin: strict sanctuary→sanctuary (A) vs anywhere-safe→sanctuary (B) (§8.1) | (B), flag-supported | **Neonyne** (canon wording) |
| 46-Q2 | No live minimap Ch.1 (§3) | Adopt; revisit only on N2 data | Coordinator + Level/UI; Neonyne informed (29 sketch changes) |
| 46-Q3 | Marker default Full vs Direction (§7.2) | Full for Ch.1 teach, choice offered immediately | Coordinator, playtest N1 |
| 46-Q4 | Compass tick in Off mode: arc vs none (§4.3) | Sub-setting, default Direction arc | Coordinator |
| 46-Q5 | Rest vs attune as separate sanctuary verbs (§8.3) | Separate copy, maybe same interaction | Game design + writing |
| 46-Q6 | Stamp free-text labels (§5.5) | Preset labels Ch.1 | Coordinator |
| 46-Q7 | Recent-trail on map (§2.3) | Not in Ch.1 | Coordinator, only on tester demand |
| 46-Q8 | Sanctuary count/spacing, West total (§8.4; Ch.1 = 1, 95) | 3 total, time-banded | Level design, Gate N5 |
| 46-Q9 | Map art paint-over style sign-off (§10.1) | Hybrid pipeline, style sample first | Art lead; identity-level sample to Neonyne if it changes look |
| 46-Q10 | Danger band shown on travel card (§8.2) | Show band word, not level number | Coordinator |

## 15. Anti-patterns (reject in review)

1. **Marker-chasing by design:** exact pin on a find/search objective; route line to destination; distance counter as primary HUD.
2. **Checklist map:** "?" icons, exploration %, collectible pins, undiscovered POI silhouettes with names.
3. **Minimap creep:** enemy dots, POI soup, live SubViewport render "because the corner looked empty."
4. **Spoiler fog:** services/secrets revealed by pulse, rumour, or zooming into undiscovered land.
5. **Travel as exploration:** undiscovered destinations, player-placed travel points, travel into interiors/dungeon depths.
6. **Arrival hijack:** dialogue/ambush/quest trigger on sanctuary spawn.
7. **Two truths:** signpost name ≠ map name; journal direction anchor undiscovered; map art geography ≠ walkable geography.
8. **Silent blocks:** greyed Travel with no reason; marker pointing into unloaded cell; objective with no journal direction.
9. **Pin soup:** unlimited pins, free-text everywhere, pins that tick on compass (only go-pin ticks, §4.2).
10. **Colour-law breaks:** purple objective or purple danger (danger = RED), white vendor, gold sanctuary, dark `#14101C` danger — or any meaning carried by colour alone.
11. **Map as loading pad:** artificial delay to show art; fake progress bar. 12. **Withholding basics:** buying map/position/compass
function; re-fogging on death; discovery lost on patch.

## 16. Build order (Chapter 1 slice)

1. Data registries + transform + headless marker-function tests (§11).
2. Static West map canvas: pan/pinch/tap, Elyra arrow, sanctuary icons, fog mask reveal (§5–§6) — greybox geography render is fine internally, labelled prototype, replaced before playable claim (16 rule).
3. Journal tracking + marker modes + precision rendering (§7).
4. Compass edge ticks (§4); objective chip wiring (16).
5. Sanctuary attune/seen/pulse (§8); fast-travel flow over `20` pipeline is code-path only in Ch1 — no network/teach until a second sanctuary exists (Ch2, 95).
6. Pins/stamps + list view + filters/legend (§5.5, §5.7).
7. Map art paint-over pass + icon atlas final (§10); greyscale review.
8. Teach sequence (§9.4) with `33`; Gates N1–N10 (§13) by independent QC.

Each step: Inspect → Research → Design → Prototype → Implement → Test → Capture → Review → Improve (master loop). Do not build
continent-scale map features (region tiles, search, trail) before West passes N1/N8.

## 17. Sources

Reference-game and engine facts `[Sourced]` above; design synthesis is Eclipsia's own. Accessed 2026-12-27.

- Alabaster Dawn (map reminders, landmark/checkpoint fast travel, chosen guidance): https://games.gamingtrend.com/alabaster-dawn · https://www.gamebrief.net/blog/alabaster-dawn-map-guide-2026
- CrossCode fast travel (free, discovered landmarks, not in battle): https://twinfinite.net/guides/crosscode-fast-travel/ · https://www.switchaboo.com/crosscode-switch-review/ · map-entry friction: https://fingerguns.net/reviews/2020/07/08/crosscode-ps4-review-mmo-memories-mmo-problems/
- Hollow Knight map/quill/bench/compass/pins: https://hollowknightinteractivemap.com/guides/map-and-quill · https://www.superjumpmagazine.com/getting-lost-by-design-in-hollow-knight/ · https://saschb2b.github.io/game-mechanics/games/hollow-knight/map-and-discovery
- Breath of the Wild towers/stamps/pins: https://www.zeldadungeon.net/wiki/Sheikah_Slate · https://stamen.com/cartographers-play-video-games-a-review-of-the-map-in-the-legend-of-zelda-breath-of-the-wild/
- Genshin Impact map/pins/waypoints/layers: https://genshin-impact.fandom.com/wiki/Map · https://genshin-impact.fandom.com/wiki/Teleport_Waypoint
- Elden Ring Guidance of Grace / beacons / map fragments: https://www.bandainamcoent.com/news/elden-ring-introduction-part-3-gameplay-overview · marker-precision framing: https://www.cloudspress.com/do-quest-markers-ruin-exploration-in-rpgs-frequently-asked-questions/
- Godot SubViewport minimap cost/update modes: https://uhiyama-lab.com/en/notes/godot/subviewport-techniques/

*End of workflow 46. Update `[Proposal]` values with device/playtest data as Gates N1–N10 run; record 46-Q1–46-Q10 decisions here and in
canon/docs in the same cycle they are made.*
