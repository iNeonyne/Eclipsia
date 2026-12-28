# 16 — UI/UX Workflow: HUD, Touch, Dialogue, Journal & Menus

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Update 2026-12-27: mobile-only, no desktop (Neonyne). See `29-mobile-only-android.md`, which supersedes desktop scope in this file.**

> **Project:** Eclipsia — dark-fantasy action RPG, isometric presentation,
> Godot/Blazium, Android touch only (mobile-only; §5.4 desktop parity below is historical/superseded).
> **Identity:** deep navy surfaces, restrained gold trim, pale parchment-white
> text, crystal-white accents for Elyra's shards. Text dialogue only.
> **Status of numbers:** **(L)** locked Eclipsia rule from canon/brief,
> **(S)** sourced starting point from a cited guide, **(T)** to-tune
> placeholder to replace with device/playtest data. Never present (S)/(T)
> as locked canon.
> **Process:** Inspect → Research → Design → Prototype → Implement → Test →
> Capture → Review → Improve. Makers do not self-QC proof claims; visual
> proof is a real engine-renderer capture, internally inspected, sent to
> Neonyne only on ask (master directive).
> **Companion:** `roles/09-ui-ux.md` owns role boundaries; this file owns
> the repeatable build workflow and the numbers to build against.

## 1. Purpose and one-sentence charter

UI in a fast isometric action RPG is not decoration around the game; it is
the part of the game the player operates under time pressure, with thumbs,
in sunlight, on a notched phone, while telegraphs are live. A button 8 px
too small, a gold label that vanishes over bright stone, or a dialogue box
that trains mashing are gameplay defects, not polish defects.

> **Charter: every decision the player must make is readable in one glance,
> reachable by the correct thumb (or key), and confirmable or reversible —
> without covering Elyra, the fight, or the next threat.**

Success, stated as testable outcomes:

1. A new player clears the Chapter 1 opening without asking what to tap;
   teaching is contextual and one verb at a time.
2. Mid-fight, after a glance under one second, the player can report HP
   band, current shard form, which skills are ready, and the objective.
3. Dialogue is read, not mashed: speaker is unmistakable, choices look
   different from narration, missed lines are recoverable in a log.
4. The same scenes hold on a small notched Android phone in landscape,
   a tall 20:9 phone and a tablet (mobile-only; no desktop window),
   with large-text and reduced-motion options on.
5. Cropped of the world, a screenshot is still recognisably Eclipsia
   (navy/gold, shard geometry) and still passes contrast floors (§10).

Non-goals: store/marketing art, world art, writing dialogue copy (writers
own words, UI owns presentation), combat numbers (combat owns values, UI
owns how values are shown).

## 2. Decision contract

No UI screen is built from a vague brief. Every ticket — HUD element,
panel, dialogue feature, icon set — opens with this contract filled in.
An empty field is a blocker, not a detail to improvise mid-build.

| Field | Must answer |
|---|---|
| Player decision | What does the player decide/do here, in one verb? ("switch form", "confirm fast travel") |
| Glance tier | Tier 0/1/2/3 per §4. If it cannot be tiered, it does not ship. |
| Inputs | Touch path complete; Android Back semantics. (Editor mouse/keyboard = debug only.) |
| Pause rule | Does time pause, slow, or run? What happens if combat starts while open? |
| Entry / exit | How opened, how closed, where focus lands on open and returns on close. |
| Empty / error / locked | What shows with no items, no quest, offline save, locked form, insufficient resource? |
| Strings | String keys listed; longest plausible string; no text baked into images. |
| Accessibility | Contrast pair, target size, colour-independent cue, text-scale behaviour, motion behaviour. |
| Budgets | Draw calls, textures, per-frame allocations (§13 proposals). |
| Proof | Resolutions + devices + captures + task test that will prove it (§12). |
| Owner / reviewer | Maker and independent reviewer are different agents/people. |

Decision rules that sit above individual tickets:

- **Latest Neonyne direction wins** over this file; record the change here
  and in the roadmap/docs in the same cycle.
- **Identity gates** (Elyra look, icon set direction, navy/gold balance if
  it changes identity) need Neonyne's verdict; **final/usable status** of
  routine UI assets follows the master directive, not enthusiasm.
- **No placeholder UI ships in a playable build** presented as progress.
  Greybox layout studies are allowed as internal prototypes, labelled as
  such, and deleted or replaced before the build is called playable.
- **One screen, one primary action.** If two buttons compete to be primary,
  the information architecture is wrong; fix the hierarchy, not the colours.
- **Consistency is a feature.** Same verb, same place, same icon, same
  sound, every session. Moving a HUD element between chapters re-teaches
  the player for no gain.

## 3. Design system: navy/gold tokens

Tokens first, screens second. Every colour, spacing step, radius and
duration used by more than one screen is a named token in the project
Theme (§11); hard-coded hex values in scenes are review failures.

### 3.1 Colour roles (starting palette, T — verify contrast per §10)

