# 20 — Save System + World Streaming (in depth)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — Purpose; When to use / when not; 0. Decision questions (44: decision-first); 1. Reference games — take / adapt / reject; Tools; Part A — Save system; Part B — World streaming; Part C — Transitions and loading UX; Part D — Scope, workflow, testing, gates; Anti-patterns (ban list). Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Boundary header (BOUNDARIES.md).** **Owns:** save/streaming implementation — save format, slots,
> autosave/checkpoint semantics, versioning/migration, corruption recovery, world partitioning into cells, residency
> rings, threaded loading, activation budgets, transition transaction (claim→load→verify→move→release), and the
> failure/soft-lock matrix for both systems. **Does not own:** map/fast-travel *UX* and marker rules (46), macro
> world/regions/ routes/gating and sanctuary placement (21), interior cutaway/roof occlusion (43), content data
> schemas/ID grammar/validation (56), GDScript code craft/architecture (40), engine facts (28), device tiers/FPS
> target (29), renderer cost (52), per-asset budgets (41), CI pipeline stages (57), QC verdict system (58). Where
> those files state a number, this file cites it, never re-derives a second table. BOUNDARIES.md wins any conflict;
> canon + master directive + Neonyne's latest direction win over everything.
>
> **Project lock:** Eclipsia — open
> connected world, 3D isometric action RPG, Blazium **0.9.149** (Godot 4 line) / GDScript, Android mobile-only (no
> desktop), orthographic iso camera, compact dense continent, ordered main-quest chain inside a freely traversable
> world, diegetic soft gating, Chapter 1 Briarford first. Free tools only. Current test phone (POCO X6 Pro) is **not**
> the minimum spec. Excluded, never re-propose: localization, accessibility, marketing, monetization, cloud
> accounts/multiplayer.
>
> **Canon anchors used here:** sanctuaries are death-respawn + fast-travel points; fast travel
> is sanctuary→sanctuary, free, discovered-only, **until Neonyne changes it** (46 §8.1's anywhere-safe→sanctuary
> reading is an open Neonyne decision, D1 in Open decisions — this file builds the pipeline so either origin rule
> works); death returns Elyra to the last sanctuary; white crystal = Elyra/sanctuary only; no conventional gear; input
> buffer 200 ms (transition input-lock must not eat buffered intents silently, §12).
>
> **Labels (44):** `[Canon]`
> Neonyne/studio-adopted truth · `[Sourced]` stated by a cited source (verbatim URL in §19) · `[Proposal]` Eclipsia
> rule/budget derived from sources — adopt, then validate on device · `[Verify]` must be checked against the actual
> Blazium 0.9.149 build/device before code depends on it. Godot docs describe the upstream line Blazium forks;
> signatures can drift. A proposal quoted later as a fact is a defect.
>
> **Status 2026-12-27 — honest state:** the 2D
> slice was deleted 2026-12-27. Reusable from it: versioned JSON save/migration design, dialogue+data, quest logic,
> and the streaming decision core (cells become XZ metres in 3D). `main.tscn` is an empty Node3D stub.
> **Autotest/playthrough are NOT RUN in 3D; every QC gate in §18 is NOT RUN.** Nothing in this file is device-proven
> yet. This file is a workflow proposal: it does not change canon, chapter structure, or sanctuary rules; counts it
> proposes (slots, cell size, budgets) are coordinator/owner-gate decisions.

## Purpose

Two systems that fail silently and ruin trust if bolted on late:

1. **Saving** — a player's hours must survive a crash, a dead battery, an app kill by Android, a game update that
   changes the data shape, and a half-finished write. Loading an old or damaged save must recover or refuse cleanly,
   never soft-lock or wipe progress.
2. **Streaming** — one connected continent cannot sit in phone memory at full detail. Cells around Elyra load ahead of
   her movement, distant cells collapse to cheap proxies, and fast travel / death / chapter transitions land her only
   in a fully-ready place — without hitches, pop-in in view, or falling through unloaded collision.

They meet at three points, treated here as one design: **sanctuaries** (autosave + respawn + fast travel), **world
deltas** (what the player changed in a cell is saved sparsely and re-applied when that cell streams back in), and
**load order** (a save is only playable once its destination cells, collision, and navigation are resident).

## When to use / when not

- Designing or changing save format, slots, autosave triggers, flags, quest state, or migration.
- Adding a region, town, interior, or sanctuary; partitioning the world into cells; changing view distance or LOD.
- Any "save corrupted / lost progress / fell through world / pop-in / hitch crossing the map / fast travel hangs"
  report.
- Before a milestone: save-compatibility and traversal-soak gates (§17–§18).
- **Not** for: publishing/APK approval (owner gate), cloud saves/accounts (excluded), anti-cheat (single-player local
  saves are player-owned; §2), map/marker UX (46), where sanctuaries sit (21), how a roof fades (43).

## 0. Decision questions (44: decision-first)

| # | Decision | Kill threshold / what would change it |
|---|---|---|
| Q1 | JSON envelope vs saved `Resource` vs binary `store_var`? | Any route that can execute code from `user://` is dead on arrival (§2) |
| Q2 | What does death roll back — position/HP only, or all unsaved deltas (40 §4.8 reading)? | Open decision D2 (Open decisions); pipeline must support either without schema change |
| Q3 | Cell size 64 m vs 32/128 m? | If p95 cell load+activate at dash speed outruns the collision lead distance (§9), shrink cells or widen ring — measured, not debated |
| Q4 | Near ring 3×3 vs 5×5 at low tier? | If low-tier resident memory (§11) exceeds ceiling with 3×3, the answer is smaller cells/cheaper proxies, never a 1×1 ring Elyra can outrun |
| Q5 | Loading screen vs fade-only for fast travel? | If destination ring is resident in <800 ms `[Proposal, 46 §8.2]`, skip the screen; never pad to show art |
| Q6 | `use_sub_threads` on or off? | A/B on device with real cells; whichever raises main-thread frame time loses (§10) |

**Verdict in one paragraph `[Proposal]`:** versioned, checksummed JSON envelope per slot, written atomically
(temp→verify→backup rotate→rename→verify), migrated by a pure-function chain against permanent golden fixtures; 64 m
XZ cells on a uniform grid, near 3×3 / mid 5×5 / far-proxy residency with one-cell hysteresis, predictive threaded
loading via `ResourceLoader`, frame-budgeted main-thread activation, and one transition transaction
(claim→load→verify→move→release) shared by fast travel, death, chapter change, and scene interiors. Sanctuaries are
the save boundary and the streaming safe-landing guarantee. All numbers are starting budgets to replace with Briarford
device measurements.

## 1. Reference games — take / adapt / reject

Per 44 §5.1/§18: ≥3 references, including failure modes. These are design/UX references; none of their engines,
budgets, or team sizes transfer to a mobile-only Blazium project.

### 1.1 CrossCode (Radical Fish) — closest structural cousin

- `[Sourced]` Autosaves happen on map change and at plot points; death reloads the last autosave, losing current-map
  progress; manual save anywhere outside combat into multiple slots, top slot reserved for autosave; save file is
  JSON-based (slots + `autoSlot`) (§19).
- **Take:** autosave slot physically separate from manual slots; autosave on area/plot boundaries, not on a timer;
  multiple manual slots encouraged for a long RPG; JSON state with slot metadata.
- **Adapt:** CrossCode's discrete maps make "autosave on map change" well-defined; Eclipsia is one connected
  continent, so the equivalent boundaries are sanctuary attune/rest, chapter start/end, major quest-stage completion,
  fast-travel arrival (§6) — cell crossings must **not** autosave (a cell border every ~13 s at 5 m/s `[Inference from
  21 §10]` would write constantly and teach players that borders are checkpoints).
- **Reject:** death losing current-map chest/quest progress as a default — that is Q2/D2, a Neonyne/coordinator call,
  not an import. Also reject encrypted/obfuscated savestrings: §2.

### 1.2 Elden Ring — sanctuary grammar at open-world scale

- `[Sourced]` Sites of Grace: rest restores HP/FP, refills flasks, sets respawn, respawns most enemies (not
  bosses/NPCs); discovered graces are fast-travel destinations from the map when not in combat/dungeon; death revives
  at last grace (or a Stake of Marika); loading screens between fast travel/deaths carry tips; ~3 s zone loads
  observed on PS5 in network test (§19).
- **Take:** one node type carrying rest+respawn+travel+save-anchor (Eclipsia sanctuary, `[Canon]`); undiscovered nodes
  advertise by light in-world, not by map pin (46 owns the UX); loading screen shows destination + one useful line,
  never a fake bar; arrival is safe by construction (46 §8.5).
- **Adapt:** Stakes of Marika (mini-checkpoint near death site) → Eclipsia shrines are explicitly **not**
  respawn/travel (21 §9.2), so the runback budget is met by sanctuary spacing (21 §9.3: median death-to-re-engagement
  ≤60 s pure), not by a second checkpoint class. If playtests show boss runbacks hurting, that is a 21 spacing fix or
  a Neonyne canon change, not a quiet stake-clone.
