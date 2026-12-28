# 09 — UI/UX Role: Eclipsia

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).
> **Companion topics (61–120):** 64, 67, 71, 77, 78, 80–83, 88, 92, 94, 96, 98, 105–107.
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> **Project:** Eclipsia — mobile-first isometric action RPG (brief for this
> role file: "mobile 3D iso"; canonical master directive on disk says
> Blazium 0.9.149 / GDScript, 3D isometric pixel-texture, Android mobile-only (no desktop) —
> see §11.1. This role is deliberately renderer-agnostic so it survives
> either reading; where the two differ, the difference is flagged).
> **Identity anchors given in the brief:** navy / gold UI, text dialogue
> (no voice acting).
> **Status of numbers:** **(L)** locked Eclipsia rule from canon/brief,
> **(S)** sourced starting point from a cited guide, **(T)** to-tune
> placeholder to be replaced by playtest/device data. Never present
> (S)/(T) as locked canon.
> **Process authority:** `../../studio/OPERATING-CONTRACT.md`
> (canon §35) governs process; `gdd-canon.md` governs story/design facts.
> Core loop: Inspect → Research → Design → Prototype → Implement → Test →
> Capture → Review → Improve. Makers never self-QC proof claims.

---

## 1. Purpose

The UI/UX role owns **everything the player reads, taps, and navigates
that is not the world itself** — and, just as much, the *absence* of UI
where the world should speak. In a fast isometric action RPG on a phone,
UI failure is gameplay failure: a thumb covering Elyra, a skill button
8 px too small, a dialogue box that teaches players to mash through the
story, a gold-on-navy label that vanishes in sunlight.

One-sentence charter:

> **Make every decision the player must make readable in one glance,
> reachable by the correct thumb, and reversible or confirmable —
> without ever covering the fight, the character, or the next threat.**

Success looks like:

1. A new player finishes Chapter 1's opening without asking "what do I
   tap?" — onboarding is diegetic/contextual, not a manual.
2. In combat, the player can state HP, form, cooldowns, and objective
   after a <1 s glance, and never mis-taps dash for ultimate.
3. Dialogue is *read*, not skipped: short lines, clear speaker, choices
   that look like choices, a log for missed lines.
4. The same screens work at 60 FPS design-target devices (120 gated opt-in) and on a small,
   notched, low-end Android phone in landscape, with large text on.
5. Navy/gold identity is unmistakable in a screenshot with the world
   cropped out — and still passes contrast rules (§6.3).

The role is **not**: marketing/store art, world/level art, icon
illustration as a standalone art task (icons are consumed here, produced
with Art — §8), writing dialogue text (Writers own words; UI owns how
words are presented), or combat tuning (Combat owns numbers; UI owns
how numbers are shown).

---

## 2. Responsibilities

### 2.1 Owns outright

| Area | Scope |
|---|---|
| Information architecture | Screen inventory, navigation stack, pause behaviour, back/escape/Android-back semantics for every screen |
| HUD | HP/resource, form + skills + ultimate, dash, objective tracker, minimap/compass decision, boss bar, status effects, damage numbers policy, interact prompt, toasts/banners queue |
| Touch controls layout | Virtual joystick (or tap-to-move decision with Combat/Game Design), skill arc/cluster, dash placement, left-handed mirror, control size/opacity/reposition settings |
| Menus & panels | Title, pause, settings (incl. accessibility), save/load slots, character/crystal progression, inventory (consumables/key items — see §11.4, no conventional gear), quest journal, map + sanctuary fast-travel, codex/lore, shop/trade if any, death/respawn-to-sanctuary, chapter-complete |
| Dialogue presentation | Text box, name plate, portrait frame, typewriter rules, choices, log/history, skip/auto policy, text-speed + text-size settings |
| Design system | Navy/gold tokens, typography scale, spacing scale, panel/button/slot states (normal/pressed/disabled/focused/selected/locked), nine-patch/StyleBox specs, icon grid + naming, motion/feedback timings |
| Accessibility (UI side) | Contrast, text scaling, touch targets, colour-independent meaning, reduced motion/flash, remappable/scalable controls, subtitle-equivalent for audio cues (with Audio) |
| Localisation readiness | String keys (no baked text in images), expansion room, RTL/numeral notes, longest-string testing |
| UI implementation in engine | Blazium/Godot `Control` scenes, one project `Theme`, anchors/containers, safe-area handling, touch focus order (mobile-only) |
| UX research & playtest of UI | Task-based tests ("equip/switch form", "find objective", "change text size"), mis-tap logging, first-session funnel notes |

### 2.2 Shares