| Token | Role | Starting value (T) | Notes |
|---|---|---|---|
| `surface/navy-900` | Panel base, dialogue box | `#0B1226` | Near-black blue; carries pale text |
| `surface/navy-800` | Raised panel, button normal | `#131E3A` | One step up from base |
| `surface/navy-700` | Hover/pressed lift, selected row | `#1D2C52` | Never the only selected cue |
| `trim/gold-500` | Borders, dividers, focus ring | `#C9A227` | Trim only; not body text on navy at small sizes without a contrast check |
| `trim/gold-300` | Icons, headings, ready-state glint | `#E8C766` | Brighter gold for small marks |
| `text/parchment` | Primary text on navy | `#F2EAD8` | Warm white; main reading colour |
| `text/muted` | Secondary text, captions | `#B9C0D4` | Must still meet 4.5:1 on its surface (S) |
| `crystal/white` | Elyra/shard accents, ultimate ready | `#FFFFFF` + pale cyan edge | Reserved; do not spend on generic highlights |
| `danger` | Incoming damage, destructive confirm | reserved red family | Used for nothing else; see combat telegraph language |
| `success/heal` | Healing, quest complete | reserved green-teal family | Paired with icon/shape, never colour alone |
| `disabled` | Unavailable control | desaturated navy + muted text | Plus lock/ slash icon where meaning matters |

Rules: gold is a **trim and signal** colour, not a fill for large areas
(large gold fills glare and cheapen the identity); navy panels over the
world are 88–96% opaque (T) so text contrast is controlled by the panel,
not by whatever bright terrain is behind it; translucent HUD chips
(60–80% opacity, S) are allowed only where no small text sits on them.
Every foreground/background pair actually used gets a measured contrast
ratio recorded in the token file — assumed contrast is not contrast.

### 3.2 Spacing, shape, elevation

- 8-unit spacing grid at design resolution (S, Material-style): margins
  and gaps are 8/16/24/32; 4 only for tight icon-to-label pairs.
- Corner radius: panels 10–14, buttons 8, chips fully rounded (T).
  One radius family everywhere; mixing sharp and pill shapes reads as
  two different games.
- Elevation is shown by surface step + gold hairline + soft shadow,
  in that order. Shadows alone disappear over dark scenes.
- Shard motif: clipped corner or small diamond notch on primary panels
  and form icons, used sparingly so it stays a signature, not noise.

### 3.3 Motion tokens

| Token | Duration (T) | Use |
|---|---|---|
| `motion/tap` | 70–100 ms | Press squash / highlight |
| `motion/panel` | 160–220 ms | Panel open/close, tab change |
| `motion/toast` | 250 ms in, hold, 200 ms out | Pickups, quest updates |
| `motion/banner` | 400–600 ms | Area name, boss intro, chapter title |

Animate **changes**, not idle states (S): a bar that pulses constantly
teaches players to ignore pulsing; a bar that flashes on loss and settles
teaches them to look. All motion honours reduced-motion (§10): replace
slides/scales with short fades or instant state changes.


## 4. HUD glance tiers

The HUD is read while doing something else; it gets a glance between
dodges (S). Design by tier, and let the tier decide size, place and
whether the element exists at all.

| Tier | Meaning | Examples | Behaviour |
|---|---|---|---|
| **0 — survival** | Act in the next second or take damage / miss the window | HP band, dash readiness, ultimate ready, boss HP + phase, active telegraph-adjacent prompts, interact prompt in range | Always visible in combat; largest, highest contrast; fixed homes; redundant cues (shape + position + colour) |
| **1 — decision** | Needed to choose the next action | Current form, 3 skill cooldowns, resource for skills, status effects on Elyra, enemy HP of current target | Visible in combat, may dim/fade out of combat (T); cooldown shown as sweep + seconds under 3 s |
| **2 — orientation** | Checked occasionally | Objective tracker (one line), minimap/compass if adopted, currency on change, area name on entry | Small, top edge; appears on change, then settles or hides; tap/click expands |
| **3 — menu-only** | Never needed mid-fight | Full stats, journal text, codex, settings, inventory detail, map | Behind pause/menu; HUD must not duplicate it "just in case" |

Cutting rule (S): list everything the player might want, then halve it.
For each survivor ask "does the player act on this in the next few
seconds?" If not, demote a tier. What is cut is not deleted — it moves
to a menu, appears on change (pickup toast), or appears in context
(stamina only while sprinting/dashing).

### 4.1 Fixed homes (landscape, T — lock after first device test)

```text
┌──────────────────────────────────────────────────────────────┐
│ [objective, 1 line]        [boss bar, if any]   [map/pause]  │  top: orientation
│                                                              │
│                     centre kept clear                        │
│              (Elyra, telegraphs, interact prompt)            │
│                                                              │
│ [HP + resource]                              [form + skills] │
│ [status icons]        [toasts, low centre]      [dash] [ult] │
└──────────────────────────────────────────────────────────────┘
   left thumb: movement              right thumb: actions
```

