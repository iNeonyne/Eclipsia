# 56 — Content Authoring Tools & Data Design

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
> **Script-status truth:** `verify.sh` / `validate_content.py` / `autotest.gd` below are **proposals / not yet built** as named files — real entry points are `game/tools/run_blazium.sh` (incl. its `autotest` subcommand), `game/tools/proof_ladder.sh`, and `game/.autoworkconfig.json`.
>
> **Summary card (long file, >800 lines):** covers — 0. Decision question and verdict in one page; 1. Principles; 2. Reference approaches — take / adapt / reject; 3. Data format decision matrix; 4. Stable IDs, rename & migration policy; 5. Schema versioning; 6. Validation layers & error messages; 7. Referential integrity & canon-lock validators; 8. Generated vs authored; merge strategy; diff-ability; 9. Editor tooling scope discipline. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Boundary header (BOUNDARIES.md rule 3).**
> **Owns:** how agents safely create/edit game content *as data* —
> encounters, quests, dialogue, tuning rows, POIs, NPC routines,
> definitions — i.e. format choice per content type, schemas, stable
> IDs, schema versioning/migration, validation layers, referential
> integrity, canon-lock validators, generated-vs-authored discipline,
> merge-conflict strategy for parallel agents, editor-tooling scope,
> and the addon integration decision framework + verdicts for the four
> smoke-tested addons.
> **Does not own:** coding architecture/testing craft (**40** — this
> file links it, never restates it) · balance numbers/coherence
> (**48**) · writing/quest/dialogue *content* (**13**) · asset
> manifest/import (**41**) · save format (**20**) · enemy AI behaviour
> (**17**) · NPC routine *design* (**47**) · PoiDef/map semantics
> (**46**) · SkillDef/NodeDef design (**49**) · version-control policy
> (**37**) · combat rules (**07**), boss design (**18**), colour law
> itself (**30**). Where those files own a number or a meaning, this
> file owns only *where it is stored, how it is validated, and how an
> agent may change it without breaking three other agents' work*.
> **Supersedes:** nothing. It reconciles one tension between 40 §4.5
> (`.tres` definitions, JSON graphs, CSV bulk >~50 rows) and 48 §8
> (canonical tables, `.tres` generated): §3.3 below. If that
> reconciliation is rejected, 40+48 win and this file is edited.
>
> **Project lock [Canon]:** Eclipsia, Neonyne-directed dark-fantasy
> action RPG; agents-only development (Neonyne does not code, directs
> from mobile; coordinator + leads + parallel subagents, disjoint file
> ownership, one integrator); 3D isometric, mobile-only Android,
> Blazium 0.9.149 / GDScript, Blender, pixel textures, Chapter 1 first.
> No paid/signup/spend. MCP/network editor services off without
> security review + explicit Neonyne go. Excluded, never re-propose:
> localization, accessibility, marketing, monetization.
>
> **Labels [per 44]:** `[Sourced]` stated by a cited source ·
> `[Canon]` Neonyne/canon/master-directive truth · `[Proposal]`
> Eclipsia rule derived from sources, adopt then validate ·
> `[Verify]` confirm on installed Blazium 0.9.149 before treating as
> law. Gates report `PASS / FAIL / NOT RUN / BLOCKED`; NOT RUN is
> first-class, never omitted.

---

## 0. Decision question and verdict in one page

**Decision question (44 format):** In Eclipsia Ch1, built by rotating parallel agents with
no shared memory and one integrator, does *content-as-data with one authored source per
field, closed schemas, stable IDs, and a headless validator that fails with fixable
messages* vs *content in code/scenes/Inspector-only state* reduce broken references,
canon-lock violations, and merge collisions enough to pay for its tooling — and which of the
four smoke-tested addons, if any, earn integration now?

**Verdict [Proposal]:**

1. **Yes to data, no to a data empire.** Ch1 content is small (tens of entities per type,
   not thousands). The winning stack is boring: typed `Resource`/`.tres` for engine-shaped
   definitions, JSON for graphs/prose-shaped data (already the live dialogue/quest format),
   CSV only when a type crosses the bulk threshold (§3), one Python validator + Autowork
   data tests as the gate, generated registry index nobody hand-edits. No database, no
   custom graph editor, no new authoring language for Ch1.
2. **One authored source per field, ever.** The same fact (enemy HP, telegraph seconds,
   quest giver) is typed by a human/agent in exactly one file. Everything else is generated
   from it or refers to it by ID. Two hand-edited copies is the root defect this Playbook
   exists to prevent (48 §8.1 states it for numbers; this file generalises it to all
   content).
3. **Agents author text, not Inspector state.** Neonyne never opens the editor; agents work
   headless/CLI. Therefore the primary authoring surface is diffable text an agent can
   write, a reviewer can read, and a validator can check without launching the editor.
   Inspector niceties (`@export_range`, config warnings) are a secondary safety net, never
   the only place a rule lives (§9).
4. **Addon verdicts (§10):** ProtonScatter **ADOPT editor-only, bake and strip** · Dialogue
   Manager **DEFER** (keep existing JSON; revisit on a named trigger) · Godot State Charts
   **DEFER** (enum FSMs per 40 first) · Beehave **REJECT for Ch1** (dev pin + duplication of
   17's FSM substrate). Smoke PASS ≠ integration decision; each verdict has a ticket sketch
   and a reversal trigger.
5. **Canon locks become validators, not memory.** Telegraph ≥0.45 s, ≤6 enemies / ≤3
   telegraphs, boss 66/33, ult floor 1 HP, 200 ms buffer, shard forms, no gear, colour law
   [Canon] are each a machine check with a named owner (§7). A lock that lives only in a
   Playbook will be violated by a well-meaning agent at 3 a.m.
6. **Nothing here is proven yet.** Every gate in §13 is `NOT RUN` until the validator exists
   and is run against Ch1 data plus known-bad fixtures. This file is the design for that
   work, not evidence it happened.

**Current state (checked 2026-12-27, read-only) — HISTORICAL snapshot, re-verify before use:** project
`game/data/` holds JSON only — `dialogue_ch1_main.json` (15
sequences), `dialogue_sq_west_second_bowl.json`, `quests/sq_west_second_bowl.json`,
`dialogue_index.json`, `dialogue/triggers_ch1.json`, `dialogue/voice_knowledge_ch1.json`,
`portraits.json` — each already carrying `schema_version: 1`, `kind`, `chapter`,
`play_window`, `status`. No `addons/` directory is integrated. Reuse audit [Canon/context]:
keep versioned-JSON save + migration, dialogue/story JSON, Second Bowl quest, audio,
HUD/touch; adapt combat numbers; delete/rewrite 2D presentation. This Playbook is written so
that kept JSON is an asset, not a migration debt.

---

## 1. Principles

1. **Data is code that doesn't branch.** If a file contains logic (conditions, mutations,
   expressions), it is code and gets code review, code tests, and a code owner — whatever
   its extension. This principle decides two addon verdicts in §10.
2. **Closed by default.** Unknown fields, unknown enum values, and unknown IDs are errors,
   not warnings to ignore. `[Sourced]` JSON Schema's `additionalProperties` defaults to
   *allow*, so a typo'd field passes silently unless the schema is explicitly closed —
   exactly the failure an agent author produces (§14 sources).