- **Reject:** single autosave character file with no manual slots ("no backsies") — on mobile, interruption and update
  risk demand manual slots + backups (§6); enemy-respawn-on-rest as a blanket rule (Eclipsia encounter reset is
  07/17/47 territory; streaming must not decide it, §10.4).

### 1.3 Genshin Impact — mobile streaming/loading failure modes

- `[Sourced]` Loading screen on teleport to an unrendered location, domain entry/exit, cutscene boundaries;
  destination emblem shown; background flips white/black by in-game time; mobile texture/ object pop-in from draw
  distance is a long-standing player complaint (§19).
- **Take:** destination identity on the loading screen (46 §8.2 map-flavoured screen); teleport only to discovered
  nodes; treat pop-in inside the playable view as a defect class with a named owner (this file), not as "mobile being
  mobile".
- **Adapt:** Genshin's world is far larger and server-backed; Eclipsia's compact continent (21: ~1.8 km bounding box)
  plus iso camera's bounded footprint means near-ring pop-in should be *eliminable*, not merely reduced — that is the
  §18 gate.
- **Reject:** loading screens for short hops that are already resident (fade only, §12); any always-online save
  assumption (excluded scope).

### 1.4 Breath of the Wild + Hollow Knight — activation & bench lessons

- `[Sourced]` BotW shrines/towers become fast-travel gates on activation, before completion; seen-but-not-activated is
  a distinct icon state. Hollow Knight benches save+heal+set respawn and reset rooms; fast travel is a separate
  station network; a save icon spins until the write completes (§19).
- **Take:** seen vs attuned as distinct saved states (46 §8.3); visible saving indicator that ends when the write
  *verifies*, not when it starts (§6.4); rest resetting local encounter state is a designed, communicated rule
  wherever Eclipsia adopts it.
- **Reject:** BotW-scale travel-node density (120 shrines) for a 1.2–1.5 km² continent (21 §2.2) — sanctuary count is
  an output of spacing maths (~14–18 continent-wide `[Proposal, 21 §9.1]`), not a quota; Hollow Knight's save-point-
  only profile (no slots).

**Synthesis `[Proposal]`:** CrossCode's slot/autosave discipline + Elden Ring's single sanctuary grammar + Genshin's
destination- labelled loading (minus its pop-in) + BotW/HK seen-vs-attuned and honest save indicator. Failure leg:
every reference above has shipped save-loss or pop-in complaints at some point; the defence is not a better format, it
is atomic writes, backups, goldens, and a traversal soak on the weakest device (§17).

## Tools

| Tool | Role |
|---|---|
| `FileAccess` / `DirAccess` (GDScript) | Raw save I/O under `user://`, temp-file + rename atomic writes `[Sourced]` |
| `ResourceLoader.load_threaded_request()` family | Background cell/scene loading with progress polling `[Sourced]` |
| `ConfigFile` | Settings only (audio, display, controls) — separate file from game state `[Sourced]` |
| `HashingContext` (SHA-256) | Payload checksum in the save envelope `[Proposal]` |
| Blazium Debugger → Monitors + Profiler | Draw calls, primitives, VRAM, frame/physics time while traversing (08 owns the proof gate) |
| Headless test scene / script | Migration fixtures, corruption fuzzing, load/unload leak cycles (57 stages) |
| Real Android device(s) | Only trustworthy streaming/memory/thermal proof; editor numbers do not transfer |
| Debug overlay (dev builds) | Cell grid + residency states, load queue, save state, memory counters (§10.5) |

---

## Part A — Save system

### 2. Format decision: versioned JSON envelope, not a saved Resource

Godot offers three common routes — `ConfigFile`, JSON via `FileAccess`, and a custom `Resource` written by
`ResourceSaver` `[Sourced]`. For Eclipsia player saves, choose:

- **Game state: JSON dictionary inside a checksummed envelope**, written with `FileAccess` to `user://` `[Proposal]`.
  Reasons: it is plain data (nothing in it can execute), it diffs and migrates field-by-field, external tools/tests
  can read fixtures, and a player sharing a save for a bug report cannot hand us code. The deleted 2D slice's
  versioned-JSON save/migration design is the reusable core here; only the payload's spatial fields change (XZ metres,
  cell IDs) `[Canon context: 2026-12-27 reset]`.
- **Settings: `ConfigFile`** at `user://settings.cfg`, read with defaults for every key `[Sourced]`. Settings never
  live in a save slot; deleting a slot must not reset controls. Settings save immediately on change, separately (40
  §4.8).
- **Authored definitions** (quest definitions, cell manifests, item tables) may be `Resource`s/JSON under `res://` —
  shipped content we control, format per 56's matrix. **Never `ResourceLoader.load()` a `.tres`/`.res` from `user://`
  as a save**: a resource file can declare scripts that run on load, so a tampered or downloaded save becomes code
  execution; Godot guidance and community write-ups warn against loading resources from untrusted sources `[Sourced]`.
  Same logic: if binary `store_var` is ever used, pass `allow_objects = false` on read `[Sourced]`.
- `res://` is read-only after export; all player data goes to `user://`, which maps to a per-user writable folder per
  platform `[Sourced]`. On Android that is app-private storage: uninstall or clear-data destroys saves, and there is
  no cloud backup in scope — say so plainly in-game if a delete/clear warning is ever shown `[Proposal]`; do not imply
  a backup that does not exist.

Known JSON costs, accepted deliberately: numbers come back as floats (cast on load), `Vector3`/colors become arrays
(encode explicitly as `[x, y, z]`), dictionary keys are strings (use string IDs everywhere — §3) `[Sourced]`.
Encryption/obfuscation is **not** a goal: any key ships in the binary, so it only stops casual editing `[Sourced]`. A
checksum (§3) is for corruption detection, not tamper-proofing; a player editing their own single-player save is their
business.

### 3. What to save: authoritative state, sparse deltas, stable IDs

Save the **inputs** to the simulation, not its outputs. Derived values are recomputed on load; saving them creates two
sources of truth that disagree after a balance patch.

| Save (authoritative) | Derive on load (never save) |
|---|---|
| Level, XP, crystal/shard progression, unlocked forms/skills | Effective stats, damage numbers, cooldowns |
| HP/resource at save moment (clamped by respawn rules) | Regen timers, buff/debuff remaining time* |
| Position: cell ID + local offset + facing; last sanctuary ID | Camera transform, physics velocity, interpolation state |
| Flags, quest state/stage/counters, choices | Quest marker position (46 resolves from target binding), journal text |
| Inventory counts, currency, key items | Shop prices, drop tables |
| Sanctuary ledger (§5), map discovery state (46 §11.4) | Map reveal rendering, compass ticks |
| Cell deltas: collected/opened/defeated, keyed by ID | Enemy HP/aggro/positions, ambient NPC exact positions |
| Time-of-day, weather state + RNG stream seeds | Particle/VFX state, audio playback position |
| Playtime, deaths, stats (display only) | Anything gameplay-critical from stats |

\* `[Proposal]` Short combat buffs do not survive save/load or death; long story states are flags, not buffs. If a
future system needs a timed state to persist, it saves an expiry in playtime seconds and re-derives remaining time —
never a live `Timer`.

Rules:

- **One writer.** A single `SaveService` autoload owns all slot files; it does slots/atomic
  write/checksum/version/migration/ backup and **no game semantics** (40 §4.8). `Session`/subsystems own their slice
  schema and expose `capture_state() -> Dictionary` / `apply_state(data)`; none opens its own file. Concurrent writes
  are serialized through one queue — Godot provides no file locking for `user://` `[Sourced]`.
- **Snapshot at a frame boundary.** Capture copies state into a plain dictionary first; serialization/writing then
  works on that copy, so gameplay continuing during the write cannot produce a half-old/half-new save.
- **Stable string IDs, never scene paths or node names.** Every quest, flag, item, sanctuary, pickup, door, chest,
  boss, and cell has a registry ID. Grammar is owned by 56 §4.1 (`<kind>_<scope>_<name>` snake_case, e.g.
  `quest_ch1_second_bowl`, `sanctuary_briarford`, `poi_briarford_plaza`); earlier dotted examples in this file are
  superseded by 56, and any already-live ID is grandfathered — stability beats grammar (56 §4.1). Renaming a scene or
  moving a node must not break old saves; IDs are never reused for a different meaning, even after content is cut
  (tombstones, 56 §4.3).
- **Sparse world deltas.** The authored cell scene is the default world. The save stores only differences: collected
  pickups, opened doors/chests, defeated bosses, changed NPC states — keyed by cell ID, then object ID. A fresh save
  is small; a 40-hour save grows with what the player actually touched, and streaming re-applies a cell's delta when
  it becomes active (§10.4).
- **Absent = default.** Flags and deltas default when missing, so adding new content does not require migrating every
  old save (see §7 for when a version bump *is* required).