- **HP bottom-left above the joystick arc**, not under the thumb: a bar
  the thumb covers is a bar that does not exist. Ghost/drain segment
  shows recent loss for ~0.6 s (T); low HP (<30%, T) adds pulsing
  outline + "LOW" tag + heartbeat audio option — never colour shift alone.
- **Skills bottom-right as an arc/cluster** around the primary attack
  button: biggest button = most frequent verb; ultimate is separated
  enough that a dash mis-tap cannot fire it, and asks nothing — firing
  ultimate is one deliberate tap, with self-damage cost shown on the
  button tooltip/icon ring (canon: ultimate damages Elyra, never below
  1 HP — the HUD must make that cost legible before first use).
- **Form indicator** sits with the skill cluster (form determines what
  the skills are): three form glyphs, current one filled gold, others
  muted; switching animates shard geometry, not a generic flash.
- **Boss bar top-centre**, only during boss encounters: name, segmented
  HP with phase ticks at 66%/33% (L, combat), break/phase callout.
  It must not collide with the objective tracker; objective hides during
  boss fights (T).
- **Damage numbers**: policy owned with Combat. Default proposal (T):
  player-dealt numbers small and aggregated per hit-window, crits larger
  with distinct shape, damage taken shown on Elyra (vignette + number),
  option to reduce/off. Numbers never use the danger colour for
  player-dealt damage.
- **Toasts** queue low-centre, max 2 visible (T), never over the skill
  cluster; quest-complete gets banner treatment, pickups get toast
  treatment. A toast that requires reading during combat is a design bug.
- HUD coverage budget: **<15% of screen area** in combat, centre 40%
  kept clear (S starting point). Measure it on a capture, do not eyeball.

### 4.2 HUD states

Exploration (calm: Tier 2 visible, Tier 1 dimmed), combat (full),
dialogue (HUD hidden except objective if relevant), cutscene/photo
(all hidden), death (fade to sanctuary respawn screen). Transitions
between HUD states are fades under `motion/panel`; elements never jump
to new positions between states — they appear/disappear in place.

## 5. Touch controls (Android only — mobile-only)

Landscape two-thumb is the primary grip for an action RPG (S): left
thumb moves, right thumb acts, thumbs never cross. Portrait is not a
supported gameplay orientation unless Neonyne decides otherwise; menus
must still not break if the OS rotates them.

### 5.1 Targets and spacing (S floors, T above the floor)

- Minimum touch target **48×48 dp** on Android (S, Material/Google
  guidance), 44×44 pt Apple equivalent; spacing **≥8 dp** between
  targets (S). These are floors, not targets: primary combat buttons
  start at **64–80 dp** visual with hit area ≥ visual (T), dash and
  ultimate ≥56 dp (T), menu rows ≥48 dp tall (S/T).
- Hit area may exceed the drawn icon; the reverse is forbidden. Icon
  24 dp inside a 48 dp target is normal (S); icon 48 dp inside a 40 dp
  target is a mis-tap generator.
- Destructive/rare actions (quit, delete save, spend premium resource)
  sit in hard-to-reach zones and confirm once (S). Frequent actions sit
  in easy thumb arcs; top corners are for infrequent menu/pause only.
- Centre strip is a dead zone for controls: no buttons where neither
  thumb rests and where the action is.

### 5.2 Virtual joystick

- Floating-origin within a left-side activation zone (thumb lands, stick
  centres there) with a visible resting base so new players find it;
  fixed-base as a settings alternative (T). Dead zone ~12–18% of radius,
  full speed at ~85% deflection (T), both exposed in settings later.
- The stick reports a normalised vector to gameplay; UI never applies
  its own smoothing that gameplay does not know about. Input buffer
  200 ms (L) applies to action buttons; movement responds immediately.
- Joystick visuals: navy disc, gold rim, crystal nub; opacity 50–70%
  idle, 85–100% while touched (S/T). It must remain visible over snow,
  sand and bright stone — test over brightest scene, not average scene.

### 5.3 Action cluster and gestures

- Buttons: attack (largest), skill 1–3, dash, ultimate, interact
  (contextual, appears in range, same home every time), form switch.
  That is already a lot: anything else (potion, map, journal) goes to
  top-edge icons or pause, not the cluster.
- Every button shows state on the button itself: cooldown sweep +
  radial dim, disabled reason (grey + lock / resource tint + shake on
  tap, §9), ready glint once when cooldown completes.
- Gestures are shortcuts, never the only path: swipe-to-dash or
  tap-to-move, if adopted, always has a button equivalent (accessibility,
  S: drag/gesture alternatives). Gesture zones must not overlap scroll
  areas or the joystick zone.
- Multi-touch is assumed: move + dash + skill simultaneously must work;
  test with real thumbs, not mouse emulation. Buttons use press events
  that survive a second finger landing elsewhere.
- Settings (T, ship at least the first three): control size slider,
  opacity slider, left-handed mirror, joystick fixed/floating,
  button reposition mode with reset. Repositioning is stored per device,
  clamped inside safe area, and resettable in one tap.