3. **Fail at the cheapest layer that can know.** A typo should die in the validator in
   seconds, not in a playtest in days (§6 layers).
4. **Error messages are a user interface for agents.** Every failure names file, entity ID,
   field, expected, actual, and the fix (§6.3). "Invalid data" is a validator bug.
5. **IDs are forever; names are display.** Renaming display text is free; renaming an ID is
   a migration (§4).
6. **Generated files are never hand-edited, authored files are never regenerated.** The
   header of every generated file says so, with the command that rebuilds it (§8).
7. **Parallelism is a data-layout property.** If two agents must edit the same file to do
   independent work, the layout is wrong (§8.3).
8. **Build tooling only against proven pain.** Each rung of editor tooling needs evidence
   the rung below hurts (§9). Tooling built speculatively becomes the thing agents must
   maintain instead of the game.
9. **Runtime is the last validator, not the first.** The shipped game tolerates bad/missing
   content gracefully (20: unknown IDs ignored+logged, never black-screen); the *pipeline*
   is where bad content is rejected. Conflating the two gives either a fragile game or a lax
   pipeline.

---

## 2. Reference approaches — take / adapt / reject

Per 44: ≥3 reference approaches, each with what Eclipsia takes, adapts, and rejects. None is
copied wholesale; Eclipsia's authors are agents, which inverts several human-team
assumptions.

### 2.1 Factorio prototype data stage [Sourced]

`[Sourced]` Factorio defines every item/recipe/entity as inert prototype data in a dedicated
data stage before the simulation starts; the engine validates the prototype table at load,
missing properties default or error, extra properties are ignored, and migrations handle
prototype changes between versions.
- **Take:** the *stage separation* — content definitions are inert, validated as a whole set
  before any of it runs; validation is a load-time gate over the complete registry, not
  per-file spot checks. Eclipsia's validator (§6) is our data stage.
- **Adapt:** Factorio prototypes are Lua *code* that can compute. Eclipsia definitions must
  be inert data (Principle 1): derived values are computed by one named system (48's
  curves), never by expressions inside a definition file.
- **Reject:** extra-properties-ignored. For human modders that is forgiving; for agent
  authors it hides typos. Eclipsia is closed (Principle 2). Also reject the multi-phase
  override chain (`data` → `data-updates` → `data-final-fixes`): override layers are
  merge-conflict and "which file won?" machines. One source (§0.2).

### 2.2 Hades / Supergiant Lua data tables [Sourced]

`[Sourced]` Hades story events live in Lua data files (e.g. `npcdata.lua`) in a script-like
format; conversations carry entry requirements and priority, chance picks among eligible
ones, and the script grew to ~300,000 words / 21,000+ voiced lines — by its writer's account
partly "out of control."
- **Take:** eligibility + priority as *data fields* on dialogue/ encounter entries
  (requirements, priority tier, once-only flag), evaluated by one selector system. Eclipsia
  barks/ambient lines and encounter variants should use this shape rather than bespoke
  trigger code per NPC (design in 13/47; storage shape here).
- **Adapt:** requirements are a closed, enumerated predicate set (`flag_set`,
  `quest_stage_at_least`, `chapter_is`, …) validated against known flags/quests — not
  arbitrary script expressions.
- **Reject:** scale-by-volume as a strategy and free-form script in data files. Ch1 is
  text-only, small cast, speaking-ledger-bound [Canon context]; volume without a validator
  is how the ledger breaks. Also reject shipping readable logic as the authoring format: our
  authors are agents, diffs must stay reviewable.

### 2.3 Ink / Yarn Spinner plain-text narrative [Sourced]

`[Sourced]` Both author branching dialogue as plain text in git — Ink denser/prose-first
(knots, diverts, variables), Yarn screenplay-like (nodes, speaker lines, `<<commands>>`) —
with choices, conditions, and state in the script.
- **Take:** the lesson that *prose-shaped content wants a prose-shaped format*. JSON-escaped
  dialogue is the worst of both worlds for a writer agent: hard to read in diff, easy to
  break with a stray quote. This is the strongest argument for Dialogue Manager's
  `.dialogue` format — and §10 still defers it, because Ch1 dialogue already exists, works,
  and is ledger-validated as JSON; the format argument wins at the *next* chapter boundary,
  not mid-Ch1.
- **Adapt:** if/when a text dialogue format is adopted, conditions/ mutations are restricted
  to the closed predicate/effect vocabulary (§2.2), so the validator can still check every
  flag/quest/NPC reference. A dialogue file that can call arbitrary game code is
  unvalidatable by construction.
- **Reject:** adopting Ink/Yarn themselves for Ch1: new runtime, new dependency, migration
  of working content, zero Ch1 player benefit. Reject also any format whose compiled output
  is the only reviewable artefact.

### 2.4 Unity scene/prefab YAML merge pain — the failure case [Sourced]

`[Sourced]` Unity scenes/prefabs are YAML graphs keyed by numeric fileIDs; line-based git
merge "can produce a file that is syntactically valid but semantically broken, or silently
drop changes," which is why Unity ships a structure-aware Smart Merge and recommends
splitting scenes, prefab-first authoring, and pushing gameplay values out of scenes into
data assets.
- **This is our failure case.** Godot `.tscn`/`.tres` are also text graphs with internal IDs
  and `ext_resource` references. Two agents editing one scene, or one agent hand-merging a
  `.tscn`, can produce a file that parses and is wrong — broken references discovered at
  runtime, if at all. `[Verify]` Blazium has no Smart-Merge equivalent assumed; treat
  `.tscn` as single-owner, never hand-merged (§8.3).
- **Take:** thin scenes, content in data files, one owner per scene file per ticket; the
  merge strategy is *avoidance by layout*, not smarter merging.
- **Reject:** file locking as the primary mechanism (serialises the studio; 39 owns parallel
  method, this file makes layout parallel- safe instead) and any "just resolve the conflict
  markers in the .tscn" instruction to an agent.

### 2.5 Godot-native Resources vs JSON vs CSV [Sourced]

`[Sourced]` Godot docs: custom Resources give typed fields, methods, setters, signals,
sub-Resources, Inspector editing, and version-control-friendly `.tres` text (binary `.res`
on export); `.tres` stores its script path, so moving scripts breaks resources. JSON/CSV
import as Dictionary/FileAccess data the project must parse itself. ResourceUIDs keep
references intact across renames/moves.
- **Take:** Resources for engine-shaped, typed, cross-referenced definitions; JSON for
  graphs/prose/external-tool shapes; CSV for bulk same-shape rows. Full matrix in §3.
- **Adapt:** Inspector editing is *not* our authoring path (§0.3), so Resources must also be
  pleasant to author as raw `.tres` text: flat fields, stable property order, no deep
  sub-Resource webs (§3.2 rules). A definition only editable via Inspector is a definition
  agents will corrupt.
- **Reject:** SQLite/embedded DB for Ch1 (thousands-of-records problem we do not have;
  binary diffs; new dependency), binary `.res` in the repo (unreviewable), and storing Node
  references in Resources (40 §2.5: store IDs).