- **Unknown = drop + log.** Unknown IDs on load are dropped and logged, never a crash and never a silent quest reset
  (§7).

### 4. Schema

Envelope (outer file) `[Proposal]`:

```json
{
  "magic": "ECLIPSIA_SAVE",
  "schema_version": 3,
  "game_version": "0.4.0",
  "slot_id": "manual_1",
  "saved_at_unix": 1798000000,
  "playtime_sec": 12345,
  "chapter_id": "chapter_01",
  "last_sanctuary_id": "sanctuary_briarford",
  "checksum_sha256": "<hex of payload_json bytes>",
  "payload_json": "{ ...game state as a JSON string... }"
}
```

Storing the payload as a string makes the checksum unambiguous (hash the exact bytes; no dictionary-
ordering/canonicalisation problem) and lets the slot-select screen read metadata (chapter, playtime, last sanctuary,
date) without parsing full state. Cap accepted file size (e.g. 8 MB `[Proposal]`) before parsing — a larger file is
corrupt or hostile, not a save. Envelope fields are display/routing only; gameplay truth is the payload, and if they
disagree the payload wins and the envelope is rewritten on next save `[Proposal]`.

Payload sections (all IDs strings; positions `[x,y,z]` arrays):

| Section | Contents |
|---|---|
| `meta` | Chapter number/id, difficulty, new-game-plus count, creation time, content-version stamps |
| `player` | Level, XP, HP/resource, crystal/shard progression, unlocked weapon forms + skills, equipped form, position (cell ID + local offset, or interior ID + offset per 43 §10), facing, last sanctuary ID |
| `world` | Current region, time-of-day, weather state + RNG seeds per stream (40 §4.9), chapter world-state flags |
| `sanctuaries` | Sanctuary ledger (§5): seen/attuned per ID, last-rested, respawn pointer |
| `flags` | `flag_id -> bool/int/string` — story, tutorial, dialogue-seen, choice records (§5) |
| `quests` | `quest_id -> {state, stage_id, counters{}, started_at, completed_at, reward_granted}` (§5) |
| `inventory` | `item_id -> count`, currency, key items; no conventional gear `[Canon]` |
| `companions_npcs` | Per-character state quests/dialogue depend on (location override, relationship/choice values) |
| `cell_deltas` | `cell_id -> {object_id -> state}` sparse differences (§3) |
| `map_state` | Discovery/attunement/pins/reveal mask — shape owned by 46 §11.4, stored here |
| `stats` | Deaths, kills, distance, etc. — display only, never gameplay-critical |

Validation on load is part of the schema, not an afterthought: check magic, size cap, checksum, `schema_version`
range, then per-field type and range (HP within `[1, max]` after respawn rules — ultimate self-damage floor is 1 HP
`[Canon]`, a save must never resurrect Elyra dead or over-max; counts non-negative; position inside a known
cell/interior or fall back to last sanctuary; unknown IDs dropped-and-logged). Treat every loaded field as potentially
invalid `[Sourced]`. Validation failure routes to backup recovery (§6.3), never to a partially-applied state: apply is
all-or-nothing per slot load `[Proposal]`.

### 5. Flags, quests, chapter state, sanctuary ledger

- **Definitions are authored data** (in `res://`, versioned with the game, format/validation per 56): quest stages,
  objectives, flag registry with owner system and default. **The save holds only state.** A quest definition change
  between versions is handled by migration (§7), not by storing definitions in saves.
- **Quest state machine:** `locked → available → active → completed | failed`, with `stage_id` (string, not index —
  inserting a stage must not renumber old saves) and objective counters. Stage transitions are the only place
  rewards/unlocks are granted, and granting is idempotent: a `reward_granted` record in the same snapshot means a
  crash/reload cannot double-grant or lose a reward.
- **Flags are namespaced and typed by convention** (56 grammar): `flag_story_*`, `flag_choice_*`, `flag_tutorial_*`,
  `flag_dialogue_*`, `flag_world_*`. Boolean unless a counter/enum is genuinely needed. A flag, once set in a shipped
  build, keeps its meaning forever.
- **Chapter gating is data, not geography:** the ordered main-quest chain reads flags/quest states; diegetic gates
  (blocked pass, hostile region band) read the same state. Streaming never decides quest availability, and load timing
  must not change outcomes (§10.4). Chapter transitions are a transaction: flag/quest changes + checkpoint save +
  transition pipeline (§12) commit together or not at all `[Proposal]`.
- **Chapter flags** `[Proposal]`: `meta.chapter_id` is the player's current chapter; per-chapter completion is a flag
  (`flag_chapter_01_complete`), never inferred from quest states at load. World-state changes per chapter (21 §12:
  cleansing, thaw, forge-cold…) are flags read by cell activation, so revisiting an old region in a later chapter
  renders its new state from the same delta machinery — no separate "chapter version" of a cell scene unless 21/43
  author one.
- **Sanctuary ledger** `[Proposal]`: per sanctuary ID — `state: unseen | seen | attuned`, `first_attuned_playtime`,
  `rest_count`, `last_rested_playtime`; plus global `respawn_sanctuary_id` and `last_sanctuary_id`. Seen ≠ attuned (46
  §8.3: proximity marks seen; attune interaction grants respawn/travel/autosave). Corrupted/disabled sanctuary state
  is **derived from story flags**, not stored in the ledger, so a story beat can disable/restore travel without a
  ledger migration; respawn falls back to the previous attuned sanctuary and the journal notes it (46 §8.3) — never
  silently remove a travel point the player relies on. Shrines never enter the ledger as travel/respawn nodes (21
  §9.2); a shrine visit is a flag/delta at most.
- Keep a bounded recent-events log in dev builds only (last N flag/quest/sanctuary changes) for bug reports;
  diagnostics, never a source of truth.

### 6. Slots, autosave, checkpoints, atomic writes, corruption

#### 6.1 Slot model `[Proposal]`

3 manual slots + 1 autosave slot + 1 chapter-start checkpoint slot, all separate files (`user://saves/manual_1.json`,
`autosave.json`, `chapter_checkpoint.json`, …). Autosave never overwrites a manual slot; checkpoint is written only at
chapter start and never by autosave/manual save. The slot screen derives its list by scanning envelope headers — no
separate index file as a second source of truth (a cache is fine if rebuildable). Global profile data (settings-
adjacent unlocks, gallery) lives in its own file with the same atomic-write treatment. Deleting a slot is an explicit
player action with confirm; it deletes primary+backups for that slot only, and the game never deletes a slot on its
own (corrupt files are quarantined, §6.3).

What each slot *means* to the player, stated in UI copy `[Proposal]`: manual = "your bookmark, only you overwrite it";
autosave = "the game's bookmark, updated at sanctuaries and story beats"; chapter checkpoint = "start of this chapter,
for recovery". If UI copy cannot explain a slot in one line, the slot model is wrong.

#### 6.2 Autosave triggers and the death-rollback question

Autosave triggers `[Proposal]`: sanctuary attune/rest, chapter start/end, major quest-stage completion, fast-travel
arrival, death-respawn (after state settles at the sanctuary), and app backgrounding (§6.5). Periodic autosave only if
state is dirty **and** the game is in a safe state (not mid-combat, cutscene, dialogue choice, or streaming
transition), debounced to at most once per few minutes `[Proposal]`. Never autosave mid-transition, mid-dialogue-
choice, or during a boss phase change — those are the states that reload into soft-locks (§13).

**Reconciliation with 40 §4.8** ("sanctuary is the save boundary; unsaved deltas discarded by design"): two readings
exist and D2 (Open decisions) must pick one before Ch1 content depends on it. (A) *Checkpoint-rollback:* death/app-
kill discards everything since last sanctuary rest — CrossCode-like, punishing on mobile interruption. (B) *Progress-
persists:* flags/quests/inventory/ deltas commit to autosave on the triggers above; death rolls back only
position/HP/encounter state — Elden Ring-like. This file's pipeline supports either (the difference is *when*
`capture_state` commits and what death resets, not schema), but content must not be authored assuming one while the
other ships. Interim `[Proposal]`: build (B), label BLOCKED in QC until D2 is decided, because (A) on a phone that
Android can kill mid-route risks exactly the lost-progress trust failure §1.1 warns about.

#### 6.3 Atomic write protocol and corruption recovery

**Atomic write** — the core corruption defence. Opening the live file with `FileAccess.WRITE` truncates it
immediately, so an interrupted write destroys the previous good save `[Sourced]`. Instead, for every slot write:

1. Serialize envelope to bytes in memory.
2. Write to a temp sibling in the **same directory** (`manual_1.json.tmp`) — rename is only atomic within one
   filesystem `[Sourced]`.
3. `flush()`, check `get_error()`, `close()`.
4. Read the temp file back; verify size, parse, and checksum. On any failure, delete temp, keep old save, report.
5. Rotate backups: copy the current primary (if it validates) to `manual_1.json.bak1`, previous `bak1` to `bak2`
   `[Proposal: two generations]`. Copy via temp+rename too; never truncate a backup in place.