### 5.4 Desktop parity — HISTORICAL, superseded 2026-12-27 (mobile-only, no desktop; do not build this)

~~Keyboard/mouse and gamepad are first-class, not ports of touch:~~
full focus navigation (§11), visible focus ring (gold, 2–3 px, offset),
hover states distinct from focus states, keybind labels on skill icons
that swap to gamepad glyphs when a pad was last used, remappable keys,
mouse click targets may be smaller than touch targets but never below
32 px at design resolution (T). The last-used-input device decides which
prompts show; mixed prompts ("Tap E") are a bug.

## 6. Dialogue presentation

Text dialogue carries the story; presentation decides whether it is read.

- **Box:** bottom-anchored navy panel, max ~28% of screen height (T),
  full safe-area width with margins; world visible above it. Speaker
  name plate in gold on navy-800, portrait frame left (portrait art
  optional per scene; layout must work with no portrait).
- **Line length:** 45–70 characters per line, max 3 lines per box (T/S
  readability range); writers get the character budget as a tool, not a
  surprise — a line that needs 5 lines is two boxes or a rewrite.
- **Typewriter:** reveal by character count (`visible_characters` on
  RichTextLabel, §11), default speed ~45 chars/s (T), settings: instant /
  slow / normal / fast. Tap/click/key once = complete line, again =
  advance. Never require waiting for the typewriter to finish.
- **Choices:** visually distinct from narration — indented rows with
  gold diamond markers, ≥48 dp rows, touch-selected state, no timer
  unless the story explicitly demands one (touch only, mobile-only)
  (and then the timer is shown and pausable in accessibility settings).
- **Log/history:** every line and choice is recorded; log opens from
  dialogue and from pause, scrollable, speaker-labelled. Missing a line
  must never mean missing the story.
- **Skip/auto:** skip is hold-to-skip (prevents accidental story loss),
  auto-advance is opt-in with adjustable delay, both labelled. First
  viewing of a main-story scene: skip available but not promoted.
- **Emphasis:** BBCode-style rich text for names, crystal terms, whispers
  (italic + muted), shouts (weight, not all-caps paragraphs). Colour
  emphasis always pairs with weight/style so it survives colour-blindness.
- **Audio cues** during dialogue (door, roar, chime) get a small
  bracketed caption option — the subtitle equivalent for a text-only game.

## 7. Journal, map, menus, progression

### 7.1 Information architecture

```text
Pause (world paused)
├── Resume
├── Journal      (quests: main / side / completed; one tracked objective)
├── Map          (region, sanctuaries, fast travel, markers)
├── Character    (level, crystal progression, forms + skills, status)
├── Inventory    (consumables + key items; no conventional gear, L)
├── Codex        (lore entries unlocked by play)
├── Settings     (audio / display / controls / accessibility / language)
└── Save / Load / Quit to title   (confirm destructive paths)
```

- Depth limit: any goal reachable in **≤3 taps** from pause (T); back
  always goes one level up, Android Back = on-screen back.
- Pause truly pauses combat timers, cooldowns and telegraphs; opening
  journal mid-boss is safe or explicitly blocked with a reason, never
  a death sentence.
- Tabs use icon + text label; icon-only tabs fail the unambiguous-meaning
  test for new players (S). Current tab is gold-filled + label bold,
  not colour alone.

### 7.2 Journal

Quest list left, detail right (landscape) / stacked (narrow): title,
giver/place, current objective in one sentence, steps with done/active
states (check / diamond, not colour alone), reward preview, "track"
button that sets the Tier-2 tracker. Completed quests stay readable —
the journal is the story recap for returning players. New/updated badges
clear on viewing, not on opening the journal.

### 7.3 Map and fast travel

Region map with sanctuary nodes (free sanctuary-to-sanctuary travel, L),
current position arrow, tracked objective marker, undiscovered areas
fogged but silhouetted. Fast travel = select sanctuary → confirm card
(name, region, danger note) → travel. Marker shapes differ by type
(sanctuary diamond, objective gold diamond outline, vendor dot, danger
triangle) so the map reads in greyscale. Pinch/scroll zoom on touch,
double-tap to centre on Elyra (touch only).

### 7.4 Character, forms, inventory

Character screen answers three questions: how strong am I, what can my
forms do, what do I unlock next. Form tabs (Dual Blades / Sword /
Scythe, L) show 3 skills + ultimate with icons, cooldown, cost,
self-damage note on ultimate, and a short looping preview or diagram
if budget allows. Locked content shows silhouette + unlock condition
("Chapter 2 — Cinder Halo"), never a bare "???". Inventory is a grid of
≥56 dp slots (T) with count badges, rarity shown by border pattern +
label, detail pane on select, use/confirm for consumables, no drag-only
actions (tap-to-select, tap-to-use; drag optional).

### 7.5 Settings