---

## 3. Data format decision matrix

### 3.1 Matrix [Proposal, reconciling 40 §4.5 + 48 §8]

| Content type | Authored source | Why | Owner of meaning |
|---|---|---|---|
| Enemy / attack / encounter definitions | `.tres` (typed Resource), one file per entity | Engine types (Vector3, Color), typed fields, loadable by registry | 07/17/18; numbers 48 |
| Shard form / skill / ultimate definitions | `.tres`, one per form/skill | Same; canon shape validated (§7) | 49; numbers 48 |
| Sanctuary / region-cell / POI definitions | `.tres`, one per POI/cell | Spatial fields, scene refs by ID/path | 46/20/21 |
| NPC definition (identity, home, routine table ref) | `.tres` identity + JSON routine schedule | Identity is engine-shaped; schedule is a table/graph | 47 |
| NPC routine schedule (time → place → activity) | JSON, one file per NPC | Rows agents diff; validated vs POI IDs | 47 |
| Quest definition (stages, objectives, gates) | JSON, one file per quest | Graph-shaped; already live format (Second Bowl) | 13 |
| Dialogue sequences/lines/choices | JSON, one file per quest/chapter pack | Already live, ledger-validated; see §10 defer | 13 |
| Barks / ambient line pools | JSON, one file per speaker/area | Eligibility+priority fields (§2.2) | 13/47 |
| Tuning/balance bulk rows (>~50 same-shape) | CSV canonical → generated `.tres`/JSON | Spreadsheet-shaped; 48 governance | 48 |
| Tuning rows ≤~50 (all of Ch1 expected) | In the entity's `.tres`/JSON | One source; no premature table split | 48 |
| Item/reward definitions | JSON or `.tres` — **no equipment type exists** [Canon: no gear] | Closed type enum (§7) | 19/13 |
| Flag / state-key registry | JSON registry, append-only | Every condition references a declared flag | 13/20 |
| Asset manifest | JSON (41 owns) | — | 41 |
| Save data | Versioned JSON (20 owns; not content authoring) | — | 20 |
| Generated registry index (id → path/kind) | Generated JSON, never hand-edited | Kills the #1 merge-conflict file | 56 |
| Scatter placement | Baked MultiMesh in scene (§10) | Editor tool output, not runtime data | 26/45/06 |

### 3.2 `.tres` authoring rules [Proposal]