- **With Combat:** skill/ultimate/dash affordances, cooldown language,
  telegraph-vs-HUD layering, damage-number and hit-feedback policy,
  input buffer feel (200 ms, L) as *perceived* responsiveness.
- **With Audio:** every UI sound trigger list (confirm/cancel/error/
  open/close/quest-complete…), haptics policy, ducking during dialogue.
- **With Writers:** dialogue line-length budget, choice wording length,
  journal/objective phrasing templates, tutorial text.
- **With Level/World:** map markers, objective marker toggle behaviour,
  sanctuary/fast-travel presentation, region name cards.
- **With Art:** icon style family, portrait framing, panel ornament
  density, rarity/element colour language (never colour alone).
- **With Engineering/Performance:** draw-call/atlas budget for UI,
  event-driven HUD updates (no per-frame rebuilds), save/settings schema.
- **With QA:** device matrix, screenshot regression set, accessibility
  checklist sign-off (independent — §9).

### 2.3 Explicitly does not own

Game balance numbers, enemy design, story content, music/SFX creation,
store listing, monetisation design (none assumed — do not invent
currencies, energy timers, or gacha trays; see anti-patterns §10).

---

## 3. Inputs

Do not start a screen from a blank canvas. Required inputs, in order:

1. **Canon/design truth:** `gdd-canon.md` + handoff docs 00–07
   (gameplay, art, roadmap/acceptance). Locked facts that shape UI:
   three shard forms (Dual Blades / Sword / Scythe), 3 skills +
   ultimate per form, ultimate also damages Elyra (never below 1 HP),
   dash, soft auto-aim, sanctuaries = respawn + fast travel,
   levels + crystal progression, **no conventional gear**, text-only
   dialogue, optional quest-marker toggle, ≤6 enemies / ≤3 telegraphs,
   telegraph floor 0.45 s (all L, master directive ruling 4).
2. **A player-task statement** per screen: "The player comes here to
   ___; they leave when ___; the one primary action is ___."
   If nobody can write this, the screen is not ready to design.
3. **Data contracts from Engineering/Game Design:** what fields exist
   (HP max, cooldown seconds, quest states, item stacks), their real
   ranges and longest values (max level, 7-digit currency if any,
   longest skill/item/NPC name) — layout is tested against extremes,
   not averages (S).
4. **Art direction:** navy/gold identity, Elyra C "Battlefield
   Wanderer" hood-off identity, icon style family, portrait set,
   game Icon B (crystal eclipse) as a motif source.
5. **Platform constraints:** landscape-first (T — confirm; action RPG
   two-thumb play assumes landscape), Android safe areas/notches/
   gesture bars (touch only; no desktop input),
   60 FPS design target, 120 gated opt-in (29/52) ⇒ UI must be cheap.
6. **Benchmarks:** ≥3 reference games for substantial work (L, studio
   rule). For mobile iso ARPG UI, benchmark *specific screens*
   (HUD cluster, dialogue, journal, map) in shipped titles, note what
   to steal and what to refuse, and record it in the ticket — never
   copy a competitor's trade dress.
7. **Prior playtest/QC findings** and the current screenshot set from
   the real Blazium renderer (internal capture mandatory for visual
   work, L; sent to Neonyne only on ask).

**Missing-input rule:** if a data contract or canon fact is missing,
design the layout with a labelled (T) assumption, log the open
question in the handoff, and do not silently invent a system
(e.g. a mana bar, stamina, or gear slots) to fill the space.

---

## 4. Outputs

Every UI ticket ships the same bundle; a lone PNG is not a deliverable.

| # | Output | Format / where |
|---|---|---|
| 1 | Screen spec | Markdown in ticket/repo: purpose, entry/exit, primary action, all states (empty/loading/full/locked/error), data fields + extremes, back behaviour |
| 2 | Wireframe → visual mock | At real device aspect ratios (e.g. 19.5:9, 16:9, 4:3 tablet check), with safe-area overlay and thumb-zone overlay |
| 3 | Design-system delta | New/changed tokens, components, icon list — or "no new components" stated explicitly |
| 4 | In-engine implementation | Blazium `Control` scene(s) + `Theme` entries; no per-screen one-off colours/fonts |
| 5 | Assets | Nine-patch panels / StyleBox textures, icons (transparent PNG, no baked text), each with slice margins documented |
| 6 | String table entries | Keys for every label; no hard-coded display strings in scenes |
| 7 | Sound/haptic trigger list | Event names handed to Audio (§8); silent-by-design also stated |
| 8 | Test evidence | Real-renderer captures: normal, large-text, longest-string, low-HP/boss/full-inventory states; device or emulator matrix noted honestly (PASS/FAIL/NOT RUN) |
| 9 | Handoff note | What changed, what is (T) awaiting playtest, open questions, rollback path |