Grouped, searchable-by-eye, every setting applies immediately and shows
its effect (text size preview line, UI scale preview, control opacity
preview). Reset-to-defaults per group. Settings persist per device and
survive updates; a settings reset must never delete saves.

### 7.6 Title, save, death, chapter complete

Title: Continue (if save), New Game, Load, Settings, Credits — primary
action is Continue when a save exists. Save slots show chapter, place,
playtime, level, timestamp, thumbnail if budget allows; overwrite and
delete confirm with the slot named in the prompt. Death screen is quiet
and fast: cause if known, respawn at last sanctuary (L), one primary
button, no punishment theatre. Chapter-complete summarises quests,
unlocks and next chapter hook in one screen.


## 8. Iconography

- **One grid, one stroke language:** icons drawn on a 48-unit grid (T),
  consistent stroke weight and corner treatment, gold line + navy fill
  for system icons; skill icons may carry form colour accents but share
  silhouette rules. A set where every icon looks like a different game
  is rejected as a set, however good individuals are.
- **Silhouette test:** at 24 dp, in greyscale, each icon is identifiable
  and distinct from its neighbours. If two skills need colour to tell
  apart, redraw one.
- **Meaning test:** a new player guesses the verb correctly, or the icon
  ships with a text label until it is learned (tutorial, tooltip on
  long-press/hover). Abstract icons (settings gear, journal book) follow
  platform conventions; invented glyphs are reserved for shard forms,
  where the fiction teaches them.
- **States per icon:** normal, pressed, disabled, locked, ready-glint,
  cooldown (sweep is an overlay, not separate art). Rarity/quality by
  border pattern + label, never border colour alone.
- **Naming:** `icon_skill_dualblade_01`, `icon_form_scythe`,
  `icon_status_burn`, `icon_ui_journal` — verb/noun in the name, no
  `icon_final_v3`. Source files keep editable vector/layered form;
  exported PNGs are generated, not hand-edited.
- **Sizes exported:** 48 / 72 / 96 / 144 px variants or a single
  high-res source scaled by the engine with mipmaps (T, decide once);
  icons must stay crisp under UI scale 0.75–1.5 (§10) without shimmer.

## 9. Typography

- **Two families maximum:** a display serif with carved, slightly
  condensed letterforms for titles, area names and boss names; a clean
  humanist sans for HUD, dialogue and menus. Display face never sets
  body text; sans never sets the game title.
- **Licence first:** only fonts with a licence permitting commercial
  game embedding, recorded in the credits/licence file before use.
  Subset where legal, keep fallback fonts for missing glyphs (accents,
  punctuation, later localisation scripts).
- **Scale at 1920×1080 design resolution (T, verify on device):**

| Role | Size (px) | Weight | Notes |
|---|---|---|---|
| Game title / chapter title | 72–96 | display | Letter-spacing slightly open |
| Screen title | 40–48 | display or sans bold | One per screen |
| Section heading | 28–32 | sans bold | |
| Dialogue / journal body | 26–30 | sans regular | Line height 1.35–1.5 (S) |
| HUD labels, buttons | 22–26 | sans medium/bold | |
| Captions, tooltips | 20–22 | sans regular | Floor, not a suggestion |
| Damage numbers | 24–36 | sans bold, outlined | Crit larger + distinct shape |

  Absolute floor: smallest meaningful text ≥12 px at 1280×800 equivalent
  (S, Steam Deck guidance: 9 px minimum, 12 px safer) and ≥11 pt
  equivalent on phone (S, Apple floor). If a label needs to be smaller,
  the label is cut or the layout changes.
- **Numerals** are tabular (fixed width) wherever they count down or
  stack: cooldowns, HP, currency. Jittering numbers read as bugs.
- **Text settings:** size slider 85–130% (T) plus dialogue-specific size;
  layout must survive 130% without clipping (containers, §11) and
  200% zoom is the accessibility aspiration for menus (S, WCAG) even if
  HUD caps lower with a stated reason.
- All-caps only for short labels (≤3 words) with added letter-spacing;
  never for sentences. Sentence case is the default (S).

## 10. States, feedback, accessibility

### 10.1 Every interactive element has five states

Normal, pressed, disabled, selected — visually distinct (touch states)
without relying on colour alone (S: unique style per button state).
Focus and hover are editor/debug states only on mobile-only; touch states can
coexist. Disabled explains itself on tap: shake + reason toast
("Locked — Chapter 2", "Not enough crystal charge"), never silent refusal.

Feedback priority is **visual first, then audio, then haptic** (S):
every tap answers within one frame visually (highlight/squash), sound
confirms, haptics accent on Android where available — each channel
individually mutable, none carrying information alone. Error feedback
differs from success in shape/motion as well as colour/sound.

### 10.2 Accessibility floor (ship criteria, not stretch goals)