6. `DirAccess.rename_absolute(tmp, primary)` — on the same filesystem readers see either the whole old file or the
   whole new one, never a partial `[Sourced]`. If rename fails (e.g. target briefly locked), keep the temp file and
   retry shortly; do not fall back to copying over the primary in place. `[Verify]` rename-over-existing semantics on
   Android/Blazium.
7. Re-read/validate the primary once; only then emit `save_completed`, clear the dirty flag, and end the saving
   indicator.

Honest limit: `flush()`/`close()` push bytes to the OS; Godot exposes no `fsync`, so a power cut at the wrong instant
can still lose the newest write despite the rename `[Sourced]`. That is exactly what the two backup generations and
the separate autosave slot are for — the guarantee is "lose at most the last autosave", never "lose the character".

**Corruption recovery on load**, in order: primary → `bak1` → `bak2` → (for manual slot failure) offer the autosave. A
file that fails magic/size/checksum/parse/validation is **quarantined** (renamed with a timestamp suffix, kept for
support) — never silently deleted or overwritten, and the player is told in plain words what happened ("Slot 1 was
damaged; restored your backup from 14:02"). If everything fails, the slot shows as damaged with options to start fresh
in it or leave it untouched; the game still boots to title. Quarantine files are capped (keep newest N per slot
`[Proposal]`) so a pathological loop cannot fill storage.

**Disk-full / permission errors:** check every `FileAccess.open` for null and every write error; surface "couldn't
save — storage full?" and keep playing from memory state, retrying on next trigger. A failed autosave must never crash
or block gameplay.

#### 6.4 Save UX honesty

- Small saving indicator from capture start until step 7 verifies (Hollow Knight lesson, §1.4); never block input on
  the write; never show "saved" for a write that has not verified.
- Slot screen shows chapter, last sanctuary, playtime, date from the envelope header; a damaged slot says so before
  the player taps it, not after a failed load.
- No fake progress anywhere in save/load UI (§12.2).

#### 6.5 Android lifecycle / interruption

Mobile-only means the OS is a save-system actor `[Proposal]`: backgrounding, incoming call, low-memory kill, and
battery death are normal events, not edge cases.

- On application-paused/background notification `[Verify Blazium notification name]`: if state is dirty and in a safe
  state, autosave; if mid-combat/transition, save the last safe snapshot instead of the live one — a background
  autosave must never capture a half-transition.
- On resume: re-validate residency before unfreezing input (§12); if the process was killed, cold boot goes title →
  slot select with autosave offered first; never auto-load into gameplay without the player seeing which save they are
  resuming.
- Low-memory warning `[Verify]`: drop far proxies/LRU cache first (§10.3), never the near ring or save state.

### 7. Versioning and migration

- `schema_version` is an integer in the envelope, bumped **only** for breaking shape/semantic changes: renamed/removed
  field, changed type, changed meaning, quest stage split/merged. Purely additive optional fields with defaults do
  **not** bump. (Content schema versioning is 56 §5; this is the save schema — same discipline, separate counter.)
- **Migrations are a chain of pure functions** `migrate_v1_to_v2(data) -> data`, applied in memory on load, step by
  step, until current `[Sourced pattern]`. Each is small, total (never throws on missing keys — defaults instead),
  deterministic, and unit-tested against a golden fixture save captured from that schema version. Migrations never
  edit the file in place; the migrated state is written on next save.
- **Golden fixtures are permanent.** Every shipped schema version keeps a real save file in the test corpus; headless
  tests (57 stage 6) load each fixture, migrate, validate invariants (quest states legal, sanctuary known, inventory
  non-negative, chapter flag consistent), and re-save. Goldens are never auto-updated (57 §8); updating one is an
  explicit ticket with independent QC.
- **Newer save, older game:** if `schema_version` exceeds what the build supports, refuse to load that slot with a
  clear "update the game" message and **do not overwrite it** — autosave must never clobber a future save after a
  downgrade/reinstall. The file must be byte-identical after the refusal (tested, §17).
- **Pre-migration backup:** the first save written after migrating a slot keeps the pre-migration file as that slot's
  `.bak`, so a bad migration is recoverable for one generation.
- Content IDs referenced by old saves but removed from the game: resolve through 56's alias/tombstone registry, map to
  a successor or drop with a log line; loading must not fail because a side quest was cut. A tombstoned *sanctuary*
  respawn pointer falls back to the nearest attuned sanctuary by ledger order, or Briarford if none — never to an
  unloaded void.

### 8. Load flow

Title → slot select (headers only) → read + validate + migrate payload → apply state to managers
(flags/quests/inventory/ledger first, player second) → resolve spawn (saved position if its cell/interior is valid and
safe, else last sanctuary) → stream destination ring (§12) behind loading UI → place Elyra, enable input. Applying
state and streaming are one transaction from the player's view: no frame where Elyra stands in an unloaded cell, no
quest marker pointing into a cell that failed to load (marker degrades to region level until resident, 46 §11.2). A
load that fails at any step returns to slot select with the slot untouched — loading never writes.

---

## Part B — World streaming

### 9. Partitioning: cells, proxies, persistent layer

The continent is authored as **cells** on a uniform XZ grid `[Proposal: 64 m × 64 m, 1 unit = 1 m]`, consistent with
21 §10 (~28×28 bounding grid over the 1.8 km continent, ~250–350 land cells after ocean/void subtraction `[Inference,
21]`). Mobile guidance puts practical cell sizes around 64–128 m `[Sourced]`; the iso camera's visible footprint
(~45–60 m wide `[Inference, 21 §3]`) is modest and predictable, which favours the small end — but validate against
locked camera view width and Elyra's locked top speed before freezing (21 D-W1: speed lock precedes metre lock; design
assumption 5.0 m/s sustained `[Proposal, 21 §2.1]`, dash burst `[Verify]`). Cell size is a churn-versus-spike
tradeoff: small enough that loading one does not spike memory or frame, large enough that border movement does not
churn loads `[Sourced]`.

Each cell is:

- a **near scene** (`PackedScene`): full geometry, collision, navigation, interactables, spawn tables, occluders;
- a **far proxy**: one merged low-poly mesh (plus impostor sprites for landmark trees/towers) that reads correctly
  from iso distance and replaces the whole cell beyond near range — hierarchical LOD at cell granularity;
- a **manifest entry**: cell ID (56 grammar, e.g. `cell_west_briarford_04_07` `[Proposal shape]`), grid coords,
  bounds, near/proxy paths, dependency list, estimated resident bytes / triangles / draw calls, neighbours, interior
  links, sanctuary/spawn points, content version. The manifest is an explicit authored/generated registry (40 §4.8:
  `RegionManifest`-style) — **no runtime folder scanning** (export-unsafe).

Authoring rules: content belongs to exactly one cell (by origin point; large structures crossing borders are split or
assigned whole to one cell with bounds recorded); landmarks/sanctuaries sit near cell centres, never on four-cell
corners (21 §10); gate chokepoints (pass, ford, lift) are cell boundaries by design so a state change swaps few cells
(21 §10); shared materials/textures/meshes live in a common library so neighbouring cells deduplicate instead of each
carrying copies; interiors are sub-scenes linked from their parent cell (43 owns class/transition design), loaded on
approach/entry, exterior cell kept resident at proxy-or-better so exiting is instant.

**Persistent layer** (never streamed out): Elyra, camera rig, UI, `SaveService`/quest/flag managers, sky/lighting rig,
global audio. **Region layer** (loaded per region, cheap): region music set, weather profile, landmark proxies visible
across the region. Everything else is cell content. Persistent actors (Elyra, quest-critical NPCs) live outside cells;
cells hold static geometry, props, and spawn *definitions* — directors spawn actors, so encounter caps (≤6 enemies
`[Canon]`) and quest state survive cell unload/reload (40 §4.8).