Standing outputs the role maintains continuously:

- **UI design system doc** (tokens, type, components, icon grid).
- **Screen inventory / navigation map** (every screen, how reached,
  what pauses the game).
- **Accessibility checklist** with current status per screen.
- **Screenshot regression set** (same states, re-captured each milestone).

---

## 5. Workflow

Follow the master loop; the UI-specific shape of each step:

### 5.1 Inspect
Play the current build (or watch capture) as a new player. List every
moment of "where do I look / what do I tap / did that work?" before
designing anything. Check the existing `Theme` and screen inventory —
reuse a component before inventing one.

### 5.2 Research
Benchmark ≥3 references for the screen in question (L). Extract
*patterns* (cluster geometry, hierarchy, state language), not artwork.
Check platform guidance numbers (§6) rather than remembering them.

### 5.3 Design (paper before pixels)
1. Write the player-task statement (§3.2).
2. Rank information into three tiers (S): **Critical** (always visible:
   HP, active threat/boss, objective), **Important** (contextual:
   cooldowns, form, minimap), **Optional** (menu-only: detailed stats,
   journal, codex). Anything that cannot be tiered does not go on HUD.
3. Wireframe in greyscale at device aspect ratio with thumb zones.
   Hierarchy must work without colour or ornament.
4. Apply navy/gold system (§6.3); check contrast numerically.
5. Specify every state, including empty, locked, disabled-with-reason,
   and error. A disabled button that doesn't say *why* is a bug.

### 5.4 Prototype
Greybox in-engine early (internal only; placeholder art is never left
in the game, L). One main panel at a time on a **screen stack**:
push/pop, top screen owns input, Android Back / Escape / swipe-down
all pop (S). Test the stack, not just the screen: pause → settings →
back → resume must never unpause the world by accident or lose state.

### 5.5 Implement
- One project `Theme` resource; `StyleBoxTexture` (nine-patch) for
  panels/buttons so every control inherits the look; `NinePatchRect`
  only for standalone boxes, behind a `MarginContainer` (S).
- Anchors + containers, never absolute pixel placement for anything
  that must survive aspect-ratio change. Query
  `DisplayServer.get_display_safe_area()` and pad the root container (S).
- Event-driven updates: HUD elements refresh when values change, not
  every frame; never rebuild a panel under the player's finger (S).
- Fixed-width numeric slots / tabular figures so HP, timers, and
  counts don't jitter layout as digits change (S).
- Touch order set for every interactive control,
  with a visible focus ring distinct from pressed state (S).

### 5.6 Test
- **Glance test:** screenshot shown 1 s — can a tester report HP band,
  form, objective? If not, hierarchy failed.
- **Thumb test:** on device (or honest NOT RUN): primary actions in
  easy thumb zones, no cross-screen reaches during combat, mis-tap
  rate observed in a 5-minute fight.
- **Extreme-content test:** max values, longest names, +30% string
  expansion (localisation proxy), large-text setting at maximum (S).
- **State test:** empty inventory, full inventory, locked form,
  ultimate on cooldown, HP at 1 (post-ultimate floor), boss + dialogue
  interruption, death during panel-open.
- **Interrupt test:** incoming call/app switch, rotation lock, Android
  Back from every screen, resume after kill.

### 5.7 Capture
Real Blazium renderer captures of every state (L, internal). Mock/PIL/
concept images never substitute for proof. Captures go to Neonyne only
when asked (L).

### 5.8 Review
Independent review/QC (§9) — maker does not sign off own screens.
Reviewer checks spec vs build, contrast numbers, target sizes, and
plays the task cold.

### 5.9 Improve
Log playtest findings as tickets with severity; tune (T) numbers
(button sizes, cluster radius, typewriter speed) from data, and
record the change + reason in the design-system doc.

**Cadence:** UI joins at concept stage of any feature that surfaces to
the player — a feature designed without its screen arrives as a
retrofit and always costs more. UI is "done" per feature only when
its states, strings, sounds, and accessibility pass are in.

---

## 6. Design standards (the numbers)

### 6.1 Touch & thumbs (S)
- Minimum touch target **48×48 dp** (Android guidance; Apple floor is
  44×44 pt) — treat as a floor, not a target. Primary combat actions
  **56–64 dp** (T within sourced range).
- **≥8 dp** gap between adjacent targets; more between actions with
  opposite outcomes (dash vs ultimate must never be neighbours at
  minimum spacing).
- Landscape two-thumb layout: left thumb = movement, right thumb =
  actions; never require crossing. Centre of screen stays clear —
  that is where Elyra, enemies, and telegraphs live.