| Area | Floor |
|---|---|
| Contrast | ≥4.5:1 normal text, ≥3:1 large text and UI components/icons (S, WCAG AA) measured on the actual panel colour |
| Colour independence | No essential information by colour alone (S, WCAG 1.4.1 / Game Accessibility Guidelines): pair with shape, icon, position, pattern or label |
| Touch targets | ≥48×48 dp, ≥8 dp spacing (S); combat primaries larger (§5) |
| Text | Scalable (§9), readable default, no text baked into images, captions for audio cues |
| Motion/flash | Reduced-motion option; nothing flashes >3 times/second (S); screen shake and hit-flash adjustable/off |
| Input | Remappable keys/buttons, left-handed mirror, control size/opacity, gesture alternatives, hold-vs-toggle options where holds exist, adjustable hold duration |
| Cognitive | One objective tracked at a time, journal recap, dialogue log, pause anywhere safe, difficulty/assist options owned with Game Design but surfaced in Settings, not hidden |
| Hearing | Visual equivalents for audio cues (telegraphs, ready glints, captions); mono/ volume sliders per bus |

Colour-blind modes (deuteranopia/protanopia/tritanopia palettes for
danger/heal/rarity) are a planned enhancement (T); the floor above —
never colour alone — is what ships first and makes modes a refinement
rather than a rescue.

### 10.3 Onboarding as UX

Teach one verb, let the player use it, then teach the next: move →
interact → attack → dash → form/skill → ultimate, each prompted in
context at the moment of first need, dismissible by doing the action.
Prompts show the current input device's glyph. A controls screen exists
for reference but is never the tutorial. First-session test: a fresh
player reaches the first sanctuary without external help (§12).

## 11. Scaling, resolutions, implementation (Godot/Blazium)

### 11.1 Project settings (starting point, S/T — verify in Blazium 0.9.149)

- Design resolution **1920×1080**, stretch mode **`canvas_items`**,
  aspect **`expand`** (S: the usual recommendation for UI-heavy and
  action games; text/icons render at real resolution and stay crisp,
  extra space on wider/taller screens goes to the viewport instead of
  black bars). `viewport` + integer scaling is for pixel-perfect retro
  rendering and is not the UI choice here; if world rendering needs a
  different treatment, UI still scales as canvas items.
- UI scale setting maps to `get_window().content_scale_factor`,
  clamped 0.75–1.5 (S/T), applied live from Settings.
- Landscape locked for gameplay on Android (mobile-only; no desktop window options).

### 11.2 Resolution matrix (all must pass §12)

| Case | Example | What breaks first |
|---|---|---|
| 16:9 phone landscape | 2400×1080 class | Baseline |
| Tall phones 19.5:9–21:9 | 2400×1080 class | HUD drift to edges, joystick too far from skill cluster |
| 4:3 / tablet | 2048×1536 class | Panels too wide, line length too long — cap panel width |
| Ultrawide phone 21:9 | 2520×1080 class | Objective/minimap stranded; cap HUD spread, centre panels |
| Small window | 1280×800 | Text floor (§9), target floor (§5) |
| Notched / cutout | punch-hole landscape | Controls under camera — safe area (§11.3) |

Anchor **groups**, not single widgets (S): HP group to bottom-left,
skill cluster to bottom-right, boss bar top-centre with max width,
dialogue bottom full-width with max width. Inside a group, containers
arrange children; a container child does not keep manual position.

### 11.3 Safe area

Query `DisplayServer.get_display_safe_area()` (Android/iOS; returns the
unobscured rect where interactive controls should render, S) and
`get_display_cutouts()` on Android, and inset the HUD root accordingly.
Re-query on resize/rotation.
No interactive element may sit inside a cutout or under the Android
gesture bar; decorative panel bleed into those zones is fine.

### 11.4 Control-node architecture

```text
CanvasLayer (HUD)            CanvasLayer (Menus)      CanvasLayer (Dialogue)
└─ Control (full rect,       └─ Control (full rect)   └─ Control (full rect)
   safe-area inset)             ├─ Dim (ColorRect)       └─ MarginContainer
   ├─ TopBar (anchors)          ├─ Panel (CenterContainer)  └─ PanelContainer
   ├─ BottomLeft (HP group)     │   └─ VBox (title/tabs/…)     ├─ NamePlate (Label)
   ├─ BottomRight (skills)      └─ ToastQueue               ├─ Body (RichTextLabel)
   ├─ BossBar (top centre)                                  └─ Choices (VBox)
   └─ TouchControls (joystick + buttons)
```

- HUD under `CanvasLayer` so the game camera never moves it (S).
  Layers ordered: world < HUD < dialogue < menus < toasts < debug.
- Layout with anchors + `MarginContainer` / `VBoxContainer` /
  `HBoxContainer` / `GridContainer` / `ScrollContainer`; steer with
  `size_flags_*` and `custom_minimum_size`, not hand-placed pixels (S).
  Full-rect roots use anchors preset full rect (anchors **and** offsets).
- **One project Theme** (`gui/theme/custom`) carries all tokens (§3):
  colours, constants, fonts, font sizes, icons, StyleBoxes per control
  type (S). Theme lookup cascades local override → node theme →
  ancestors → project theme → default (S); per-node
  `add_theme_*_override` is for exceptions only. Recurring variants
  (primary button, danger button, tab, slot) are **theme type
  variations** based on Button/Panel, set via `theme_type_variation`.