- Flat scalar/enum/StringName-ID fields preferred; sub-Resources only for genuinely nested
  value objects (e.g. one attack's hit window), max depth 2. Deep webs diff badly and merge
  worse (§2.4).
- Cross-references by stable ID (`enemy_id`, `poi_id`), resolved via registry — never by
  embedding another definition, never cyclic (40 §4.5). Scene references by path+UID where
  the engine needs a PackedScene; content references by ID where the *game* needs a thing.
  Do not mix the two in one field.
- Every definition class: `id: StringName`, `schema_version: int`, `validate() ->
  Array[String]` (40 §4.5) returning §6.3-format messages; definition immutable at runtime
  (40 §2.5 shared-Resource rule — mutate a copy or Node state, never the template).
- Property order in file = declaration order in class; renaming a property is a schema
  migration (§5), because `[Sourced]` a renamed exported property silently drops the old
  value on load in tested Godot behaviour — the validator must compare stored keys vs class
  properties and fail on unknown keys. `[Verify]` on Blazium.
- Script path stability: definition scripts live in one folder and do not move without a
  migration ticket (`.tres` stores script path [Sourced]; ResourceUID may save us
  `[Verify]`, do not rely on it silently).

### 3.3 The 40↔48 reconciliation [Proposal]

40 says definitions are `.tres`, bulk balance CSV→generated `.tres`. 48 says canonical
tables, `.tres` generated. Both are honoured by **one authored source per field + an atomic
flip**:

- While a type has ≤~50 entities (Ch1: everything), the entity file (`.tres`/JSON) is
  canonical for *all* its fields, numbers included. 48 governs the numbers' coherence; 56
  governs their storage.
- When a type crosses bulk threshold *or* tuning workflow proves it needs spreadsheet-shaped
  editing (evidence, §9), one migration ticket flips that type: CSV becomes canonical for
  the numeric fields, entity files become generated for those fields, validator + golden
  tests (48 §8.4) updated in the same change. Before the flip, no CSV copy exists; after it,
  no hand-edited numeric field exists in entity files. The forbidden state is both existing.
- Structural/graph fields (stage order, eligibility, references) never move to CSV; CSV is
  for flat same-shape numeric rows only. A CSV cell containing a list/graph is a smell —
  that type was not bulk-flat.

### 3.4 JSON authoring rules [Proposal]

- Canonical formatting, enforced by formatter/validator `--check`: UTF-8, LF, 2-space
  indent, keys sorted *except* where order is semantic in arrays (arrays never sorted),
  trailing newline, floats with fixed precision where they are tuning values. Unformatted
  JSON diffs are unreviewable JSON diffs.
- Every file: `schema_version`, `kind`, `id` (or contained entity IDs), `status`
  (`candidate`/`final` — status is data, per existing Ch1 files). Unknown top-level keys
  fail (closed schema).
- No comments in JSON (it has none); rationale lives in the ticket / changelog, or a sibling
  `.md` only if it will be maintained. `"_comment"` fields are banned — they rot and
  validators must special-case them.
- Export inclusion: `[Sourced]` non-resource files need export filter entries to ship in the
  PCK, and CSV imports as translation by default. `[Verify]` exact Blazium behaviour for
  `.json`/`.csv` in export preset; the pack-smoke gate (§13) must load every registered data
  file from the packed build, because "works in editor, missing in APK" is the classic
  silent failure.

### 3.5 CSV rules (when §3.3 flip happens) [Proposal]

One row per entity, one column per field, unit in header (`telegraph_s`, `dmg_per_hit` — 48
§8.7), sorted by ID, LF, no quoted multiline cells, no trailing spaces, header row frozen by
schema. Generated outputs checked in *and* drift-checked (§8.2) so reviewers see numeric
consequences in the diff.


---

## 4. Stable IDs, rename & migration policy

### 4.1 ID grammar [Proposal]

- Format: `<kind>_<scope>_<name>` snake_case ASCII, e.g. `quest_ch1_second_bowl` (existing
  live ID `sq_west_second_bowl` is grandfathered — stability beats grammar),
  `enemy_west_banner_hound`, `poi_briarford_plaza`, `npc_briarford_alba`, `dlg_ch1_wake`,
  `enc_west_ford_ambush`, `flag_ch1_met_alba`.
- Regex: `^[a-z][a-z0-9]*(_[a-z0-9]+)+$`, max ~48 chars. No chapter number in IDs that must
  survive chapters (flags/quests that retire at chapter close [Canon context: `play_window`]
  may carry it; NPC/POI/enemy IDs must not — Briarford exists after Ch1).
- IDs are meaningless-by-design beyond kind/scope: no stats, no difficulty, no display name
  baked in (`enemy_strong_hound_v2` is banned; strength is a field, version is git).
- Uniqueness is global per kind, enforced by registry validation; duplicate ID = hard FAIL,
  both files named.
- File name = ID + extension for one-file-per-entity types. File path is *not* identity
  (moves are allowed, §4.3); ID inside the file is identity and must match the filename stem
  or validator fails — this catches copy-paste-a-file-and-forget-the-ID, the most common
  agent authoring error.

### 4.2 Rename policy [Proposal]

| Rename | Cost | Procedure |
|---|---|---|
| Display name / prose | Free | Edit text fields only |
| File move/rename (ID unchanged) | Cheap | Move file (+`.uid` sidecars), regenerate index, validator + pack smoke |
| ID rename before any save/content references it | Cheap | Rename everywhere in one ticket; grep old ID = 0 hits |
| ID rename after references exist (quests, flags, saves) | **Migration** | §4.3; needs integrator + owner sign-off |
| ID reuse for a different thing | **Banned forever** | Tombstone instead (§4.3) |

### 4.3 Migration & tombstones [Proposal]

- Renamed/retired IDs go in an append-only alias/tombstone registry: `old_id → new_id`
  (alias) or `old_id → null, retired_in, reason` (tombstone). Save loading (20) and content
  references resolve through aliases; validator fails on *new* references to tombstoned IDs
  and warns on alias use in authored content (aliases are for old saves, not new authoring).
- Deprecated entities are marked `status: deprecated`, not deleted, while any save or
  content may reference them (48 §8.6). Deletion is a separate ticket proving zero
  references + save-migration handling.
- ResourceUID `[Sourced]` keeps engine references intact across file moves; it does **not**
  replace content IDs (UIDs are opaque, engine-scoped, and meaningless in a quest file or
  save). Both exist; each does its own job. `[Verify]` UID behaviour on Blazium headless
  import (duplicate UID detection, `.uid` sidecar handling when agents move files via
  shell).

---

## 5. Schema versioning

- Every content file/kind carries integer `schema_version` (existing Ch1 JSON already does
  [observed]). One version per *kind*, bumped only on breaking change: field
  removed/renamed, type changed, enum value removed, semantics changed. Additive optional
  field with a sane default = no bump, but schema + validator updated in the same ticket.
- Schemas live beside the data they govern (`data/schemas/<kind>.schema.json` for JSON
  kinds; definition class + `validate()` for `.tres` kinds) and are version-controlled with
  the same ownership as the data. A schema change without a data migration (or proof none is
  needed) fails review.
- Migration scripts: idempotent, deterministic, run headless,
  `tools/migrate_<kind>_v<N>_to_v<N+1>.py` (uv/ruff per studio tools [Canon context]), with
  before/after fixtures in tests. Running a migration twice = no diff. Migrations never run
  at game runtime for content (runtime migrates *saves*, 20 owns that).
- Validator accepts exactly the current version per kind (plus explicitly listed legacy
  versions during a migration window). "Accept anything and guess" is how silent data loss
  ships.
- Enum discipline: persisted/content enums are string values in JSON/CSV and explicit-valued
  or StringName in GDScript (40 §2.7); reordering must never change meaning. Adding an enum
  value is additive; removing/renaming is breaking + migration + grep proof.

---

## 6. Validation layers & error messages

### 6.1 Layers [Proposal]

| Layer | Runs where | Catches | Must not be the only place |
|---|---|---|---|
| L0 Author-time | Agent's own check before submitting: formatter + `validate_content.py --only <files>` | Syntax, formatting, closed-schema, ID grammar | Anything cross-file |
| L1 Import/editor | Headless import; `_get_configuration_warnings()`; `@export_range`/enum hints (40 §2.6) | Broken `ext_resource`, missing exports, out-of-range in Inspector | Canon locks, references |
| L2 Local CI (the gate) | `tools/verify.sh` stage (40 §6): full validator + Autowork data tests + reference audit + count floors | Schema, references, canon locks, duplicates, generated drift, known-bad fixtures still fail | Feel/balance quality |
| L3 Pack/export | `--export-pack` smoke loads every registered data file from PCK (40 P5) | Export-filter omissions, `.res` conversion surprises | — |
| L4 Runtime | Game boot in debug/autotest: registry loads, asserts in debug, graceful fallback in release (20) | Last-resort corruption | Authoring errors (too late) |
| L5 Playtest/QC | Human/agent playtest, independent QC (27) | Readability, pacing, "valid but wrong" | Anything a machine can check |

Local verify is the real CI (40: GitHub is milestone mirror only, pushes need Neonyne
approval [Canon]). Lefthook may run L0/L2-fast on commit; it never replaces the integrator's
full verify.

### 6.2 Validator contract [Proposal]

One entry point, e.g. `tools/validate_content.py` (Python, uv, ruff-clean; gdtoolkit/gdlint
cover GDScript, shellcheck covers shell wrappers [Canon context tools]):

- Inputs: whole `data/` tree + definition `.tres` set + schemas + alias/tombstone registry +
  asset manifest (read-only, 41) + scene/POI registry. Whole-set validation, Factorio-stage
  style (§2.1) — cross-references cannot be checked file-by-file.
- Collect **all** errors, sort by (file, ID, field), print counts per check with floors
  (`entities_checked >= N` — a validator that checked nothing passes nothing; 40 count-floor
  rule).
- Exit non-zero on any FAIL; warnings listed separately and counted; warning count growth
  needs review note (40 `@warning_ignore` discipline applied to data).
- `--check` mode for generated files (drift = FAIL, §8.2); `--fix` only for pure formatting
  (JSON canonicalisation), never for semantics. An auto-fixer that guesses intent hides
  defects.
- Known-bad fixtures: a `tests/fixtures/content_bad/` set, one file per rule, asserted to
  FAIL with the expected error code (41 §8 pattern). A validator never proven to fail is
  assumed broken.
- Deterministic output: sorted, no timestamps, no absolute paths — diffable in review and
  stable for golden comparison.

### 6.3 Error message format [Proposal]

Every error is one block an agent can act on without asking anyone:

```text
FAIL E_TELEGRAPH_FLOOR data/definitions/enemies/enemy_west_banner_hound.tres
  id=enemy_west_banner_hound field=attacks[1].telegraph_s
  expected: >= 0.45 (canon lock, BOUNDARIES/07)
  actual:   0.30
  fix: raise telegraph_s to >= 0.45, or change attack kind if this
       is not a telegraphed strike (owner: 07 combat)
```

Rules: stable error code (`E_*`, catalogued in validator source) · file + entity ID + field
path · expected vs actual · fix hint naming the owning Playbook when the fix is a design
decision, not a typo · no stack traces for content errors (stack trace = validator bug,
reported as such). Codes are never reused for a different rule.

### 6.4 What validation cannot do

It cannot tell a boring encounter from a good one, a flat line from a moving one, or a fair
death from an unfair one (48/13/27 own those judgements). Valid ≠ final; `status: candidate`
remains until independent QC (makers never self-QC [Canon]).

---

## 7. Referential integrity & canon-lock validators

### 7.1 Reference graph [Proposal]

Every cross-reference is an ID field with a declared target kind in the schema (`ref: npc`,
`ref: poi`, …). Validator builds the full graph and checks:

- **Existence:** quest → giver NPC, objective POI, reward item, dialogue sequence; dialogue
  → speaker NPC, flag reads/writes, quest stage refs; encounter → enemy IDs, arena POI,
  sanctuary; NPC routine → POI IDs, activity enum; POI → scene path, sanctuary ID; skill →
  form ID; enemy → attack IDs, loot/reward IDs.
- **Kind correctness:** an ID that exists but is the wrong kind (`poi_` where `npc_`
  expected) fails — existence alone is not integrity.
- **Reachability:** every quest stage reachable from start, every dialogue sequence
  reachable from a trigger/entry or explicitly `entry: manual`, no orphan objectives, no
  dialogue choice leading nowhere, terminal stages marked terminal. Unreachable content is
  either dead weight or a broken gate; both fail until explained.
- **Cycles:** quest prerequisite graph acyclic; dialogue jump graph may cycle only through a
  declared loop/choice node; definition references acyclic (40 §4.5).
- **Flag discipline:** every flag read/written is declared in the flag registry with owner +
  chapter window; writing a flag owned by another system, or reading a `play_window: ch1`
  flag from Ch2 content, fails (existing Ch1 quarantine rule, generalised).
- **Speaking ledger:** dialogue speakers ⊆ ledger for the chapter window (existing Ch1 data
  rule); a new speaker is a 13 decision plus a ledger edit, never a side effect of adding a
  line.
- **Scene/asset refs:** POI/encounter scene paths exist; portrait/ asset IDs exist in 41's
  manifest. Validator reads the manifest; it does not redefine it.

### 7.2 Canon-lock validators [Canon locks; Proposal encoding]

| Lock [Canon] | Data encoding | Validator check | Owner of meaning |
|---|---|---|---|
| Telegraph ≥0.45 s | `attack.telegraph_s` | Every telegraphed attack `>= 0.45`; non-telegraphed kinds enumerated, not assumed | 07 |
| ≤6 enemies, ≤3 telegraphs | Encounter wave composition + attack concurrency class | Wave size ≤6; simultaneous-telegraph budget ≤3 by construction (token count field, 17) | 07/17 |
| Boss phases 66/33 | `boss.phase_thresholds_pct` | Exactly `[66, 33]` descending, present on boss kind, absent elsewhere | 18 |
| Ultimate damages Elyra, floor 1 HP | Form/ultimate definition fields | Self-damage present, `hp_floor == 1`, no field can set floor 0 / lethal | 48/49 |
| Shards assemble forms; 3 skills + ultimate per form | Form definition skill list | Exactly 3 skills + 1 ultimate per form; forms = Dual Blades/Sword/Scythe; no solid-weapon item type | 49/07 |
| Input buffer 200 ms | Single config value, not per-content | Exactly one definition site; content files may not carry their own buffer field (closed schema catches it) | 25/canon |
| No conventional gear | Closed item-type enum | No `equipment`/`weapon`/`armour` type exists to author | 19 |
| Colour law: white crystal = Elyra/sanctuary only; purple = corruption + Elyra scarf; corruption never in Briarford plaza | `palette_role` enum + `zone_id` + `corruption: bool` on POI/encounter/prop-placement data | `palette_role=white_crystal` only on Elyra/sanctuary entities; `purple` only corruption/scarf roles; `corruption=true` forbidden when `zone_id=poi_briarford_plaza` (and plaza-descendant zones) | 30 |
| Sanctuary = save/fast-travel boundary | POI kind enum | Fast-travel targets ⊆ sanctuary POIs; no content field invents another save point | 20/46 |
| Chapter window quarantine | `play_window` on quest/dialogue/flag | Ch1 content references no Ch2+ speakers/flags; retired-window content unreachable from later windows | 13 |

Encoding rule: a lock is validated on the *field that causes the behaviour*, not on a
comment or a naming convention. If behaviour can be produced without the field (e.g.
telegraph timing hidden in animation length — banned by 40 §4.4), the validator cannot see
it and the design is sent back.

---

## 8. Generated vs authored; merge strategy; diff-ability

### 8.1 Generated files [Proposal]

Generated: registry index, CSV→`.tres` outputs (post-flip), manifest-derived lists, dialogue
index counts. Every generated file header: `GENERATED by <command> from <sources> — DO NOT
EDIT`. Generated files are checked in (reviewers see consequences; pack build needs no
generator) **and** drift-checked in verify (regenerate to temp, diff, FAIL on difference).
Generator must be deterministic: sorted keys/rows, fixed float formatting, no
timestamps/hostnames/random IDs. Non-deterministic generation is a merge-conflict generator.

### 8.2 Authored files

Never regenerated, never reformatted by a tool that reorders semantic content. Formatter may
canonicalise whitespace/key order (§3.4) only, and that change lands alone, never mixed with
content edits, so review diffs stay honest.

### 8.3 Merge-conflict strategy for parallel agents [Proposal]

Layout is the strategy (§2.4); merging is the failure mode:

1. **One file per entity** for quests, dialogue packs, NPCs, encounters, definitions. Two
   agents adding two quests touch two new files + zero shared files (registry is generated,
   §8.1).
2. **Tables (post-flip CSV):** sorted by ID, one row per line; agents editing different rows
   merge cleanly; same-row edits are a coordination failure the integrator resolves by
   ticket intent, never by picking a side silently.
3. **Scenes `.tscn`:** single owner per ticket, never hand-merged, never edited by two
   agents in one cycle. Content that changes often lives in data files the scene references
   by ID, so scene edits stay rare (thin-scene rule, §2.4).
4. **Shared registries** (flags, aliases, ledger): append-only, one entry per line, sorted
   insertion; appends merge, edits to existing entries need owner sign-off.
5. **Disjoint ownership is declared in the ticket** (39 method): files owned, files
   read-only, generated files expected to change. Integrator rejects a submission touching
   undeclared shared files.
6. Conflict resolution rule: if a data file conflicts, re-apply the *intent* onto the newer
   base and re-run validator; never accept a textual merge of `.tscn`/`.tres` graph
   internals without headless load + reference audit proving it (§2.4 failure case).

### 8.4 Diff/review-ability checklist

Reviewer can answer from the diff alone: what entity changed, which fields, old→new values,
which references were added/removed, whether generated consequences match, and whether
status changed (candidate→final needs QC evidence, not just a field flip). If a diff needs
the editor open to understand, the format/layout failed this Playbook.


---

## 9. Editor tooling scope discipline

`[Sourced]` Godot editor extension points: `@tool` scripts run in the editor (and headless
import), `EditorPlugin` adds docks/ inspector plugins/gizmos,
`EditorInspectorPlugin`+`EditorProperty` customise property editing. `[Proposal]` in an
agents-only, headless-first studio these are *cost centres with crash and scene-mutation
risk* (40 §2.6), justified only by proven pain:

| Rung | Tooling | Build when (evidence) | Risk |
|---|---|---|---|
| 0 | Schemas + CLI validator + formatter (§6) | Now — Ch1 content exists | Low |
| 1 | `@export_range`/enum/group hints, `_get_configuration_warnings()` | With each definition class (cheap, declarative) | Low |
| 2 | Read-only editor dock/report: validation results, reference graph, orphan list | Agents repeatedly need graph answers the CLI report doesn't give | Medium: `@tool` code in editor |
| 3 | Custom inspector widgets for a specific field type | A field is repeatedly authored wrong *despite* validator messages naming the fix | Medium-high |
| 4 | Custom graph editor (quest/dialogue/state) | Content volume + error rate prove text authoring is the bottleneck, with numbers | High: a second authoring surface to keep in sync |

Rules: no rung skipped without the evidence row filled in the ticket · editor tooling never
writes content files except through the same validated save path CLI uses · `@tool` code
guarded by `Engine.is_editor_hint()`, no file writes/scene mutation on open/ import (40
§2.6) · any plugin must survive headless import with the plugin disabled (exported game
never depends on editor code) · MCP/network editor services remain off [Canon] — an editor
tool that needs a network service is a security review + Neonyne go, not a tooling ticket.

Custom Resource inspectors specifically: the default Inspector plus good hints covers Ch1. A
custom inspector that only *looks* nicer for a human who never opens the editor (Neonyne
directs from mobile; agents author text) is pure cost. Revisit only if a human content
author joins the loop.

---

## 10. Addon integration framework + verdicts

Context [given]: four addons smoke-tested PASS, not integrated — Dialogue Manager 4.3.0,
Godot State Charts 0.22.5, ProtonScatter 4.2.0, Beehave 2.9.4-dev; all MIT, pure GDScript,
autoloads manual, integration decision pending. Smoke PASS proves "loads and runs a demo on
Blazium 0.9.149"; it proves nothing about fit, cost, or exit. `[Verify]` each pinned
version's exact licence file, plugin surface, and autoload requirements at integration time
— versions above are the smoke record, not a re-verification.

### 10.1 Decision framework [Proposal]

Score each addon in its integration ticket; any **red** is a veto until answered:

| Criterion | Question |
|---|---|
| Need | What Ch1 content cannot be authored/shipped without it? (Named entities, not vibes) |
| Duplication | Does it duplicate a kept system (JSON dialogue, 40 FSMs, 17 AI) creating two sources of truth? |
| Data shape | Is its authored format diffable text agents can validate (§6), or scene-graph/Inspector state? |
| Logic-in-data | Can content files call arbitrary code / mutate state outside closed vocabulary? (Principle 1) |
| Runtime cost | Autoloads, per-frame ticking, node count on mobile budget (29/41) |
| Pin health | Released version vs dev branch; upstream cadence; Blazium (fork) compatibility beyond smoke |
| Strip/exit | Can demos/examples be removed, plugin disabled, content migrated out? What breaks on removal? |
| Ownership | Who maintains the integration when upstream moves? (Named role, not "studio") |

Integration ticket sketch (template for any ADOPT): pin exact version + source hash · copy
only `addons/<name>/` runtime+editor files, strip demos/examples/tests/C# · licence file
kept, provenance logged (41 pattern) · autoloads added manually and listed in ticket (new
autoload = architecture change, 40 §1.10) · plugin enabled state recorded in `project.godot`
diff · validator extended for its content format · known-bad fixture · headless import +
Autowork + pack smoke PASS with counts · removal rehearsal: disable plugin, game still boots
or failure is documented and accepted.

### 10.2 Dialogue Manager 4.3.0 — **DEFER** [Proposal]

`[Sourced]` Plain-text `.dialogue` files: speaker lines, responses, titles/jumps, conditions
and mutations that read/write game state, compiled to a DialogueResource; `DialogueManager`
autoload serves lines; custom balloon UI is the project's job.
- **For:** prose-shaped authoring (§2.3), branching ergonomics, mature addon, text diffs.
- **Against now:** Ch1 dialogue/quest JSON already exists, is ledger/quarantine-shaped, and
  is in the reuse-keep set [Canon context]; adopting = migrating working content + new
  autoload + balloon integration mid-Ch1 for zero player-visible gain. Conditions/mutations
  are logic-in-data: unrestricted, they bypass flag-registry and reference validation (§7.1)
  — the exact checks Ch1 data currently gets.
- **Reversal trigger:** Ch2 dialogue volume/branching makes JSON authoring the proven
  bottleneck (error rate or writer-agent time, measured), *and* a restricted-vocabulary
  wrapper is designed (conditions/mutations limited to declared flags/effects, validated by
  parsing `.dialogue` in the validator). Ticket then: migrate one side quest as pilot,
  dual-run validator, compare; bulk migration only after pilot QC.
- **Until then:** JSON stays canonical; do not author new content in `.dialogue` "to try it"
  — parallel formats are parallel truths.

### 10.3 Godot State Charts 0.22.5 — **DEFER** [Proposal]

`[Sourced]` Hierarchical/parallel states, history, guards, authored as
StateChart/State/Transition nodes in the scene tree with editor UI; examples include
platformer/ant-hill/cooldown.
- **For:** state-explosion control if quest/boss/NPC logic outgrows flat FSMs; visual
  structure.
- **Against now:** 40 §4.4 already specifies parallel small enum FSMs with one
  `transition_to()` gate — unproven to be insufficient for Ch1. State charts author logic as
  scene-graph nodes: poor text diff, single-owner `.tscn` contention (§8.3), hard for the
  validator to check transitions/guards as data. Parallel states invite the boolean-soup
  failure in node form.
- **Reversal trigger:** a named system (boss phases, quest director, NPC routine)
  demonstrably needs hierarchy/history/parallelism that enum FSMs express only with
  duplicated transition tables — shown in a prototype comparison, not asserted. Ticket then
  scopes it to that system only; Elyra/enemy core FSMs stay enum (40).
- **Strip/pin if adopted:** examples folder removed, no autoload expected `[Verify]`,
  version pinned, charts authored in dedicated scenes owned per-ticket.

### 10.4 ProtonScatter 4.2.0 — **ADOPT, editor-only bake-and-strip** [Proposal]

`[Sourced]` Procedural scatter with instancing (MultiMesh), copies, or particles render
modes; chunking, caching, static colliders, LOD options. Given context: editor bake to
MultiMesh, strip demos.
- **For:** vegetation/prop scatter is real Ch1 level work (45/26/06); MultiMesh instancing
  fits mobile budgets; bake output is plain engine data.
- **Conditions (all mandatory):** used in editor only; shipped scenes contain baked
  `MultiMeshInstance3D` (+ colliders) with **no ProtonScatter nodes and no runtime
  dependency** — removal rehearsal (§10.1) must pass with plugin disabled/deleted · scatter
  *recipes* (seed, density, masks, item set) recorded as data in the level ticket/manifest
  so a bake is reproducible, not a one-off editor state · instance counts checked against
  41/29 budgets by validator/manifest, chunking sized for iso view · demos/examples
  stripped, version pinned, licence kept.
- **Reject within adopt:** Create-Copies mode for bulk scatter (node explosion), Particles
  mode for anything needing collision/ interaction, runtime re-scatter on load
  (non-deterministic content, streaming interaction with 20).
- **Ticket sketch:** pin 4.2.0 → strip → bake one Briarford-edge test area → capture +
  budget counts → disable plugin, headless load + pack smoke → independent QC of
  counts/capture. `[Verify]` bake determinism (same seed/recipe → same transforms) on
  Blazium.

### 10.5 Beehave 2.9.4-dev — **REJECT for Ch1** [Proposal]

`[Sourced]` Behaviour trees as scene-tree nodes (composites, decorators, action/condition
leaves), blackboard key/value store, editor debugger; trees tick per frame/physics/manual.
- **Against:** **dev pin** (2.9.4-dev is not a release; pin health red in §10.1) ·
  duplicates 17's enemy-AI FSM substrate and 47's routine design with a second behaviour
  formalism — two sources of truth for "why did the NPC do that" · node-per-leaf scene bloat
  and per-tree ticking against mobile budgets · untyped blackboard is exactly the
  unvalidatable state §7 exists to prevent · scene-graph authoring diff/merge cost (§8.3).
- **Reversal trigger:** post-Ch1, a released (non-dev) version, and a proven behaviour class
  (e.g. companion/NPC social routines) that FSM+routine-table cannot express — with 17/47
  owners requesting it, not tooling enthusiasm. Rejection is for Ch1 integration, not a
  permanent ban; do not keep it half-installed "for later."

### 10.6 Verdict summary

| Addon | Verdict | Autoload | Runtime dep | Reversal trigger |
|---|---|---|---|---|
| Dialogue Manager 4.3.0 | DEFER | Would add `DialogueManager` | Yes if adopted | Ch2 volume proof + restricted vocabulary |
| State Charts 0.22.5 | DEFER | None expected `[Verify]` | Yes if adopted | Named system outgrows enum FSM, prototyped |
| ProtonScatter 4.2.0 | ADOPT editor-only | None | **None after bake** | Bake non-determinism or budget failure → revert to manual/26 route |
| Beehave 2.9.4-dev | REJECT (Ch1) | None expected `[Verify]` | Yes if adopted | Released version + 17/47 proven need, post-Ch1 |

---

## 11. Content pipeline workflow

Ticket → data → validate → playtest, with disjoint ownership (39) and one integrator:

1. **Ticket** names: content entities + IDs to create/change, owning Playbook for meaning,
   files owned, schema version touched, references added, canon locks engaged, tests/gates
   expected. No ticket, no content — orphan data has no owner to QC it.
2. **Author** in the §3 format, one file per entity, `status: candidate`. Writer/designer
   agent authors meaning; data shape follows schema, not invention. New field/enum/flag =
   schema change in same ticket (§5).
3. **Self-validate** L0: formatter + validator on touched files; fix by error message
   (§6.3), not by weakening the rule. Rule wrong? Escalate to rule owner; do not bypass
   locally.
4. **Integrate:** integrator runs full L2 (whole-set validator, reference graph, canon
   locks, generated drift, Autowork data tests, count floors) + L1 headless import. Makers
   never self-QC proof claims [Canon].
5. **Playtest/QC** L5 (27): content exercised in game — quest completable, dialogue
   reachable in context, encounter fought on touch. Valid-but-unplayed stays `candidate`.
6. **Promote** `candidate → final` only on independent QC evidence recorded in ticket;
   status flip is its own diff line (§8.4).
7. **Changelog:** tuning/content changes record hypothesis + old→new + affected references
   (48 §8.5 pattern for numbers; same packet shape for quest/dialogue structure changes).

Anti-shortcut: "just hardcode it in the scene/script for now" creates content with no ID, no
schema, no validation, and no migration path. If a prototype truly needs it, it is labelled
prototype, excluded from production data dirs, and deleted or converted before QC —
placeholders are deleted, not promoted [Canon context].

---

## 12. Chapter 1 content inventory — application

Applying §3/§7 to Ch1 as it stands [observed data + Proposal]:

| Ch1 content | Now | This Playbook requires | Status |
|---|---|---|---|
| Main dialogue (15 sequences) | `dialogue_ch1_main.json`, schema v1 | Closed schema, speaker/flag/sequence reference checks, reachability from triggers | Data exists; validator NOT RUN |
| Second Bowl quest + dialogue | `quests/sq_west_second_bowl.json` + dialogue pack | Stage/objective graph checks, POI/NPC refs, play_window quarantine check | Data exists; validator NOT RUN |
| Dialogue triggers / voice ledger | `dialogue/triggers_ch1.json`, `voice_knowledge_ch1.json` | Ledger as validator input (§7.1); trigger→sequence existence | Data exists; wiring NOT RUN |
| Portraits manifest | `portraits.json` | Cross-check vs 41 manifest; palette_role encoding (§7.2) | Candidate; NOT RUN |
| Enemy/attack/encounter definitions | Combat numbers to adapt [context]; 2D presentation deleted | New `.tres` definitions, telegraph/cap validators, one file per enemy/encounter | NOT RUN (not yet authored as 3D data) |
| Shard forms/skills/ultimate | Canon shape locked | `.tres` per form/skill; 3+1 and ult-floor validators | NOT RUN |
| POIs/sanctuaries/Briarford zones | Level design 06; plaza colour lock | PoiDef `.tres` (46 semantics), zone IDs incl. plaza for corruption check | NOT RUN |
| NPC identities + routines | Cast/ledger known; routines 47 | Identity `.tres` + routine JSON per NPC, POI refs | NOT RUN |
| Flags registry | Implicit in quest/dialogue data | Extract explicit append-only registry; all reads/writes declared | NOT RUN — first extraction ticket |
| Barks/ambient pools | Second Bowl barks in pack | Eligibility+priority fields (§2.2), speaker ledger check | Partial data; NOT RUN |
| Scatter (vegetation/props) | ProtonScatter smoke PASS | §10.4 bake ticket, recipe-as-data, budget counts | NOT RUN |
| Generated registry index | `dialogue_index.json` hand-shaped counts | Replace with generated index (§8.1) or label authored | NOT RUN |

First three tickets this Playbook implies (coordinator sequences): **(a)** schemas +
validator + known-bad fixtures over existing JSON (no content change) → **(b)** flag
registry extraction + reference graph report (orphans/unreachable listed, fixes ticketed to
owners) → **(c)** definition classes (`.tres`) for enemy/attack/form with canon validators,
before bulk Ch1 encounter authoring. Each lands with count floors so "validator passes"
always says over how much.

---

## 13. QC gates

| Gate | Proof | Status |
|---|---|---|
| G1 Schema closure | Every Ch1 data file validates closed-schema; unknown-field fixture FAILs | NOT RUN |
| G2 Reference graph | Zero dangling/wrong-kind refs; orphan/unreachable report reviewed by owners | NOT RUN |
| G3 Canon locks | §7.2 checks pass on real data; one known-bad fixture per lock FAILs with correct code | NOT RUN |
| G4 ID discipline | Duplicate-ID, filename≠ID, tombstone-reference fixtures FAIL | NOT RUN |
| G5 Generated drift | Regenerate index/outputs, zero diff; hand-edit generated file FAILs `--check` | NOT RUN |
| G6 Headless import + load | Blazium headless imports project, loads every registered definition/scene, log clean (40 L0/L1) | NOT RUN |
| G7 Pack smoke | Packed build loads every registered data file (export filters proven) | NOT RUN |
| G8 Addon removal rehearsal | ProtonScatter baked scene loads with plugin disabled; no runtime dep | NOT RUN |
| G9 Content playtest | Second Bowl + main dialogue completable in 3D build on touch; independent QC | NOT RUN |
| G10 Device | Content-heavy scene on target Android within 29/41 budgets | NOT RUN (Neonyne device gate) |

No gate is claimed PASS by this document. Updating a gate to PASS requires the run evidence
(command, counts, log path) in the ticket, per 40 proof ladder.

---

## 14. Checklists

**Authoring a new entity:**
- [ ] Ticket names ID, kind, owner Playbook, files owned
- [ ] ID follows §4.1, unused, filename = ID
- [ ] Format per §3.1; schema exists or schema change in ticket
- [ ] All references are IDs of declared kind; flags declared
- [ ] Canon locks engaged listed; fields encode them (§7.2)
- [ ] `status: candidate`; L0 validator clean; diff reviewable (§8.4)

**Changing a schema:**
- [ ] Breaking? → version bump + migration script + fixtures (§5)
- [ ] Additive? → default sane, schema+validator same ticket
- [ ] Renamed/removed field → grep old name = 0 in data; stored-key check catches stragglers
  in `.tres`
- [ ] Golden tests (48) updated only with independent approval

**Integrating an addon:**
- [ ] §10.1 scorecard filled; no red unanswered
- [ ] Pin + hash + licence + provenance; demos stripped
- [ ] Autoloads listed; plugin state diff reviewed
- [ ] Validator covers its content format; known-bad fixture added
- [ ] Removal rehearsal result recorded

**Reviewing a content diff:**
- [ ] One authored source per changed fact; generated diffs match
- [ ] No `.tscn` hand-merge; no undeclared shared files touched
- [ ] Status flips have QC evidence; numbers have 48 change packet
- [ ] Validator counts/floors in submission, not just "passes"

---

## 15. Anti-patterns

- **Two truths:** CSV and `.tres` both hand-edited; dialogue in JSON and `.dialogue`;
  behaviour in FSM and Beehave. (§0.2)
- **Logic in data:** expressions/mutations in content files that the validator cannot check.
  (Principle 1)
- **Inspector-only content:** values that exist only as scene node properties —
  unvalidatable, unmergeable, invisible in diff.
- **ID by filename/path/display name:** breaks on move/rename/ translation of prose; IDs are
  §4, paths are not identity.
- **Silent defaults:** missing field quietly becomes 0/empty and ships. Closed schema +
  required fields, or it didn't happen.
- **Validator theatre:** validator exists but checks nothing (no count floors), never proven
  to fail (no known-bad fixtures), or warnings grow unreviewed.
- **Generated-file hand edits:** "just tweak the index" — drift check exists to catch
  exactly this.
- **Tooling first:** graph editor/custom inspector before schemas and validator; pain
  assumed, not measured. (§9)
- **Addon by smoke test:** "it loads" treated as "integrate it"; dev pins, demo bloat, and
  autoload creep follow. (§10)
- **Content without ticket/owner:** orphan quests/flags nobody QCs, nobody can delete
  safely.
- **Prototype promotion:** hardcoded/placeholder content quietly becoming production. Label,
  exclude, delete or convert. (§11)

---

## 16. Open decisions

1. Validator implementation home/language confirmation: Python `tools/validate_content.py`
   proposed; confirm against studio tooling (uv/ruff) and 40 verify.sh staging. Owner:
   coordinator/40.
2. `.tres` stored-key vs class-property check feasibility headless on Blazium 0.9.149
   `[Verify]` — if infeasible, fallback is text-parse of `.tres` keys in Python validator.
3. Export-filter behaviour for `.json`/`.csv` on Blazium `[Verify]` (§3.4) — pack smoke
   decides; preset change ticket if needed.
4. ResourceUID headless behaviour (duplicate detection, sidecars) `[Verify]` (§4.3) before
   any bulk file-move ticket.
5. Dialogue format at Ch2 boundary: JSON vs Dialogue Manager under restricted vocabulary
   (§10.2 trigger) — decision needs measured Ch1 authoring error/time data, not preference.
6. Bulk-flip threshold confirmation with 48: ~50 rows proposed (40); confirm per type when
   Ch1 counts are real.
7. Flag registry extraction scope: Ch1-only first, or whole-game flag taxonomy now? (13/20
   owners decide; 56 provides format.)
8. ProtonScatter bake recipe format/location (level manifest vs sidecar JSON) with
   06/26/41/45.
9. Whether definition `.tres` files live under `data/definitions/` (40 §4.5) vs per-system
   folders — pick once, validator enforces.
10. Error-code catalogue ownership: 56 proposes codes; integrator confirms naming before
    fixtures freeze them.

---

## 17. Sources (accessed 2026-12-27; verbatim URLs)

Primary / engine:
- Godot Resources —
  https://docs.godotengine.org/en/4.4/tutorials/scripting/resources.html#freeing-resources
- Godot ResourceUID —
  https://docs.godotengine.org/en/4.4/classes/class_resourceuid.html#method-descriptions
- Godot inspector plugins —
  https://docs.godotengine.org/en/4.0/tutorials/plugins/editor/inspector_plugins.html
- Godot exporting projects (non-resource filters) —
  https://docs.godotengine.org/pl/4.x/_sources/tutorials/export/exporting_projects.rst.txt

Addons:
- Dialogue Manager, using dialogue — https://dialogue.nathanhoad.net/v4.x/using-dialogue
- Godot State Charts, usage — https://derkork.github.io/godot-statecharts/usage
- ProtonScatter performance/render modes —
  https://deepwiki.com/HungryProton/scatter/6-performance-optimization ·
  https://deepwiki.com/HungryProton/scatter/6.1-render-modes
- Beehave overview (repo index) —
  https://docsearch.algolia.com/mcp/docs/repo/bitbrain/beehave

Reference approaches / failure case:
- Factorio data lifecycle — https://lua-api.factorio.com/1.1.58/Data-Lifecycle.html
- Factorio prototype data — https://lua-api.factorio.com/2.1.24/types/Data.html
- Hades dialogue case study —
  https://gamedevsuperpowers.com/case-studies/breathing-life-into-greek-myth-the-dialogue-of-hades/
- Ink vs Yarn Spinner — https://mythstead.com/blog/yarn-spinner-vs-twine-vs-ink
- Unity scene/prefab merge conflicts —
  https://support.unity.com/hc/en-us/articles/207332543-What-are-the-solutions-to-scene-prefab-conflict-merging
- Unity authoring for version control —
  https://unity.com/blog/author-scenes-and-prefabs-with-verson-control

Schema validation:
- JSON Schema essentials (closed objects, error paths) —
  https://providia.app/learn/structured-outputs/json-schema-essentials

Local (read 2026-12-27): `BOUNDARIES.md`; 40 §2.5–2.7, §4.4–4.5, §5.2, §6; 48 §8, §11; 41
§0–2, §8, §10; 44 header/labels; `game/data/` file inventory + `data/README.md`.
Addon versions/licences/smoke status and reuse audit are from the coordinator brief,
labelled `[Verify]` where re-check is owed.