- Tappable area may be larger than the visible glyph; size for the
  fingertip, not the icon.
- Every press gives instant feedback: visual first (scale/pressed
  state ~80 ms), then sound, then haptic — never skip visual (S).
- Destructive/irreversible actions (delete save, spend rare crystal)
  confirm once, with the safe choice as the easy tap.
- Left-handed mirror layout + control size (80–120%) + opacity
  settings are standard expectations, cheap if planned from day one.

### 6.2 Text & readability (S)
- Body text floor ~**16 px at design size** (14 absolute minimum for
  captions); dialogue text independently scalable, target up to
  **200%** without loss of content/function.
- Line length for dialogue ~**45–75 characters**; narrow box, not
  edge-to-edge. Line spacing ≥1.5 for paragraph text.
- One clear sans/display pairing: a characterful display face for
  titles/name plates only, a plain readable face for body — and a
  non-stylised alternative if the display face hurts legibility.
  Fonts must be licence-clean for commercial shipping (check before
  use; record provenance).
- Never bake text into panel/icon art (localisation, scaling).

### 6.3 Navy/gold system (brief L; values T — verify contrast)
Proposed starting tokens, to be confirmed against real captures:

| Token | Starting value (T) | Use |
|---|---|---|
| `navy-900` | `#0B1226` | Panel base, dialogue box |
| `navy-700` | `#16224A` | Raised panel, button normal |
| `navy-500` | `#24356E` | Button pressed/selected fill |
| `gold-500` | `#C9A227` | Borders, ornaments, icons, name plates |
| `gold-300` | `#E8C96A` | Highlights, focus ring, important numerals |
| `parchment` | `#F2EAD8` | Body text on navy |
| `danger` | reserved red, shape+icon paired | Telegraphs, low HP, self-damage warning |
| `success` | reserved, icon paired | Quest complete, sanctuary attuned |

Rules:
- **Body text is parchment on navy, never gold on navy** for paragraphs
  (gold is for accents/headings). Contrast: **≥4.5:1** normal text,
  **≥3:1** large text and meaningful icons/borders (WCAG AA, S).
  Measure the actual token pairs with a contrast tool and record the
  ratios in the design-system doc — do not eyeball.
- Gold ornament density is a budget: filigree on panel corners and
  name plates; plain edges where thumbs and text live. Ornament that
  competes with telegraphs or HP is cut.
- Meaning never by colour alone: rarity, element, danger, and
  locked/available all pair colour with icon, shape, pattern, or label
  (S). Colourblind check (deuteranopia/protanopia/tritanopia) on HP,
  enemy markers, and form icons.
- Panels semi-opaque or solid enough that text passes contrast over
  the brightest and darkest world areas — test over snow-bright and
  cave-dark captures, not over a neutral backdrop. Body text always
  gets a solid/adjustable plate behind it (S).
- Same component, same look everywhere: one button family, one slot
  family, one tab family. Every banner/flag/icon looking different
  was already called out as a studio mistake not to repeat (L, art
  consistency rule applies to UI equally).

### 6.4 HUD layout (landscape, starting pattern S/T)
```
┌──────────────────────────────────────────────────────┐
│ [HP + form portrait]        [Boss bar, if any]  [⚙ ⏸]│
│ [Objective tracker]                       [Minimap?] │
│                                                      │
│                    WORLD (clear)                     │
│        [Interact prompt, contextual, near Elyra]     │
│ [Joystick zone]              [Skills arc] [Attack]   │
│                              [Dash]   [Ultimate]     │
└──────────────────────────────────────────────────────┘
```
- Top corners: orientation/status. Bottom corners: thumbs. Centre:
  world. Boss HP top-centre, only during boss encounters (S).
- HP bottom-left or top-left — pick one, never move it between
  sessions (muscle memory, S). Colour shift + pulse + icon below 30%
  (T), not colour alone.
- Skill cluster bottom-right arc: 3 skills + form-switch + dash +
  ultimate, sized by frequency/consequence: attack largest, ultimate
  distinct shape/ring and separated so a panic tap can't fire it —
  ultimate **self-damage** (L) makes accidental activation a design
  fault, and its button must show the self-cost affordance
  (e.g. HP-cost pip) before activation, per Combat's final rule.
- Cooldowns: radial sweep + numeric seconds under ~3 s (T) + dimmed
  icon + "ready" flash/sound. A grey icon alone reads as "broken".
- Toasts/banners: one queue, max ~3 visible, duplicates merged,
  never over Elyra or the boss bar (S). Quest-complete, level-up,
  and sanctuary cards are banners; loot spam is not.
- Damage numbers: policy decision with Combat (on/off, player vs
  enemy, crit treatment), tabular figures, capped count, toggle in
  settings. Numbers must never hide telegraph fills.