- Panels/buttons: `StyleBoxFlat` (navy fill, gold border, radius,
  content margins, shadow) for most; `StyleBoxTexture` nine-patch only
  where painted ornament must stretch without distorting corners.
  Focus StyleBox is an outline overlay, designed to sit over normal/
  pressed without hiding them (S).
- Text: `Label` for plain text, `RichTextLabel` with BBCode for
  dialogue/journal emphasis; set all five RichTextLabel font slots
  (normal/bold/italic/bold-italic/mono) or bold words change typeface
  (S). Typewriter via `visible_characters`, never by rewriting the
  string each frame (S). Fonts: `FontFile` (.ttf/.otf) bundled with the
  game, `FontVariation` for synthesised weights, fallback fonts for
  missing glyphs, MSDF enabled so text stays crisp across UI scale (S).
- Focus: first control grabs focus on menu open (`grab_focus()`),
  touch focus order on everything reachable by touch (mobile-only),
  `focus_neighbor_*` set only where automatic geometry guesses wrong (S).
  Closing a menu returns focus to the control that opened it.
- Input: actions in the Input Map (`ui_accept`, `dash`, `skill_1`…),
  prompts read the bound events; touch buttons emit the same actions
  as keys so gameplay code has one path. `mouse_filter` set deliberately:
  decorative controls ignore, panels stop, HUD chips that must not eat
  world taps pass through.
- Data flow: HUD reads game state via signals/autoload state, never by
  polling every frame where a signal exists; cooldown sweeps update in
  `_process` only while cooling down. No string formatting allocations
  per frame for static labels.
- Localisation: all strings via translation keys (`tr()`), layout
  tested with +40% string expansion and a pseudo-locale; numbers/dates
  formatted per locale; RTL mirroring noted as future work with anchors
  chosen so it is possible.


## 12. Workflow steps and QC checklist

### 12.1 Steps per screen/element

1. **Inspect:** read canon/brief, existing Theme tokens, neighbouring
   screens; note what already exists before designing new.
2. **Research:** check ≥3 reference games for substantial screens
   (standing rule) — note what they do, what Eclipsia will do differently
   and why; check platform/accessibility guidance for the pattern.
3. **Design:** fill the decision contract (§2); wireframe at 1920×1080
   and at a tall-phone ratio; tier every element (§4).
4. **Prototype:** greybox Control scene with real containers/anchors and
   longest strings; run at the §11.2 matrix before any art.
5. **Implement:** Theme tokens/variations first, then scene, then
   signals; no hard-coded colours/sizes that belong in the Theme.
6. **Test:** task tests + mis-tap test + matrix captures (below).
7. **Capture:** real-renderer screenshots at each matrix case, over
   brightest and darkest scenes; inspect internally.
8. **Review:** independent reviewer against this checklist; maker fixes.
9. **Improve:** record tuned numbers back into this file, replacing (T)
   with measured values and the date/device they came from.

### 12.2 QC checklist (all must pass or be explicitly waived with reason)

**Layout & scaling**
- [ ] Passes every §11.2 case: no overlap, no clipping, centre clear,
      HUD coverage <15% in combat, panel max-widths respected.
- [ ] Safe area honoured on a notched device (or simulated cutout);
      nothing interactive under camera/gesture bar.
- [ ] UI scale 0.75 / 1.0 / 1.5 and text size 85% / 100% / 130%:
      no clipped text, no targets below floor.
- [ ] Longest strings + pseudo-locale (+40%) fit; numbers tabular.

**Touch & input**
- [ ] All targets ≥48 dp, spacing ≥8 dp; primaries per §5.1; hit area
      ≥ visual everywhere.
- [ ] Move + dash + skill simultaneously on a real device; no dropped
      or stolen touches; joystick floating and fixed modes both work.
- [ ] Mis-tap test: 20 rapid dash/ultimate alternations, zero wrong
      activations (T threshold); destructive actions confirm.
- [ ] Touch-only completion of every menu task.
- [ ] Android Back behaviour correct at every depth.

**Readability & accessibility**
- [ ] Contrast measured (not assumed): ≥4.5:1 text, ≥3:1 large/UI,
      over brightest and darkest world scenes.
- [ ] Greyscale capture: HP, form, cooldowns, objective, rarity,
      danger all still identifiable without colour.
- [ ] Reduced motion on: no slides/scales/flashes remain; flash rate
      ≤3/s everywhere; shake/flash settings work.
- [ ] Dialogue: typewriter skippable in one tap, log complete, choices
      ≥48 dp, captions option works, text sizes apply.
- [ ] Disabled/locked states explain themselves; errors differ from
      success without colour/sound.

**State & content**
- [ ] Empty, locked, error, and first-time states designed and shown.
- [ ] Pause semantics correct (timers/cooldowns/telegraphs frozen);
      combat starting under an open panel behaves as contracted.