Keep world coordinates compact (continent within roughly ±2 km of origin `[Proposal]`, satisfied by 21's bounding box)
so float precision never becomes a streaming problem; origin-shifting is out of scope unless the world outgrows that,
at which point it is its own ticket.

**Why not one scene per region / whole continent loaded?** `[Inference]` Ch1 alone might fit; the continent at near
detail will not fit low-tier memory (§11), and retrofitting streaming after content is authored as monoliths means re-
authoring every region. Cells are cheap insurance bought before content scales — but see §15: Ch1 ships the cell
system with a small ring, it does not need continent-scale content to prove it.

### 10. Residency, threaded loading, activation

#### 10.1 Rings and hysteresis

Residency is distance-based with **hysteresis** (load radius < unload radius) so standing on a border does not thrash
cells in and out `[Sourced pattern]`:

| Ring `[Proposal]` | Content | Simulation |
|---|---|---|
| Near (Elyra's cell + neighbours, 3×3 = 192 m span) | Near scenes, full collision/nav | AI, physics, interactables active |
| Mid (next ring, 5×5 minus near) | Near scenes loaded but dormant, or proxies where authored | No AI ticks; simplified/no collision; spawn tables armed |
| Far (rest of visible region) | Cell proxies / impostors only | None |
| Beyond | Manifest data only | None |

- **Hysteresis `[Proposal]`:** a cell loads when it enters its ring and unloads only when it is one full cell beyond
  the ring **or** has been outside for ≥5 s, whichever is later. Border oscillation test (§17) counts residency
  transitions; thrash = FAIL.
- Visual, collision, and AI activation radii are **separate knobs**: a cell can be visible before its enemies wake,
  and its collision must be ready before Elyra can reach it — collision readiness, not visuals, sets the minimum near
  ring given top movement speed (including dash). Lead-distance rule `[Proposal]`: `collision_lead_m ≥ top_speed_mps ×
  (p95 load + activation seconds) + 8 m margin`, measured on the weakest device; if the maths fails, widen the ring or
  slow the dash — never let Elyra outrun collision.
- Enemies/NPCs spawn from cell spawn tables filtered by flags/quest state at activation; quest-critical NPCs and
  bosses are pinned (never despawned by distance while their quest stage is active). Cell state machine: `Unloaded →
  Queued → Loading → Loaded → Active → (dormant) → Unloading`, with a reference count so fast travel, interiors, and
  cutscenes can hold cells resident. Duplicate threaded requests for an in-flight path are streamer bugs, not retry
  fodder (40 §4.8) — guard by state, treat "already loading" as success only at the API seam `[Verify Blazium
  duplicate-request behaviour]`.
- **Predictive loading:** the queue is scored by distance, movement direction/velocity (cells Elyra will enter in the
  next ~2–3 s first), camera view, and explicit claims (quest destination, fast-travel target, interior door approach
  per 43 §3) `[Sourced pattern]`. Reactive-only loading guarantees pop-in at sprint/dash speed. Prediction must be
  cancellable by reprioritisation, not by abandoning in-flight loads (§10.3).

#### 10.2 Threaded loading without hitches

Standard `load()` blocks the calling thread; `ResourceLoader` threaded loading is the tool for cells `[Sourced]`:

1. `ResourceLoader.load_threaded_request(path)` queues a background load; check the returned `Error` — a failed
   request is a cell failure (§13), not a silent retry loop `[Sourced]`.
2. Poll `load_threaded_get_status(path, progress)` each frame from **one** manager; `progress[0]` is 0.0–1.0 for
   loading bars `[Sourced]`. Progress is per-resource; a multi-cell transition aggregates by manifest byte estimates,
   and the bar must never run backwards or sit at 100% while activation remains (§12.2).
3. Call `load_threaded_get(path)` **only** when status is `THREAD_LOAD_LOADED` — calling it early blocks like `load()`
   `[Sourced]`. Handle `THREAD_LOAD_FAILED` / `THREAD_LOAD_INVALID_RESOURCE` as a cell-load failure (§13), not a
   crash. Collect each result once; a second `get` is a bug.
4. `use_sub_threads` (parallel sub-resource loading) is a measured choice, not a default: it can speed big scenes and
   can also slow the main thread `[Sourced]` — A/B it on device with real cells (Q6).

There is no `change_scene_to_*` in the streaming path: `SceneTree.change_scene_to_file/packed` deletes the current
scene and stalls until the new one runs; proper loading screens are manual, via autoload + background loading
`[Sourced]`. Eclipsia's world is one persistent `Main` that adds/removes cell scenes manually (add/hide/remove
strategies `[Sourced]`); scene-change APIs are for title↔game boundaries at most `[Proposal]`.

Threaded loading moves file I/O and resource construction off the main thread; **instantiation does not move**:
`instantiate()`, `add_child()`, `_ready()` cascades, physics/nav registration, and first-render shader compilation all
land on the main thread. So activation is **frame-budgeted**: a queue that instantiates/activates at most a budgeted
slice per frame (e.g. ≤1–2 ms of activation work, one heavy cell per frame at most `[Proposal]`), staggered across
frames, prioritised nearest-first. Pre-warm shared materials/shaders and pools (shard FX, hit FX, projectiles — 40
§7.5) during initial load/sanctuary transitions so a cell's first appearance is not also a shader-compile hitch. Cap
in-flight loads (count and estimated bytes, §11) so a fast-travel claim cannot flood memory with cells that will be
dropped.

#### 10.3 Cancellation, cache, unloading

**Cancellation honesty:** there is no clean "cancel this threaded load" to rely on; an unwanted in-flight load is
marked dropped, and when it completes its resource is either kept in a small LRU cache (likely to be re-entered) or
released without instantiating. Unloading = remove node, drop references, let resource cache evict; verify with VRAM
monitors that memory actually returns (§17 leak cycle), because cached resources can outlive the cell node.
`CACHE_MODE_IGNORE` forces re-reads where stale cache is a correctness issue (save-adjacent data), at a reload cost —
use deliberately, not everywhere `[Sourced]`. Low-memory pressure evicts LRU → far proxies → mid ring, in that order,
and never near-ring collision `[Proposal]`.

#### 10.4 Deltas, spawns, determinism

When a cell becomes active, apply its `cell_deltas` from the current save snapshot **before** enabling
interactables/AI (collected pickup absent, opened door open, defeated boss gone). When a cell unloads, nothing is
harvested from nodes — deltas were recorded into save state at the moment the player changed them. (40 §4.8 phrases
this as extract-on-unload/apply-on-load; the invariant both readings must keep: streaming timing never changes
gameplay outcomes, and a crash between change and unload cannot resurrect a collected pickup `[Proposal
reconciliation]`.) Spawn seeds derive from stable IDs + save RNG streams, not from load order or frame count `[Sourced
principle]`; seeded RNG streams per system, never global `randf()` in gameplay (40 §4.9).

#### 10.5 Debug overlay (dev builds) `[Proposal]`

Cell grid with per-cell state colour, load queue with priorities, in-flight bytes, activation ms last frame, resident
estimate vs `Performance` monitors, save state (dirty/last verified write), transition state. Every streaming bug
report includes an overlay capture; "pop-in somewhere near Briarford" without cell IDs is not an actionable ticket.

### 11. LOD, HLOD, MultiMesh, memory budgets

Three complementary tools, used together `[Sourced]` (engine facts: 28 §7; asset budgets: 41; renderer cost: 52):

- **Automatic mesh LOD** (import-time simplification, screen-size based, project threshold + per-node `lod_bias`):
  leave on for imported meshes; reduces triangles but not draw calls/material cost, can damage thin/skinned geometry —
  disable per-asset where QC shows damage `[Sourced]`.
- **Visibility ranges (manual HLOD)** on `GeometryInstance3D`: complementary `visibility_range_begin/end` bands swap
  detailed clusters for merged proxies/impostors or cull small props outright (clutter ending at 30–60 m is a classic
  high-ratio win) `[Sourced]`. Margins prevent border flicker; fade modes hide pops but force transparent rendering —
  prefer hard cutoffs at iso distances, reserve fades for hero landmarks `[Sourced]`.
- **Occlusion culling** (`OccluderInstance3D`; CPU-rasterised buffer; occludee AABB must be fully hidden): strongest
  in dense towns/interiors, weakest in open fields — an elevated iso camera sees *over* most walls, so expect less
  outdoor benefit than a ground-level game. Bake occluders from static `MeshInstance3D` (MultiMesh/particles/CSG are
  not baked) `[Sourced]`; keep only where device profiling shows a win — it costs CPU every frame whether or not it
  culls.
- **MultiMesh:** thousands of instances, one draw call per surface, **no per-instance frustum culling** — chunk by
  cell and LOD level with tight custom AABBs, visibility range per chunk; instances have no scripts/collision, add
  simplified `StaticBody3D` only where gameplay needs it (28 §7, 40 §7.5) `[Sourced]`.
  Foliage/grass/rocks/fences/crystals are MultiMesh per cell, never individual nodes. Anything that fades individually
  (roofs, canopies — 43 §7) is not MultiMesh.

Iso specifics: frustum culling is automatic but a single merged mesh with a huge AABB defeats it — merge per
cell/cluster, never per region. Tall landmarks (towers, sanctuary crystals, cliffs) need region-layer proxies visible
beyond their cell's near ring or the skyline pops. Lights/decals get distance fade; shadow-casting is a near-ring
privilege (shadow lights: 1 directional + ≤2 dynamic, BOUNDARIES).

**Budgets `[Proposal — validate on device; BOUNDARIES stricter wins]`.** BOUNDARIES provisional worst-view caps bind
every view: draw calls ≤120 design / ≤150 target / >300 ship-block (BOUNDARIES single source), visible tris ≤250k pre-shadow, skinned ≤12, 60 FPS
design target. Streaming residency starting points, replaced by Briarford measurements before the continent scales:

| Budget | Low (2–3 GB RAM) | Mid (4–6 GB) | High (8 GB+) |
|---|---|---|---|
| Total game memory (PSS) ceiling | ≤ 900 MB | ≤ 1.2 GB | ≤ 1.6 GB |
| Streaming resident (cells + proxies) | ≤ 300 MB | ≤ 450 MB | ≤ 650 MB |
| — of which textures | ≤ 180 MB | ≤ 260 MB | ≤ 380 MB |
| Per near cell, resident | ≤ 25 MB | ≤ 35 MB | ≤ 45 MB |
| In-flight threaded loads | ≤ 2 cells | ≤ 3 cells | ≤ 4 cells |
| Activation work per frame | ≤ 1 ms | ≤ 1.5 ms | ≤ 2 ms |
| Near ring | 3×3 cells | 3×3 cells | 3×3 (+ wider mid) |

Quality tiers (29 owns tier definitions) change ring sizes, proxy distances, texture mip bias, and clutter ranges —
never save format or quest logic. A cell exceeding its per-cell budget fails authoring QC (split it, share
dependencies, shrink textures) rather than silently raising the ceiling. Track resident bytes per cell from manifest
estimate vs `Performance` monitors on device; estimates drifting >20% from reality get fixed in manifest tooling.
Published mobile guidance ranges higher on some platforms `[Sourced]`; Eclipsia starts conservative because thermal
throttling and background-app memory pressure on Android punish optimism, and the POCO must not set the floor.

---

## Part C — Transitions and loading UX

### 12. One transition machine

All teleports run the same state machine — **claim → load → verify → move → release** `[Proposal]`:

1. **Claim** destination cells (near ring around target sanctuary/door/spawn) at top queue priority; lock input
   (buffer intents per 200 ms canon, discard stale ones on arrival — never execute a pre-teleport dash after landing);
   fade/loading UI per §12.2.
2. **Load** near scenes + activate collision/nav within frame budget; apply cell deltas and quest/NPC pinning.
3. **Verify** spawn point is inside loaded collision, on navmesh (or an authored safe fallback), not inside geometry,
   arrival safety holds (no auto-dialogue/ambush, 46 §8.5); if a cell failed to load, abort to the origin sanctuary
   with a plain-language message — never place Elyra and hope.
4. **Move** Elyra + camera together, snap camera (no swoop across unloaded world), `reset_physics_interpolation()` (40
   §4.8), then release the origin claim; old cells age out through normal hysteresis.
5. **Autosave** on arrival per §6.2 (fast travel and respawn), after state settles; only then unlock input.

#### 12.1 The four transition kinds

| Kind | Differences from the base machine |
|---|---|
| Fast travel | Origin rule per canon/D1; UX wrapper owned by 46 §8.2 (card, confirm only if higher danger/story-flagged, cancel during fade before claim, no cancel after claim); no cost/cooldown `[Canon: free]`; blocked in combat/boss/dialogue/cutscene with explained reason (46) |
| Death respawn | Destination = respawn sanctuary from ledger; HP/resource restored per 34/07 rules (not decided here); encounter reset per design owners; death during a transition resolves to exactly one respawn, never two |
| Chapter transition | Fast travel + quest/flag/world-state changes + chapter checkpoint write in one transaction (§5); if any leg fails, stay in the old chapter state — a half-advanced chapter is a soft-lock factory |
| Interior entry/exit | Small version: 43 owns class (in-place cutaway needs no load; scene interior uses this machine with preload-on-approach, exterior kept resident, door ID + both-side spawns, return spawn outside trigger). Saving inside reloads inside or at its door, never at a sanctuary by accident (43 §3/§10) |

Spamming fast travel, dying during a transition, or backgrounding mid-load must all resolve to exactly one consistent
state: input locked until the machine reaches `idle`, one transition at a time (new requests queue-or-reject
explicitly, never run concurrently), and a resumed app re-validates residency before unfreezing.

#### 12.2 Loading UX — no fake loading

- **Real progress only:** bar/indicator driven by threaded-load status aggregated over claimed cells + activation
  count. A bar that animates on a timer, stalls at 90%, or completes before verify is fake loading and is banned
  `[Proposal]`. If progress cannot be measured honestly, show an indeterminate indicator + destination name instead of
  inventing a percentage.
- **Fast path:** if the destination ring is already resident, fade only (≤600 ms `[Proposal, 46 §8.2]`); if total load
  is <800 ms, skip the loading screen entirely — do not pad to show art (46 §8.2, Genshin lesson §1.3).
- **Slow path:** destination name + region silhouette/route line (46 §8.2) + one lore/tip line (Elden Ring lesson
  §1.2). Tips must be true for the current chapter/state; a tip teaching a verb the player has not unlocked is a
  defect.
- **Masks:** shard-white fade is the default mask (white = sanctuary/Elyra `[Canon]` colour law); door interiors may
  use a short dark fade (43). A mask must cover the whole move step — one visible frame of unloaded void, T-pose
  Elyra, or camera inside geometry fails QC (§18).
- **Timeout:** a transition exceeding a generous ceiling `[Proposal: 30 s]` aborts to origin with a message and a log
  entry naming the stuck cell/path; an infinite loading screen is a soft-lock (§13).

### 13. Failure / soft-lock matrix

Every row: detection → player-visible behaviour → state guarantee. "Never" rows are QC gates (§18).

| Failure | Behaviour `[Proposal]` | Guarantee |
|---|---|---|
| Primary save corrupt (magic/checksum/parse) | Restore newest valid backup, tell player, quarantine corrupt file | Lose at most last autosave |
| All copies of a slot corrupt | Slot shows damaged; start fresh or leave untouched; game boots to title | Other slots/settings untouched |
| Future `schema_version` | Refuse slot, "update the game" | File byte-identical afterwards |
| Migration throws / invariant fails | Fall back to pre-migration backup, log fixture-worthy dump (dev) | No half-migrated state applied |
| Disk full / write error | "Couldn't save — storage full?", play continues, retry next trigger | No crash, no truncated primary |
| Power loss / kill mid-write | Temp or old primary survives; backups cover rename window | Never a partial primary |
| Kill mid-transition | Cold boot to slot select, autosave offered; position = last safe snapshot | No spawn in unloaded cell |
| Cell scene missing / `THREAD_LOAD_FAILED` | Transition aborts to origin sanctuary + message; traversal: proxy + invisible-safe collision fallback + log `[Verify fallback design]` | Never fall through world; save untouched |
| Spawn inside geometry / off navmesh | Authored fallback spawn; if none, origin sanctuary | Never place-and-hope |
| Destination sanctuary corrupted/disabled by story | Travel blocked with reason; respawn falls back to previous attuned (46 §8.3) | Travel point never silently removed |
| Quest target in unloaded/failed cell | Marker degrades to region level (46 §11.2); quest state unchanged | Streaming never fails a quest |
| Autosave trigger during combat/cutscene/transition | Deferred to next safe state; dirty flag persists | No reload into unrepeatable state |
| Fast-travel spam / double request | One transition runs; others rejected with feedback | Exactly one Elyra, one destination |
| Death during transition | Single respawn at ledger sanctuary; transition claim released | No double autosave/double reward |
| App backgrounded mid-load | On resume, re-validate residency, then finish or abort cleanly | Input never unlocks into void |
| Low-memory kill / warning | Evict LRU/proxies/mid ring; near collision + save state kept | No near-ring pop-out |
| Border oscillation | Hysteresis holds residency; transition counter flat | No load/unload thrash |
| Reward granted, crash before save | `reward_granted` in same snapshot; reload grants exactly once | No double/lost reward |
| Unknown/tombstoned IDs in save | Drop + log via alias registry (56 §4.3) | Load never fails on cut content |
| Interior save, interior content changed by patch | Reload at door spawn if interior spawn invalid | Never sanctuary-by-accident, never void |

### 14. Threading rules in GDScript

Engine facts `[Sourced]`: interacting with the active scene tree is **not** thread-safe; `call_deferred` hands work
back to the main thread; creating scene chunks off-tree is possible but loading/creating from multiple threads risks
shared cached resources being tweaked concurrently; rendering instancing is not thread-safe by default and the multi-
threaded render model has known bugs; container resize across threads needs a mutex; `WorkerThreadPool` tasks must all
be waited on or resources leak (40 §7.5).

Rules `[Proposal, extending 40 §7.5]`:

| Work | Where | Why |
|---|---|---|
| Cell/scene resource loading | `ResourceLoader` threaded | Engine-managed; poll from one manager |
| Save capture (dictionary copy) | Main thread, frame boundary | Consistent snapshot (§3) |
| Save serialize + checksum + file write | Worker thread *or* main thread if measured <1 ms `[Verify]` | Pure data in/out; result applied via deferred signal; never touch nodes |
| Migration chain | Main thread on load (behind loading UI) | Small, total, testable; threading it buys nothing |
| `instantiate/add_child/_ready`, physics/nav registration | Main thread, frame-budgeted (§10.2) | Scene tree is not thread-safe |
| Scatter/placement precompute, path precompute | `WorkerThreadPool`, packed data in/out | Pure-data work only; apply in budgeted slices |
| AI/combat/quest logic | Main thread, physics tick | Determinism (40 §4.9); ≤6 enemies needs no workers |
| Anything <~0.5 ms single-threaded | Main thread | Threading loses below this (40 §7.5); measure both ways |

Every worker task is waited on; every deferred result checks the request is still wanted (cell still claimed, slot
still current) before applying — a stale completion must not resurrect a released cell or overwrite a newer save. No
`Thread`/`Mutex` hand-rolled loader without a profile proving `ResourceLoader` + `WorkerThreadPool` insufficient;
hand-rolled threading is where agent-written code goes to crash nondeterministically.

---

## Part D — Scope, workflow, testing, gates

### 15. Chapter 1 scope vs full continent

Ch1 is a small Western slice at final scale (21 §11): Awakening Battlefield → Briarford → Millow road stub → ford/ruin
pockets → remnant boss arena, Aldenmere/Veywatch/South-gate sightlines gated diegetically. Streaming/save scope
follows content, not ambition:

| System | Ch1 `[Proposal]` | Full continent |
|---|---|---|
| Cells | Briarford + neighbours authored as real cells on the final grid (sanctuary near cell centre, 21 §11.2); boundary follows cell edges + readable geography, never an invisible slice wall | ~250–350 land cells, 5 regions, region layer per region |
| Rings | Near 3×3 + far proxies for landmarks; mid ring may be proxy-only until density demands dormant near scenes | Near/mid/far as §10.1, tier-scaled |
| Sanctuaries | Briarford attune/respawn; fast travel proven with a second attuned node if Ch1 geography includes one, else proven in a dev test pair and labelled as such | ~14–18, spacing per 21 §9.1 |
| Save | Schema v1 locked with ID registry; slots/autosave/checkpoint; goldens from v1 onward | Migration chain grows; goldens permanent |
| Interiors | 3 hero in-place interiors, shrine open, facades honest (43, BOUNDARIES); scene-interior machine only if a Ch1 space needs it | Dungeons/caves as scene interiors |
| Proof | Traversal soak over Ch1 extent + border oscillation + save drills (§17) on device | Soak route extended per region; worst-view list per 21 §10 |

Non-negotiable at Ch1 size: atomic writes, backups, migration goldens, hysteresis, activation budget, transition
machine. These are exactly the parts that cannot be retrofitted after players have saves. Deferrable: mid-ring
dormancy tuning, occlusion culling (profile first), LRU cache size, sub-thread A/B winner.

### 16. Workflow steps (ticket order)

1. **Lock inputs:** Elyra travel/dash speed (21 D-W1), camera view width (01/50), ID registry seed (56). Cell
   size/ring maths (§9–§10) cannot freeze before these.
2. **`SaveService` + schema v1** with headless tests (round-trip, corruption fuzz, atomic-write fault injection)
   before content depends on it. Independent review of the write protocol.
3. **Prototype on Briarford + 8 neighbours:** cell scenes, proxies, manifest, residency rings, debug overlay, one
   sanctuary fast-travel pair (dev pair if Ch1 has one node), save/load with deltas. Prove traversal at dash speed: no
   near-ring pop-in, no activation hitch over budget — on device, captured.
4. **Authoring pipeline:** cell template scene, manifest generator/validator (bounds, dependencies, budget estimate,
   ID uniqueness, sanctuary-not-on-corner), proxy generation step, occluder bake step. A cell failing validation does
   not enter the build (56 validation layers; 57 stage 5).
5. **Transition machine + loading UI** wired to 46 UX and 43 interiors; failure drills (§13 rows) as tests, not hopes.
6. **Scale region by region** (Chapter 1 area first): each region adds cells, sanctuaries, soak-route coverage, and
   golden fixtures if schema changed.
7. **Every schema change** ships migration + fixture in the same change; **every streaming change** ships traversal
   capture + device numbers. Makers do not self-QC proof claims (master directive); independent QC signs §18 gates.

### 17. Testing

Pipeline placement: 57 stages — unit/goldens in stage 6 (Autowork), playthrough route stage 7, pack smoke stage 8,
visual stage 9, device stage 11 (gated, Neonyne go per run). **Current state: autotest/playthrough NOT RUN in 3D**
(`main.tscn` is an empty Node3D stub); the 2D slice's checks do not transfer as proof, only as test-design heritage.
Count floors apply (57 §8): a save/streaming test suite that silently shrinks is a FAIL.

**Save (headless, automated):**
- Round-trip: capture → save → load → apply → capture again; dictionaries equal (float-cast rules explicit).
- Golden fixtures: every historical schema version loads, migrates, passes invariants, re-saves; diff reviewed, never
  auto-updated.
- Corruption fuzz: truncate at every length class, flip bytes, break checksum/magic/JSON, oversize file, wrong types,
  out-of-range values, unknown/tombstoned IDs → recovery path taken, no crash, quarantine file created.
- Fault injection at each atomic-write step (kill between temp write / backup rotation / rename / verify) → primary or
  a backup always loads; at most the newest autosave lost.
- Downgrade: future `schema_version` refused, file byte-identical afterwards.
- Disk-full / read-only `user://` simulated → error surfaced, game continues, retry succeeds.
- Quest/flag invariants: reward idempotency across save/load at every stage boundary; chapter gates reachable only in
  order; ledger seen/attuned/respawn consistency; D2 death-rollback behaviour whichever reading ships.
- Slot isolation: autosave/checkpoint writes never touch manual files (hash before/after).

**Streaming (device + capture):**
- Traversal soak: scripted route sprinting/dashing across cell borders, region borders, into/out of interiors, 20+
  minutes; log frame time (p95/p99, not average), activation ms, resident memory, load failures. No pop-in within near
  ring; no fall-through; no hitch over budget attributable to activation.
- Border oscillation: run back and forth on a cell edge — hysteresis prevents thrash (count residency transitions).
- Fast-travel loop: every sanctuary pair, repeated, including spam attempts and app background/resume mid-transition.
- Death in combat near a border → respawn at sanctuary, deltas intact, exactly one autosave.
- Load-failure drill: rename a cell scene in a dev build → transition aborts cleanly to origin, message shown, save
  untouched; traversal fallback holds.
- Leak cycle: load/unload the same ring 100×; resident memory and orphan-node count return to baseline.
- Thermal soak on the weakest available device; §11 budgets re-checked hot, not just cold (08 owns the gate).
- Save-while-streaming: autosave during cell activation and during fast travel → snapshot consistent, loadable, spawn
  valid.
- Loading-UX capture: fast path (fade only), slow path (real progress, destination named), timeout abort — no fake
  bar, no void frame.

### 18. QC gates — all NOT RUN

Report each line PASS / FAIL / NOT RUN with evidence (test output, device, build). No line passes on editor-only
evidence where device proof is named. Independent QC (58), not the maker, signs.

| Gate | Criterion | Status |
|---|---|---|
| SAV1 | Data-only JSON envelope; no `Resource` loaded from `user://`; settings separate `ConfigFile` | NOT RUN |
| SAV2 | Atomic protocol exact (temp same-dir → flush → readback → backup rotate → rename → verify); no in-place truncation anywhere (grep + fault injection) | NOT RUN |
| SAV3 | Corruption drill: primary damaged → backup restored, player informed, corrupt file quarantined | NOT RUN |
| SAV4 | All golden schema fixtures migrate + pass invariants; future-version save refused byte-identical | NOT RUN |
| SAV5 | Slots isolated; slot list from headers; checkpoint only at chapter start | NOT RUN |
| SAV6 | Stable IDs (56 grammar) + stage IDs; rewards idempotent across save/load; ledger consistent | NOT RUN |
| SAV7 | D1/D2 decisions recorded; shipped behaviour matches the decision, labelled until then | NOT RUN (BLOCKED on D1/D2) |
| STR1 | Manifest validates: IDs unique, bounds/dependencies correct, per-cell budget within tier, sanctuary not on cell corner | NOT RUN |
| STR2 | Threaded loading: `get` only on `THREAD_LOAD_LOADED`; duplicates guarded; failures handled, not crashed | NOT RUN |
| STR3 | Activation frame-budgeted; traversal soak: no over-budget hitch, no near-ring pop-in (device capture) | NOT RUN |
| STR4 | Hysteresis at borders; predictive queue keeps collision lead at dash speed (measured p95) | NOT RUN |
| STR5 | Fast travel / death / chapter / interior pass claim→load→verify→move→release incl. failure abort | NOT RUN |
| STR6 | LOD/HLOD swaps invisible at iso distance in capture; occlusion kept only where profiling wins; MultiMesh chunked per cell | NOT RUN |
| STR7 | Memory within §11 ceilings + BOUNDARIES worst-view caps on weakest device, hot; leak cycle to baseline | NOT RUN |
| STR8 | Deltas re-applied on activation; streaming timing cannot change quest/spawn outcomes | NOT RUN |
| STR9 | Loading UX honest: real progress or indeterminate, fast path unpadded, timeout aborts, no void frame | NOT RUN |

## Anti-patterns (ban list)

- Saving node paths, scene structure, or object references — first refactor breaks every save. IDs + deltas only.
- `ResourceSaver` save files: convenient until a shared/tampered save runs embedded script on load `[Sourced]`.
- Writing directly to the slot file; `WRITE` truncates before new data exists `[Sourced]`. Trusting `flush()` as
  durability; without `fsync` the backups are the durability story `[Sourced]`.
- Autosave overwriting the player's only manual slot, firing mid-cutscene/transition, or on every cell crossing.
- Migrating by editing the file in place; auto-updating goldens in the same change as the feature, unreviewed (self-
  QC).
- Calling `load_threaded_get` early and blocking the main thread you were trying to protect `[Sourced]`; polling
  status from many nodes instead of one manager.
- Budgeting threaded I/O but not instantiation/`_ready`/shader warm-up — the hitch just moves.
- One giant merged region mesh: kills frustum culling, streaming granularity, and memory budget at once. MultiMesh
  spanning the continent: no per-instance culling, one giant AABB.
- Fade-mode HLOD everywhere: transparency cost on a tile-based mobile GPU for swaps nobody can see. Occlusion culling
  enabled globally on faith.
- Enemies/quest NPCs despawned by distance while a quest needs them; markers pointing into unloaded cells.
- Fake loading: timer-driven bars, padded waits, 100% before verify. Infinite loading screen with no timeout/abort.
- Hand-rolled thread loader, scene-tree mutation from workers, unwaited `WorkerThreadPool` tasks, stale async
  completions applied without a still-wanted check.
- Testing saves only on fresh profiles and streaming only in the editor. Old saves and real phones are the product.
- Re-proposing excluded scope (cloud saves/accounts, multiplayer) as the fix for a local-save problem.

## Open decisions

| # | Decision | Owner / gate |
|---|---|---|
| D1 | Fast-travel origin: strict sanctuary→sanctuary `[Canon]` vs anywhere-safe→sanctuary (46 §8.1 proposal). Build supports both via `require_origin_sanctuary`; do not present (B) as canon | **Neonyne** |
| D2 | Death/app-kill rollback: checkpoint-rollback (40 §4.8 reading) vs progress-persists (§6.2). Interim build (B), labelled BLOCKED | Coordinator/Neonyne |
| D3 | Slot counts (3 manual + autosave + checkpoint) and periodic-autosave interval | Coordinator, playtest |
| D4 | Cell size freeze (64 m) after speed/camera lock (21 D-W1); near-ring size per tier | Lead + device proof |
| D5 | `use_sub_threads` on/off; save-write on worker vs main thread | Device A/B `[Verify]` |
| D6 | Traversal cell-load-failure fallback design (proxy + safe collision vs hard stop) | Lead + QC drill |
| D7 | Low-tier floor device + §11 budget confirmation hot | 29/08 owners, device gate |
| D8 | Rename-over-existing + application-paused notification + low-memory signal semantics in Blazium 0.9.149 Android | `[Verify]` spike |

## Checklist (per save/streaming ticket)

- [ ] Boundary checked: UX→46, placement→21, interiors→43, schemas/IDs→56, code craft→40; no second table copied here.
- [ ] Labels honest: `[Canon]`/`[Sourced]`/`[Proposal]`/`[Verify]` on every claim/budget; URLs verbatim.
- [ ] Schema change? Migration + golden fixture + invariant test in the same change; additive-only fields default, no
  bump.
- [ ] New ID? 56 grammar, registry entry, never reused; rename = alias/tombstone procedure.
- [ ] Write path still atomic; no new in-place truncation; slot isolation hash-checked.
- [ ] New autosave trigger? Safe-state + debounce + indicator honesty reviewed against §13 soft-locks.
- [ ] New cell/content? Manifest entry, budget estimate, sanctuary/landmark not on corner, proxy authored, deltas
  keyed by ID.
- [ ] Streaming change? Traversal capture + device numbers (p95 frame, activation ms, resident MB), border
  oscillation, leak cycle if residency logic touched.
- [ ] Transition change? All four kinds + failure abort + background/resume exercised; no fake progress; timeout set.
- [ ] Threading? Pure-data workers only, all tasks waited, stale-completion checks, scene tree main-thread only.
- [ ] Tests added with count floors intact (57); goldens not auto-updated; NOT RUN lines stated, never omitted.
- [ ] Independent QC assigned (maker ≠ QC); gates §18 updated with evidence or left NOT RUN.

## 19. Sources (verbatim URLs)

Engine / save / streaming practice:

- Godot background loading (threaded `ResourceLoader` request/status/get, blocking behaviour):
  https://docs.godotengine.org/en/4.4/tutorials/io/background_loading.html
- Godot `ResourceLoader` API (status enum, `use_sub_threads` main-thread warning, cache modes):
  https://docs.godotengine.org/en/4.0/classes/class_resourceloader.html
- Godot change scenes manually (add/hide/remove strategies):
  https://docs.godotengine.org/en/4.1/tutorials/scripting/change_scenes_manually.html
- Godot Using SceneTree (scene change stalls; loading screens manual via autoload + background loading):
  https://docs.godotengine.org/en/4.0/tutorials/scripting/scene_tree.html
- Godot thread-safe APIs (scene tree not thread-safe, `call_deferred`, container resize mutex, render thread model):
  https://docs.godotengine.org/en/4.3/tutorials/performance/thread_safe_apis.html
- Godot occlusion culling (setup, occluder baking, limits):
  https://docs.godotengine.org/en/4.1/tutorials/3d/occlusion_culling.html
- Godot visibility ranges / HLOD (bands, margins, fade):
  https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
- Save format comparison — JSON vs `ConfigFile` vs `Resource`, type loss, untrusted-resource warning:
  https://dev.to/saltmire/json-vs-configfile-vs-resource-in-godot-4-which-save-format-and-when-31a8
- Why not to save Resources to `user://` (embedded-script execution): https://hoodie-cat.dev/dont-save-resources/
- Crash-safe saves — atomic temp+rename, `.bak` recovery, schema migrations: https://dev.to/rileyfastdigital/crash-
  safe-saves-in-godot-4-atomic-writes-bak-recovery-and-schema-migrations-3je3
- Atomic rename failure modes and the missing-`fsync` limit: https://bzy375544.itch.io/godot4-save-settings-vault-
  lite/devlog/1790648/atomic-saving-in-godot-4-what-rename-absolute-actually-does-when-it-fails
- Open-world streaming practice — cell sizes, rings, predictive loading, platform memory budgets:
  https://www.slashskill.com/practical-open-world-streaming-approaches-for-all-platforms/
- Level-streaming engineering — residency states, predict-ahead, per-frame activation budget, determinism:
  https://skillmd.com/skills/j4flmao/level-streaming
- Open-world streaming tutorial — cell churn/spike tradeoff, hysteresis eviction, delta persistence:
  https://mightyprofessionalgaming.com/tutorials/world-streaming-from-scratch
- Godot 3D optimisation — auto mesh LOD vs visibility ranges, occlusion, clutter ranges:
  https://www.strayspark.studio/blog/godot-3d-optimization-guide-2026
- Import LODs and visibility-range swaps, `lod_bias`, threshold pixels: https://appliedmanifold.com/mesh/lod-godot/

Reference games (§1):

- CrossCode saving (autosave on map change/plot, death reloads autosave, manual slots):
  https://crosscode.fandom.com/wiki/Getting_Started
- CrossCode save format (JSON slots + `autoSlot`): https://breezy.oddte.ch/crosscode/wiki/Savegame
- Elden Ring Sites of Grace (rest/respawn/travel/enemy respawn): https://eldenring.fandom.com/wiki/Sites_of_grace
- Elden Ring loading-screen tips (fast travel/death screens):
  https://eldenring.wiki.fextralife.com/Loading+Screen+Tips
- Elden Ring network-test fast travel / Stake of Marika / ~3 s loads: https://www.destructoid.com/elden-ring-quality-
  of-life-upgrades-potential-to-be-the-best-from-software-game-yet/
- Genshin Impact loading screen (teleport/domain/cutscene triggers, destination emblem): https://genshin-
  impact.fandom.com/wiki/Loading_Screen
- Breath of the Wild shrines (activation = fast-travel gate, seen vs activated states): https://walk-
  through.games/best-exploration-tips-for-large-open-world-maps/
- Hollow Knight benches (save/heal/respawn/room reset; travel separate): https://game-checklists.com/hollow-
  knight/benches-checklist/

*All prose above is written for Eclipsia in this project's own wording; sources informed the engine facts, reference-
game behaviour, and starting budgets. Numbers marked `[Proposal]` are unvalidated until device proof replaces them;
gates in §18 are NOT RUN as of 2026-12-27 — HISTORICAL snapshot.*