- Minimap vs compass vs none: open decision (T) — open-world (L)
  argues for a map screen + optional objective marker (L toggle);
  a permanent minimap costs centre-screen clarity and performance.
  Decide by playtest, record the decision, don't ship both half-done.

### 6.5 Dialogue UI (text-only, L)
- Bottom-anchored narrow panel, navy plate, gold name plate,
  portrait frame left (consistent crop across aspect ratios),
  continue indicator that pulses only when the line is complete.
- Typewriter reveal ~30–60 chars/s (S), punctuation pauses, driven by
  elapsed time not per-frame; **first tap completes the line, second
  tap advances** — one press must never do both (input-buffer the
  transition). Instant-text option + speed slider + reduced-motion
  respect (S).
- Nothing auto-advances on a timer by default; optional auto mode is
  a setting, off by default (S).
- Choices: large touch targets, generous vertical spacing, scrollable
  bounded list if long, focused option kept visible; unavailable
  choices hidden vs shown-disabled-with-reason is a Writers+UI joint
  policy, applied consistently (S).
- Conversation log/history always available; skip (hold-to-skip with
  progress ring) for repeat scenes, never a single accidental tap.
- Line budget handed to Writers: ~2–3 short lines per box, one idea
  per box; walls of text train skipping (S). UI enforces by spec,
  Writers enforce by craft.
- Dialogue pauses or safely suspends combat input; skill buttons
  hidden/disabled during dialogue so taps advance text, not attacks.

### 6.6 Menus, journal, map, progression
- One primary action per screen, obvious in 3 seconds; home/title
  makes "continue / new journey" unmissable.
- Quest journal: active/finished tabs, objective checklist with
  progress, track-on-HUD toggle, rewards shown, marker-toggle
  respected (L). Objective text template: verb + target + place.
- Map: regions, sanctuary icons (attuned vs discovered vs unknown —
  shape+label, not colour alone), fast-travel only sanctuary→
  sanctuary (L), confirm before travel, player position + facing.
- Progression: level + crystal progression (L) presented as
  form/skill unlocks and crystal nodes — **not** a gear paper-doll.
  Locked nodes show requirement; respec/reset policy stated on screen
  if it exists.