- [ ] Every string is a translation key; no text baked into images;
      font/icon licences recorded.
- [ ] Toasts/banners queue correctly, max visible respected, never
      cover the skill cluster or dialogue choices.

**Performance** (proposals, §13)
- [ ] UI frame cost, draw calls and texture memory inside budget on the
      low-end test device; no per-frame allocations in HUD updates.
- [ ] Menu open/close and tab switches hitch-free; list scrolling
      (journal/codex) stays at target frame rate with full data.

## 13. Budget proposals (T — set by measurement, then lock)

These are starting proposals to argue with data, not canon. Measure on
the current test phone and one low-end Android device; replace with
locked numbers once two consecutive builds meet them.

| Budget | Proposal (T) | Why |
|---|---|---|
| HUD draw calls | ≤40 in combat | Canvas items batch poorly across textures; atlas icons |
| Menu draw calls | ≤80 per screen | Panels + slots + icons; reuse StyleBoxes |
| UI texture memory | ≤32 MB total (icons, panels, portraits) | Leaves room for world on low-end devices |
| Icon atlas | One atlas per icon family, mipmapped | Fewer texture swaps, crisp at UI scale |
| Fonts | ≤2 families, subsetted, MSDF | Download size + glyph coverage |
| HUD CPU | ≤0.5 ms/frame at 60 FPS target | Signals over polling; sweeps only while cooling |
| Menu open latency | ≤100 ms to interactive | No loading spinners inside pause |
| Animation | Tweens on transform/opacity only | Avoid layout thrash; containers re-sort is not free |
| String work | Zero per-frame formatting for static text | GC/allocation hitches read as input lag |

Frame-rate context: 60 FPS is the design target; 120 is gated opt-in on capable mobiles (29/52)
(L); UI must not be the reason a device misses its tier. If UI cost
forces a choice, cut ornament (blur, layered shadows, animated
backgrounds) before cutting target size, contrast or text size.

## 14. Risks and open decisions

- **Minimap vs compass vs neither:** Tier-2 orientation can be served by
  objective marker + compass strip more cheaply than a live minimap;
  decide with Level Design before building either. A bad minimap is
  worse than none.
- **Tap-to-move as alternative movement:** accessibility win, combat
  risk; prototype behind a setting, measure mis-taps.
- **Portrait support:** menus must survive rotation; gameplay portrait
  is a separate design, not a stretch — needs explicit Neonyne decision.
- **Colour-blind palettes:** floor is colour-independence (§10.2);
  dedicated palettes need testing with simulated vision and, ideally,
  colour-blind players.
- **Blazium deltas:** verify `canvas_items`/`expand`, safe-area APIs and
  MSDF font behaviour in Blazium 0.9.149 specifically; Godot 4.x docs
  are the reference, the fork is the truth. Record any delta here.
- **Ultimate self-damage legibility:** cost must be understood before
  first use without a wall of text; test comprehension explicitly.

## 15. Sources

Authoritative and practitioner sources consulted; all design numbers
above are paraphrased into Eclipsia's own rules, with (S) marking where
a sourced floor was adopted.

- Android Developers, Godot form factors / stretch / anchors:
  https://developer.android.com/games/engines/godot/godot-formfactor
- Godot docs, DisplayServer (safe area, cutouts):
  https://docs.godotengine.org/en/4.4/classes/class_displayserver.html
- Godot docs, GUI skinning / Theme items / StyleBox focus overlay:
  https://docs.godotengine.org/ko/4.x/_sources/tutorials/ui/gui_skinning.rst.txt
- Godot UI scaling and anchors (canvas_items + expand, UI scale factor):
  https://www.envyui.com/blog/godot-ui-scaling-anchors
- Game HUD design (glanceability, fixed homes, animate changes,
  colour independence, text floor):
  https://www.envyui.com/blog/game-hud-design
- Game UI for small screens (thumb zones, generous targets, calm HUD):
  https://www.lacnova.com/articles/game-ui-design-for-small-screens
- Accessibility basics for small mobile games (Game Accessibility
  Guidelines, WCAG 2.2, Apple/Android floors):
  https://satyajiit.dev/writing/accessible-mobile-games/
- Google Playables design best practices (contrast, 48 dp targets,
  button states, keyboard support):
  https://developers.google.com/youtube/gaming/playables/certification/best_practices_design
- Godot themes, StyleBox, fonts, responsive scaling (theme cascade,
  type variations, MSDF, RichTextLabel BBCode):
  https://tutorialscenter.com/godot/themes-and-responsive-ui
- RichTextLabel font slots and typewriter practice:
  https://uhiyama-lab.com/en/notes/godot/japanese-font-richtextlabel/
- WCAG in games (contrast, text zoom, target size, drag alternatives):
  https://www.paweljarosz.pl/blog/accessible-games-wcag.html

*End of workflow 16. Update tuned (T) values with device/playtest data
as they are measured; do not let this file drift from the shipped Theme.*