- Inventory: consumables + key items + materials (T taxonomy with
  Game Design); stack counts, sort/filter, tap-for-detail bottom
  sheet (hover tooltips don't exist on touch, S), compare view only
  if a real comparison exists.
- Settings: audio sliders (Master/Music/SFX/UI — contract with
  Audio), text size, dialogue speed, control size/opacity/mirror,
  damage numbers, marker toggle, reduced motion/flash, quality/FPS
  options with Performance. Settings apply live where safe; Cancel
  discards where not — and the screen says which.
- Save/load: slots with chapter/place/time/level, overwrite confirm,
  corrupted/empty slot states designed, autosave indicator that
  never blocks input.

### 6.7 Motion & feedback
- UI motion is information: panel slide = hierarchy, banner = event,
  button scale = press registered. Decorative motion that delays
  input is cut. Reduced-motion setting disables slides/pulses/bobbing.
- Nothing flashes >3 times/second (S, photosensitivity floor).
- Loading screens: progress that reflects real work or an honest
  indeterminate state + a lore tip; never a fake percentage that
  stalls at 90%.

---

## 7. Checklist (per screen / per milestone)

**Design**
- [ ] Player-task statement written; one primary action identified
- [ ] Information tiered (critical/important/optional); HUD additions justified
- [ ] Wireframe tested greyscale; hierarchy works without colour
- [ ] All states designed: empty, full, locked, disabled+reason, error, loading
- [ ] Benchmarks (≥3) noted; what was borrowed/refused recorded

**Touch & layout**
- [ ] Targets ≥48 dp (primary 56–64), gaps ≥8 dp, opposite actions separated
- [ ] Thumb zones respected; centre clear; left-hand mirror works
- [ ] Safe areas padded; notch/gesture-bar/rounded corners checked
- [ ] Aspect ratios checked: 19.5:9, 16:9, 4:3; anchors/containers only

**Text & accessibility**
- [ ] Contrast measured and recorded (≥4.5:1 body, ≥3:1 large/icons)
- [ ] Body text parchment-on-navy (or measured equivalent), not gold paragraphs
- [ ] Large-text (200%) pass: no clipping, no overlap, targets still ≥48 dp
- [ ] Longest strings +30% expansion pass; tabular numerals; no layout jitter
- [ ] Meaning never colour/sound/haptic alone; colourblind simulation checked
- [ ] Reduced motion/flash respected; touch focus visible

**Implementation**
- [ ] Built from project Theme/components; no one-off colours/fonts
- [ ] Nine-patch margins documented; nearest/integer scaling for pixel UI (if 2D pixel reading)
- [ ] Event-driven updates; no per-frame panel rebuilds; UI atlas/draw budget noted
- [ ] Screen-stack behaviour: Back/Escape/pop correct; pause state correct
- [ ] String keys for all labels; no baked text in art

**Proof**
- [ ] Real-renderer captures of all states attached (internal)
- [ ] Glance test + task test run cold by non-maker; mis-taps logged
- [ ] Device check done or honestly marked NOT RUN with device named
- [ ] Sound/haptic trigger list handed to Audio; settings contract honoured
- [ ] Open (T) assumptions + questions listed in handoff

---

## 8. Handoffs

| Direction | Partner | What crosses the boundary | Form |
|---|---|---|---|
| In | Game Design / Combat | Feature spec, data fields + ranges, cooldown/ultimate rules, telegraph language | Ticket + data contract; UI returns feasibility + screen cost |
| In | Writers | Dialogue nodes (speaker, line, choices, conditions), journal/objective text, tutorial copy | Structured data with stable IDs + localisation keys, never raw strings pasted into scenes (S) |
| In | Art | Icons, portraits, panel ornaments, motif (Icon B) | Transparent PNG + slice margins + style-family reference; UI returns grid/size/state requirements *before* production |
| In | Level/World | Region names, sanctuary list, marker taxonomy, map art | Marker spec table; UI returns map-screen requirements |
| In | Engineering | Save/settings schema, input actions, performance budget | Schema doc; UI returns event list UI needs to observe |
| Out | Audio | UI sound/haptic trigger list with priority (confirm/cancel/error/open/close/quest/level/sanctuary…) | Event-name table; Audio returns implementation + mix levels (see 10-audio.md) |
| Out | Engineering | Implemented scenes + Theme + string keys + state spec | In-repo; engineering wires data binding where UI can't |
| Out | QA / independent QC | Captures, checklist, device matrix, known (T) items | Review packet; QC verdict PASS/FAIL/NOT RUN |
| Out | Coordinator | Status in studio digest format: Done / Proof / Visual / Review / Blocked / Next | One digest, no per-screen spam (L) |
| Gate | Neonyne | Identity/look verdicts (navy/gold direction, title screen, Elyra presentation), publish/spend gates | Only via coordinator; screenshots only on ask (L) |

**Handoff quality bar:** the receiver can start without asking a
question the packet should have answered. If they must ask, the
packet — not the receiver — gets fixed, and the checklist grows.

---

## 9. QC gates

Makers never self-QC proof claims (L). Gates are sequential; a later
gate cannot waive an earlier failure, it can only re-run it.

| Gate | Question | Evidence required | Who signs |
|---|---|---|---|
| **G0 Concept** | Is this screen needed, and is the task statement right? | Task statement, tiering, benchmark notes | Coordinator / Game Design |
| **G1 Wireframe** | Does hierarchy + thumb geometry work in greyscale? | Wireframes at 2+ aspect ratios, thumb/safe-area overlays | Independent reviewer |
| **G2 In-engine** | Does the real build match spec in all states? | Real-renderer captures (all states), Theme/component audit, string-key audit | Independent QC |
| **G3 Accessibility** | Contrast, targets, large text, colour-independence, reduced motion | Measured contrast table, target-size audit, 200% text captures, colourblind sim | Independent QC |
| **G4 Device** | Does it survive a real phone (notch, sunlight, thumbs, interruptions)? | Named device (POCO X6 Pro 5G is current test target, L), mis-tap notes, FPS note with Performance | QA / device holder; NOT RUN if not run — never implied |
| **G5 Playtest** | Can a cold player complete the task unaided? | Task-test notes, time/errors, verbatim confusion points | Playtest lead (not the maker) |
| **Identity** | Does it look like Eclipsia (navy/gold, Elyra, title)? | Capture set | Neonyne verdict wins (L); art-QC exemption does not remove identity gate |
| **Release** | Strings frozen, settings persist, save slots safe, no placeholder UI left | Checklist §7 complete, placeholder sweep | Coordinator; publish needs explicit Neonyne go (L) |

Fail handling: FAIL returns to the owning step with the evidence
attached; NOT RUN is reported as NOT RUN in the digest — internal
checks are never presented as Chapter readiness (L).

---

## 10. Anti-patterns (refuse these)

1. **Desktop RPG UI shrunk to phone** — tiny hotbar, hover tooltips,
   right-click menus, 12 px text. Touch has no hover (S).
2. **HUD as inventory of systems** — every feature demands permanent
   screen space; centre fills up; telegraphs hide under banners.
3. **Gold body text on navy** (or any unmeasured "looks fine" pair) —
   identity colour ≠ reading colour.
4. **Colour-alone meaning** — red/green rarity, coloured dots for
   quest types, HP that only changes hue.
5. **Moving targets** — HUD elements that relocate between screens/
   sessions; muscle memory destroyed (S).
6. **Ultimate next to dash/attack at minimum spacing** — with
   self-damage (L), a mis-tap is a punishment the UI caused.
7. **Dialogue walls** — full-width box, all text at once, no portrait/
   name, timer auto-advance; trains story-skipping (S).
8. **One press, two actions** — typewriter-complete and advance on
   the same tap; confirm that also closes the panel beneath.
9. **Disabled without reason** — grey button, no explanation, no path
   to enable.
10. **Baked text in art** — unlocalisable, unscalable, blurry at
    large-text settings.
11. **Per-screen one-off styling** — five button families, three golds;
    the "every banner looks different" mistake in UI form (L).
12. **Fake systems to fill space** — invented currencies, energy,
    gear slots, auto-battle trays, red-dot notification spam.
    Eclipsia has no conventional gear (L); do not design its screen.
13. **Modal interruptions during combat** — popups that pause or cover
    a fight for loot/tutorial trivia; queue toasts, defer panels.
14. **Settings that don't persist / apply inconsistently** — slider
    moves, nothing changes, or change is lost on restart.
15. **Screenshot-only design** — mock looks great, never run in
    engine, never on device; proof is real-renderer capture (L).
16. **Accessibility as final polish** — contrast/targets/text-scale
    retrofitted after layout freeze; costs 10× and usually gets cut.
17. **Ornament over information** — filigree across text areas,
    animated panels delaying input, glow behind body text (S).

---

## 11. Eclipsia specifics

### 11.1 Engine/renderer note (flagged discrepancy)
This role brief says "mobile 3D iso action RPG". The canonical master
directive on disk (adopted 2026-12-27) says Blazium 0.9.149/GDScript,
**2D** isometric pixel art, Android mobile-only (no desktop). UI/UX work above is
identical under either; the deltas if/when 3D iso is confirmed:
- Pixel-UI rules (nearest filter, integer scaling, nine-patch pixel
  panels) relax to vector/high-res panels with the same tokens.
- In-world/spatial UI (nameplates, interact prompts projected from 3D)
  needs depth/occlusion rules; in 2D iso the equivalent is Y-sort/
  layer rules. Either way: prompts never cover telegraph fills.
- Coordinator to confirm which reading governs before asset
  production; do not produce both sets. (Flagged for parent digest.)

### 11.2 Combat-facing UI (canon L)
- Three forms — Dual Blades / Sword / Scythe — each 3 skills +
  ultimate; form-switch affordance must read as *shards re-assembling*,
  not weapon-swap of solid weapons (canon §32 shard law): form icons
  show shard configurations, and the switch animation/UI flash echoes
  assembly. Freeze-frame countable-shards test applies to world art;
  UI icons should still suggest discrete shards, not a solid sword glyph.
- Ultimate enhances form + damages Elyra, never below 1 HP (L): UI
  shows cost/risk before activation and the 1-HP floor state after;
  exact presentation follows Combat's final numbers.
- Unlock beats Dawnbrand (Ch1) / Cinder Halo (Ch2) / Umbral Lance
  (Ch4) / Eclipse Requiem (Ch8) (L) each get a presentation card —
  same template, escalating ornament, skippable after first view.
- ≤6 enemies / ≤3 telegraphs / 0.45 s telegraph floor (L) bounds HUD
  load: boss bar + objective + HP is the worst case; design for that,
  not for empty-field screenshots.
- Input buffer 200 ms (L): button press feedback must be instant even
  when the action queues — perceived responsiveness is UI's half of
  game feel.

### 11.3 World/story-facing UI (canon L)
- Open world, ordered main-quest chain, diegetic/soft gating,
  sanctuary-to-sanctuary fast travel, optional quest-marker toggle:
  journal + map + tracker must all honour the toggle; with markers
  off, objective text must still be sufficient to navigate
  (place names, region, direction hints from Writers/Level).
- Death → last sanctuary (gameplay only): death screen is brief,
  non-punishing in tone, one clear "return" action, deliberate tap
  after short delay so combat mashing doesn't skip it (S).
- Chapter structure: chapter title cards, chapter-complete summary
  (time, quests, unlocks) — template reused Ch1→Ch12 outline (L).
- Five regions with distinct cultures (L): map/journal region
  accents may tint per region, but navy/gold system and component
  shapes stay constant — culture shows in map art/ornament motif,
  not in five different button families.
- Elyra presentation: portrait/name plate consistent with approved
  C hood-off identity (short white bob, red eyes/gems, gold halo/ear
  units, black cloak, purple scarf/lining only, no blue outfit, L).
  Purple is Elyra's accent; UI purple is reserved for her-related
  elements so it keeps meaning.

### 11.4 Systems that must NOT appear (canon L)
- No conventional gear/equipment paper-doll, no gear rarity ladder.
- No voice-acting UI (subtitle track for VO); text dialogue only —
  but audio-cue captions still apply (§6, with Audio).
- No invented monetisation/energy/gacha UI. If a future decision
  adds any, it arrives via canon/coordinator, not via UI mock.

### 11.5 Chapter 1 priority order (T, within L priorities)
Foundation > Core gameplay > World > Chapter 1 > Polish (L). UI order:
1. Theme/tokens/components + screen stack + settings persistence.
2. HUD (HP/form/skills/dash/ultimate/objective) + touch cluster.
3. Dialogue box + choices + log.
4. Pause/title/save slots/death-to-sanctuary.
5. Journal + map/sanctuary travel.
6. Progression (crystal) + inventory (consumables/key items).
7. Codex, chapter cards, polish motion.
Gate 1A / Chapter 1 readiness claims follow master directive —
UI internal pass ≠ chapter ready (L).

### 11.6 Tools (NOT INSTALLED locally except Blazium/Blender/Git LFS, L)
Blazium editor (headless CLI + Autowork is the proven route; MCP/
network editor services off without security review + explicit go),
Inkscape/LibreSprite/Pixelorama/Krita/PIL are NOT INSTALLED locally — candidate tools only, install via 22 policy. Free tools/assets only
unless Neonyne approves an exception (L). No signup/spend for this
role's research or production without explicit go.

---

## 12. Sources

Web research for this file (accessed 2026-12-27; no signup/spend).
Numbers cited as (S) trace to these; verify volatile guidance before
locking.

- Mobile ARPG HUD tiers, thumb zones, 44 pt targets, feedback hierarchy:
  https://t1k.the1studio.org/skills/t1k-designer-ux-core/
- Mobile touch ergonomics, minimal HUD, target sizes/spacing:
  https://github.com/biplabnep/striker-game/blob/HEAD/.lingma/skills/mobile-simulator-ui-guidelines/SKILL.md
- Portrait/small-screen audit, toast queue, panel stack, tap-not-hover:
  https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
- Game UI fundamentals, genre HUD conventions, diegetic/non-diegetic:
  https://sungjin9288.github.io/design-ai/knowledge/game-ui/game-ui-fundamentals/
- Small-screen game UI: thumb zones, calm HUD, safe areas:
  https://www.lacnova.com/articles/game-ui-design-for-small-screens
- Accessibility basics for small mobile games (44/48 targets, 4.5:1,
  colour-alone, Game Accessibility Guidelines / WCAG 2.2):
  https://satyajiit.dev/writing/accessible-mobile-games/
- Text scaling to 200%, contrast, glance budget (Xbox guidelines summary):
  https://teemo.dev/game-design/coop-idle/systems/ux-ui-and-accessibility-designing/
- Mobile accessibility checklist (contrast, scaling, targets):
  https://migulko.eu/blog/mobile-app-accessibility-checklist/
- RPG screen inventory reference (inventory/journal/dialogue/map/settings set):
  https://assetstore.unity.com/packages/package/401424
  and https://drrstudios.itch.io/ironbound-rpg-ui-flow
  (pattern reference only — do not copy assets/trade dress; paid, not purchased)
- Nine-patch / StyleBoxTexture UI panels in Godot 4:
  https://dev.to/hoanganhlam/pixel-art-9-slice-ui-panels-in-godot-4-without-blurry-or-fat-borders-ma
- Godot Theme, responsive scaling, safe area, UI-scale slider:
  https://tutorialscenter.com/godot/themes-and-responsive-ui
- Blazium Control node reference:
  https://docs.blazium.app/classes/class_control.html
- Dialogue system design: data/runner/view split, typewriter, choices,
  localisation keys, expansion room:
  https://gameportalscript.com/blog/html5-2d-dialogue-system
  and https://devforgeunity.com/unity-dialogue-system-tutorial/
- Dialogue box readability: narrow box, short lines, 30–60 cps,
  first-press-completes rule:
  https://aigamedev.ai/tutorials/game-dialogue-box-design/

Project-internal sources: master directive + reconciliation rulings
(`../../studio/OPERATING-CONTRACT.md`),
`gdd-canon.md` via AGENTS.md/MEMORY.md summaries (canon facts marked L).
