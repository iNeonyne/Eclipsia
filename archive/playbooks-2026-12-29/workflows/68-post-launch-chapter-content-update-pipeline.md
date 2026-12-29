# 68 — Post-Launch Chapter Content Update Pipeline

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: Post-launch chapter/content-update pipeline and save compatibility across chapters. 35 owns Play steps, 20 save format. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = roles/01 + roles/12; unblock = body evidence.

**68 resolution:** Accessibility IN SCOPE for every chapter update (regression includes it); no release/APK/push without explicit Neonyne approval; save-compat gates are measurable (golden saves) and owned below.

## 0. Verdict in one page

1. `[Proposal]` **Default delivery for every chapter: one full AAB update through Google Play.** No custom downloader, no self-hosted PCK, no CDN. Play delta-patches the update for the player (§3.1); the studio ships one artifact, tests one artifact, rolls out one artifact (35 §9 staged rollout).
2. `[Sourced]` Godot-family AAB export already uses Play Asset Delivery's **install-time** subset automatically — a single install-time pack, no dynamic-download support (§3.2). So "full AAB" and "install-time PAD" are not rivals at Chapter 1 scale; the AAB route inherits the large-size headroom.
3. `[Proposal]` **Fast-follow / on-demand PAD is a triggered escalation, not a starting architecture.** It needs a Gradle build + Play Core AssetPackManager integration that Blazium 0.9.149 does not provide out of the box `[Verify]`, plus runtime pack-state handling, failure UI, and a second test matrix.
4. `[Proposal]` **PCK resource packs are an internal packaging tool, not a distribution channel.** A `.pck` may ride *inside* the AAB or an asset pack if that ever helps structure;
5. `[Canon+Proposal]` **Save compatibility is the product.** Versioned JSON envelope + migration chain + golden fixtures (20 §5) are kept and extended per chapter (§5): every shipped chapter boundary leaves permanent golden saves; every later build must load every earlier shipped save.
6. `[Proposal]` **Chapter gating is data, not download state** (20 §4): all shipped chapters are in the install; the ordered main-quest chain + flags decide what is reachable. New players always start at Chapter 1; returning players resume exactly where they left, with a recap, never a forced restart or a chapter skip (§7).
7. `[Proposal]` **Regression scope grows monotonically and is budgeted like content** (§8): each chapter re-proves all previous chapters' main-quest paths, save migrations, and balance anchors through 57's pipeline. If regression cannot be afforded, the chapter is not ready — scope cuts come from new content, never from compatibility proof.
8. `[Proposal]` **Rollback does not exist; fix-forward does** (§10). Halt protects the not-yet-updated (35 §9); affected players are rescued only by a higher-versionCode hotfix that also reads saves written by the bad build. Design every chapter release assuming the first 5% rollout cohort is the real test.
9. `[Proposal]` **Cadence is gate-driven, never date-driven** (§11): a chapter ships when its content, compatibility, regression, device and independent-QC gates pass and Neonyne approves — mirroring 10's milestone = state + evidence + decision. No promised interval between chapters is made to players (35 owns release/store wording; 27 owns playtest/support wording); silence beats a missed date.
10. `[Proposal]` Chapter 1 must ship with the §12 must-not-paint list satisfied. Most chapter-update disasters are decided at Chapter 1 launch: unstable IDs, no golden saves, scene-path references, unversioned balance, no size accounting. §12 is therefore the highest-value section in this file *now*, before any Chapter 2 exists.
**Decision question:** how to add Chapters 2–12 to a live install (packaging, size, saves, gating, regression, versioning, rollback, cadence) at zero recurring cost without breaking players, vs bespoke DLC infrastructure. Kill threshold for the default: measured §4 budget breach — then §3.2 escalation, re-decided with evidence. ---

## 1. The shape of a chapter update

`[Canon]` Production is chapter-by-chapter: Chapter 1 fully ready (final-quality, independent code QC + Neonyne look verdict — no art-QC gate — playtest + device proof) before later chapters are built; Chapter 2 preparation only if waiting on art.

| Cohort | State on update day | Pipeline obligation |
|---|---|---|
| Returning, finished last chapter | Save at chapter boundary, weeks/months old | Load, migrate, recap, new chapter opens from sanctuary (§7) |
| Returning, mid-chapter | Save mid-quest, possibly mid-region | Load, migrate, resume in place; new content must not invalidate current quest stage (§5.4) |
| Skipped versions | Installed build is 2+ chapters behind | Direct upgrade path tested; migrations chain across all intermediate schemas (§5.2) |
| Brand new | No save; installs the multi-chapter build | Starts Chapter 1; later-chapter content present but gated, unspoiled, not downloaded twice (§7.3) |

`[Proposal]` A fifth, invisible cohort: players who never update. They keep playing the old build offline forever. Nothing in a chapter release may require them to update (no server check, no expiry), and support answers must name the version they are on (27). Offline, account-free play is a feature (35 §9 kill-switch note);

## 2. Reference games — take / adapt / reject

- Take/adapt/reject verdicts retained as headings; research essay trimmed: 2.1 Hades II major updates (Supergiant) — TAKE the save promise; 2.2 Life is Strange episodic chapters — TAKE carry-over, REJECT entitlement splitting; 2.3 Another Eden chapter updates (mobile RPG) — ADAPT catch-up, REJECT the machinery; 2.4 Sky: Children of the Light seasons — REJECT as a model, keep one warning.
- Sources: 0 pre-trim URL(s) (2026-12-27), not retained — re-verify before quoting (44).

## 3. Content packaging options

Three candidate routes, judged on cost (free-only [Canon]), policy, Blazium reality, player experience, and failure modes.

### 3.1 Option A — Full AAB update (DEFAULT)

`[Proposal]` Every chapter ships as a new AAB (35 §3 pipeline), staged rollout (35 §9), same package, higher versionCode.

- `[Sourced]` Play size limits are on compressed download size: base module 500 MB, each feature module 500 MB, each asset pack 1.5 GB, modules + install-time packs cumulative 4 GB, on-demand + fast-follow packs cumulative 30 GB, whole app 34 GB, max 100 asset packs; apps over 200 MB show mobile-data users a non-blocking size dialog (§16).
- `[Sourced]` Play delta-patches updates: only changes are downloaded and merged; file-by-file patching historically made updates on average ~65% smaller than the full app (§16). The player does **not** re-download Chapters 1–6 to get Chapter 7 — provided unchanged files stay byte-stable (§4.4, the hidden discipline this option demands).
- Costs: zero hosting, zero bandwidth, zero server. Update integrity, resume, and delivery are Play's problem.
- Risks: whole-game regression surface per release (§8 — but that surface exists under every option; AAB merely refuses to hide it); review/policy check per update (35 owns); a bad build reaches the rollout cohort before halt (§10).
- `[Verify]` Blazium 0.9.149 AAB export with Gradle build template, target API 36, 16 KB alignment — 35's pipeline proof, owed before Chapter 1 launch, re-proven each chapter (§11 gate G2).
### 3.2 Option B — Play Asset Delivery fast-follow / on-demand (ESCALATION ONLY)

`[Sourced]` PAD delivers asset packs (non-code content: textures, materials, sounds) hosted by Play at no additional cost, in three modes: install-time (with the install, served as split APKs), fast-follow (auto-downloads right after install, app may start first), on-demand (downloaded when the running app requests it, expanded into internal storage, located via Play Core API).…

- `[Sourced]` Godot-family support is partial: the merged PAD work creates a single **install-time** pack automatically on AAB export and explicitly does not add dynamically downloaded packs; community report confirms large AAB installs work this way in Godot 4.2 (§16).
- Therefore fast-follow/on-demand in Eclipsia means: Gradle build (57 currently keeps Gradle off for debug APKs; 35 owns release Gradle), custom asset-pack modules per chapter, Play Core AssetPackManager integration via Android plugin/GDExtension, runtime state machine (not-downloaded / downloading / completed / failed / insufficient-storage), progress UI, o…
- Player benefit is real but narrow: smaller initial install; later chapters download only when reached. Player cost is also real: a chapter that is "released" but not yet downloaded, download failure at the story gate, storage-full dead ends mid-quest, and support questions ("where is Chapter 5?") that Option A cannot produce.
- `[Proposal]` **Trigger to re-decide** (any one, measured, not forecast): compressed install download would cross a §4 ship-block review trigger (planning targets, no hard size cap — optimize toward the 12 GB total-size target owned by 124); cumulative installed size would cross its §4 trigger before Chapter 12 at current per-chapter cost; or a single chapter's assets cannot fit install-time limits.
- If triggered: one pack per chapter (`chapter_02`, …), on-demand requested at the previous chapter's ending sanctuary (prefetch while the player reads/recaps), never mid-combat; base install always contains Chapter 1 + all code + all save/migration logic; pack absence degrades to "chapter not downloaded yet" UI, never a crash or a blocked save load.
### 3.3 Option C — Downloaded PCK resource packs (REJECTED as distribution)

`[Sourced]` Godot resource packs (`.pck`/ZIP, `--export-pack`, `ProjectSettings.load_resource_pack()`) can contain scripts, scenes, shaders, models, textures, audio; same-path files replace earlier ones by default (load order matters; `replace_files=false` opts out); packs must load as early as possible (first autoload `_init()`) or preloaded scenes miss them (§16).

- As *distribution*: the studio would host files (cost or fragile free hosting), build a downloader with resume/integrity/version negotiation, and answer for every partial-download state.
- `[Sourced]` Play policy: an app may not modify/replace/update itself by any method other than Play's update mechanism, and may not download executable code (dex/JAR/.so named) from outside Play; interpreted code in a VM/interpreter is excepted but must not enable policy violations (§16).
- Security mirror of 20 §1: never load executable-bearing content from writable storage as a routine path. A downloaded PCK is code execution by design; signature verification would be mandatory and still leaves the policy question.
- `[Proposal]` Permitted PCK uses: internal structure inside the AAB (e.g. `--export-pack` smoke in 57 stage 8 already uses this), local test fixtures, and — if Option B ever triggers — as the payload format inside a Play-delivered asset pack, data/assets only, loaded with `replace_files=false` unless a patch override is the explicit, reviewed intent.
### 3.4 Comparison

| Criterion | A: Full AAB | B: PAD dynamic | C: Downloaded PCK |
|---|---|---|---|
| Recurring cost | Free (Play-hosted) | Free (Play-hosted) | Hosting + bandwidth |
| Policy risk | None known | None known | Grey→high (§3.3) |
| Blazium readiness | Export route exists `[Verify]` | Custom Gradle+plugin work | Engine feature, DIY delivery |
| Player update size | Play delta patch | Delta patch + pack fetch | Studio-built delta or full |
| Offline after install | Yes | Only downloaded chapters | Only downloaded packs |
| Failure modes | Rollout cohort (§10) | + pack states, storage, gate stalls | + integrity, hosting, version skew |
| Test matrix | Builds × saves | Builds × saves × pack states | Builds × saves × pack versions |
| Verdict | **Default** | Triggered escalation | Rejected (distribution) |

---

## 4. Size budgets — install, update, installed

Install/download sizes only — not a RAM cap (D27: no hard RAM cap, 12 GB
RAM class first, leave headroom, resident-sprite/full-game guides in
BOUNDARIES; total-size optimize target/no-hard-cap owned by 124, this
table is interim planning targets/review triggers, not hard caps). All numbers
`[Proposal]`, starting budgets to replace with measured Chapter 1 actuals; stricter owner budget wins interim (BOUNDARIES). Measure compressed download size as Play Console calculates it, not raw `.aab` size `[Sourced]` (§16); 57 stage 8/10 already records pack and APK sizes — extend the report, don't invent a second tool.

### 4.1 Budgets

| Metric | Target | Review trigger | Ship-block |
|---|---|---|---|
| Ch1 compressed download (per-device) | ≤200 MB (under mobile-data dialog `[Sourced]`) | >200 MB | >350 MB without Neonyne decision |
| Per-chapter added download (new content) | ≤120 MB | >180 MB | >250 MB |
| Typical chapter update download (delta, returning player) | ≤150 MB | >220 MB | >300 MB |
| Hotfix update download | ≤30 MB | >60 MB | >100 MB (not a hotfix — reclassify) |
| Installed size after Ch6 | ≤900 MB | >1.2 GB | >1.6 GB |
| Installed size after Ch12 | ≤1.6 GB | >2.0 GB | >2.5 GB or §3.2 trigger review |
| Save file (per slot) | ≤2 MB | >4 MB | 8 MB cap (20 §3) |
| Base module compressed | ≤400 MB | >450 MB | 500 MB Play limit `[Sourced]` |

Rationale: 200 MB is the sourced mobile-data dialog threshold — crossing it is a player-acquisition cost, not a hard limit, so it is a target with a named decision, not a silent drift. Per-chapter caps force the asset discipline 41 owns (texture compression, shared libraries, proxy/LOD) to be exercised per chapter instead of discovered at Chapter 10.

### 4.2 Where chapter bytes go — accounting, not vibes

`[Proposal]` Every chapter release report (57 milestone mode + 35 §3 archive) records, per chapter and cumulative: compressed download size, installed size, delta size vs previous production build (Play Console estimate `[Verify]` where available), and a top-20 largest-files list with owner. Growth without a named owner file is a defect.

### 4.3 Escalation trigger (restated as measurement)

`[Proposal]` Option B (§3.2) is re-decided only when a measured number crosses a ship-block row above, or when two consecutive chapters cross review triggers with no asset-side remedy. The re-decision is a Neonyne gate with the size report as evidence — not an engineering fait accompli.

### 4.4 Delta-friendliness discipline

`[Sourced]` Play patches file-by-file on uncompressed content; renames/reordering cost full entries, and unchanged files patch to near-zero (§16). `[Proposal]` Therefore, between chapter releases:

- Do not rename/move shipped resource paths casually. Path churn is update size. Moves follow 56 §4.2 (ID stable, index regenerated) and are batched, justified, and reported in the size delta.
- Do not re-export/recompress unchanged assets with new settings in a chapter build. A texture-format improvement that touches every file makes every player re-download the game; schedule such sweeps deliberately, announce the large update (35), or don't do them.
- Keep import settings stable per asset class (41 owns); record preset hashes per release (35 §3) so delta surprises are explainable.
- Hotfix branches change the minimum files (§10.2); a hotfix that rebuilds the world is a release, with release gates. ---

## 5. Save compatibility across chapters

20 owns format/mechanics; this section owns the *cross-release contract* — what a Chapter N build owes a Chapter M save (M < N).

### 5.1 The contract

`[Proposal]`, non-negotiable per chapter release:

1. **Every shipped save loads.** Any save written by any production build (and any closed-test build that reached external testers, unless a reset was announced before they played — 35/27) loads in the new build, migrates, and is playable. No exceptions for "old" chapters; a Chapter 1 save opened after Chapter 12 ships is a supported path, tested (§5.3).
2. **Migration is forward-only and lossless-or-explained.** Fields are added with defaults (absent = default, 20 §2), transformed by pure migration functions (20 §5), or — if content was cut — mapped to a successor/tombstone (56 §4.3) with the player-visible effect named in patch notes. Silent loss of progress, items, choices, or unlocks is a ship-blocker.
3. **Newer save, older build refuses cleanly** (20 §5): clear "update the game" message, file untouched, autosave never clobbers it. This protects downgrade/reinstall and the §10 halt scenario.
4. **Pre-migration backup kept** (20 §5–6): first write after migration preserves the pre-migration file; a bad migration is recoverable for one generation, and support can ask for the quarantined/backup file (27 intake).
5. **Choices are forever.** Story flags/choice records from Chapter 1 keep their meaning in Chapter 12 (20 §4, 56 §4). Writers may revise future canon [Canon]; they may not reinterpret a recorded player choice into a different choice.
### 5.2 Version axes — keep them separate

`[Proposal]` Four independent counters; confusing them is the classic chapter-update bug:

| Axis | Owner | Bumps when | Stored where |
|---|---|---|---|
| `versionCode` / `versionName` | 35 §8 | Every upload | AAB manifest; save envelope `game_version` (diagnostic) |
| Save `schema_version` | 20 §5 | Breaking save shape/semantics only | Save envelope |
| Content schema versions (per kind) | 56 §5 | Breaking content-data change | Content files; migrated offline, never at runtime |
| `balance_version` | 48 §12 | Any tuning change | Save, telemetry, patch notes |

Additive content (new quest, new flag, new item) bumps **none** of the schema axes — defaults carry old saves. A chapter that bumps save schema must justify why additive design failed; schema bumps are reviewed like API breaks, because they are.

### 5.3 Migration goldens — the permanent corpus

`[Proposal]` extending 20 §5 / 57 §8 (goldens committed, reviewed, never auto-updated; maker never self-approves a golden change):

- **Capture points per chapter:** fresh start, mid-chapter (each main-quest stage boundary at least once), chapter-end boundary save, 100%-side-content save, death/respawn state, every difficulty preset, each live weapon form unlocked/equipped *in that chapter* (Ch1 goldens cover Dual daggers + Dawnbrand S1 only — Sword/Scythe paused, PB-D2, no states exist to capture; no ultimate state in Ch1, 49/70).
- **Corpus is append-only.** Goldens from shipped chapters are never edited or deleted (deletion rules [Canon] do not apply to compatibility evidence; they are small JSON). A golden that no longer loads is a failing test, not a stale fixture.
- **CI assertion per golden** (57 stage 6): load → migrate → validate invariants (quest states legal, sanctuary known, inventory non-negative, flags typed, position resolvable or sanctuary fallback — 20 §3) → re-save → reload → state equal.
- **Count floor** (57 §8): golden count is a floored metric; a chapter release that adds no goldens fails review, and lowering the floor needs the named-deletion ticket 57 requires.
- **Real-save intake:** with player consent via the 27 support/playtest intake flow (topic 36 is cut), anonymised real saves that exposed bugs join the corpus (scrubbed, renamed). Synthetic goldens prove the paths we imagined; real saves prove the paths players took.
### 5.4 Mid-quest and world-state hazards

Chapter content lands in a world the player may be standing in. `[Proposal]` Per chapter, explicitly review:

- **Quest stage surgery:** splitting/merging/renaming a shipped quest stage is a save-schema event (20 §5). Prefer adding stages after shipped ones; if surgery is unavoidable, migration maps every old stage to a legal new stage and goldens cover saves sitting on each affected stage.
- **Region changes under the player:** new cells, moved NPCs, changed sanctuary placement, re-routed roads in shipped regions. Saved position must resolve (cell ID + offset, 20 §3) or fall back to last sanctuary with a plain-language notice — never spawn inside geometry or an unloaded cell (20 §7/§12 verify step).
- **NPC/companion state:** characters who move, die, or change role between chapters (canon arcs) — per-character save state (20 §3) must reconcile with new chapter defaults; a character the player never met must not be treated as met, and vice versa.
- **Inventory/economy:** removed items map to successor or compensation (48 §12 refund principle); currency conversions are migration functions with goldens, announced in patch notes.
- **Difficulty/assist settings** live outside slots (20 §1) and survive updates untouched; a chapter must not reset settings as a side effect of migration.
### 5.5 What Chapter 1 must already prove

`[Proposal]` Before Chapter 1 production: schema v1 locked with ID registry (20 workflow), migration chain harness running with a deliberate v1→v2 test migration (even if v2 never ships — prove the mechanism before it is load-bearing), golden corpus seeded from closed-test builds, future-version refusal tested, corruption recovery drilled (20 Testing).

## 6. Data ID stability across chapters

56 owns grammar/rename/tombstone mechanics (§4 there); the chapter-update obligations are:

- `[Proposal]` **IDs shipped in a chapter are permanent API.** Quest, flag, item, enemy, NPC, POI, sanctuary, cell, dialogue IDs referenced by saves or other content never change meaning and are never reused (56 §4.2 banned row). Display names are free; IDs are not.
- `[Proposal]` **No chapter number in IDs that must survive chapters** (56 §4.1): Briarford, its NPCs and sanctuaries exist after Chapter 1. Chapter-scoped quest/flag IDs may carry the chapter; world IDs must not, or Chapter 7 content will either lie in its IDs or force a migration.
- `[Proposal]` **Alias/tombstone registry is shipped content**, append-only, validated in CI (56 §4.3): new references to tombstoned IDs fail; aliases resolve old saves only. Each chapter release diffs the registry — a chapter that renames shipped IDs without registry entries fails the gate.
- `[Proposal]` **Registry diff as release evidence:** chapter report lists IDs added / aliased / tombstoned counts. A surprising tombstone count in a content chapter is a review trigger (what shipped content just died, and whose save references it?).
- ResourceUIDs keep engine references across file moves but do not replace content IDs (56 §4.3) `[Verify]` Blazium headless UID behaviour when agents move files via shell. ---

## 7. Chapter gating — returning and new players

20 §4: gating is data (flags/quest state), diegetic gates read the same state, streaming never decides quest availability.

### 7.1 Returning player, finished previous chapter

`[Proposal]` On first launch after update: save loads/migrates → carry-over confirmation (§7.2) → spawn at last sanctuary (or saved position if safe, §5.4) → new chapter hook presented in-world (quest becomes available; marker/compass per 46) + journal recap entry. No forced cutscene before control returns;

### 7.2 Recap — the returning-player contract

`[Proposal]` Every chapter release ships:

- **"Previously" recap:** short journal/codex entry (13 owns surfaces) summarising story state *as this save recorded it* (choices made, characters met) — generated from flags, not a generic trailer text. Skippable, re-readable.
- **Controls/systems refresher:** optional, diegetic where possible (sanctuary training, journal), covering only systems the new chapter assumes. Returning after months, the player has forgotten the dash-cancel; the game must not punish that in the first fight (34 owns difficulty bands; first encounter of a chapter is a re-onboarding encounter `[Proposal]`).
- **What changed notice:** patch-note summary in-game (balance changes affecting their build named, §9.3; new chapter entry point; known issues). Plain words, spoiler-free (35/27).
### 7.3 New player in a multi-chapter build

`[Proposal]` Starts Chapter 1 exactly as Chapter 1 players did: same tutorial (33), same gating, later regions present in the install but diegetically gated (blocked pass, hostile band, ordered quest chain [Canon]) and unspoiled — map/journal/UI must not leak later-chapter names, bosses, or twists (27 spoiler taxonomy applied to UI; topic 36 is cut).

### 7.4 Catch-up without skipping story

`[Proposal]` Backlog is pacing, not access (adapted §2.3):

- Main-quest-only route through shipped chapters stays in band without side grind at every chapter boundary (48 B3/B7 gates); re-verify per chapter, because new systems (forms, skills) change old-chapter clear speed.
- Power curve must not strand a returning mid-chapter save under-band after balance changes (48 §12) or over-band into triviality that breaks story beats.
- `[Proposal]` A chapter-skip / story-so-far start is a **Neonyne canon/identity decision**, not an engineering convenience: choices are the save's substance (§5.1.5); a skip must invent default choices, which rewrites the player's story. Default answer: no skip.
### 7.5 Gating failure modes to test

`[Proposal]` Per chapter (57 playthrough stage + QC): gate opens exactly on previous-chapter completion flag (not on download, version, or date); gate stays closed for mid-previous-chapter saves; fast travel cannot bypass a story gate into unshipped- for-this-save content (sanctuary discovery state is save data);

## 8. Regression scope per chapter

57 owns pipeline mechanics (stages 0–11, modes, floors, goldens); 58 owns verdicts. This section owns *what scope a chapter release must re-prove* — the scope grows with shipped chapters and is planned, not improvised at freeze.

### 8.1 Always (every chapter + every hotfix)

`[Proposal]`

- 57 default mode green on the release candidate; milestone mode (visual + debug APK + clean-room) before any Neonyne approval ask. Device stage only with per-run Neonyne go (57 §11) — otherwise device = NOT RUN, stated.
- Save goldens: full corpus (§5.3) load/migrate/invariants.
- Content validation: 56 layers L2–L3 (schema, references, canon locks, tombstone rules, pack smoke).
- Balance anchors: 48 B7 chapter acceptance — previous chapters' anchors still in band after new additions.
- Size report vs §4 budgets; delta-size explanation.
- Fresh install + upgrade-over-previous-production install test (35 §3 step 5), including skipped-version upgrade (§5.2) from the oldest production build still plausibly installed `[Proposal]`: at minimum previous chapter and Chapter 1 builds.
### 8.2 Per-chapter additions (cumulative)

| Scope item | Ch2 release | Ch5 release | Ch12 release |
|---|---|---|---|
| Main-quest autotest route | Ch1+Ch2 | Ch1–Ch5 | Ch1–Ch12 (segmented, §8.3) |
| Golden saves asserted | Ch1+Ch2 corpus | Ch1–Ch5 corpus | Full corpus |
| Boss/encounter anchors | Ch1–2 bosses | All shipped bosses | All shipped bosses |
| Sanctuary/fast-travel pairs | All shipped | All shipped (sampled pairs + all new) | Sampled + all new `[Proposal]` |
| Traversal soak (20 Testing) | Shipped regions | New region + open crossings to old (D28: no borders, soft gating only, proximity load regardless of story flags) | New region + crossings |
| Visual goldens (57 stage 9) | Changed rigs + Ch1 hero rigs | Changed + hero rigs per region | Changed + hero rigs |

`[Proposal]` Sampling is allowed only where 58 allows it: homogeneous, proven-pipeline checks. Save migration, quest-gate logic, and balance anchors are never sampled — they are the compatibility contract.

### 8.3 Keeping regression affordable

Regression cost grows ~linearly with chapters; agent time is the budget. `[Proposal]`:

- **Segment the playthrough autotest per chapter** with checkpoint saves at boundaries (goldens double as entry points), so a Chapter 9 change re-runs Chapter 9 segment + boundary assertions + full save corpus, while milestone mode runs the full chain. Segment entry from golden saves also proves mid-story entry states continuously.
- **Deterministic, seeded, headless first** (57/40): anything provable without rendering or device is proven there, every time. Device/visual proof is reserved for what only it can prove (58 evidence order) and is explicitly NOT RUN otherwise.
- **Flake discipline** (57 §8): quarantine with expiry, never rerun-until-green. A chapter release on a quarantined compatibility test is BLOCKED, not PASS-with-note.
- **Regression budget in the chapter plan** (10): estimate from previous chapter actuals (×1.5 familiar-work heuristic, 10 §4), named owner, cut order protects regression last (§0.7).
- **Escape feedback** (58 §15): every post-release defect that regression should have caught adds a test/golden before the next chapter; repeat escapes change the gate, not just the code.
### 8.4 Independent code QC

`[Canon]` Makers never self-QC code/proof; art has no independent art-QC gate (maker conformance + Neonyne look verdict). `[Proposal]` Chapter release QC (58): frozen RC + pre-written criteria (§13 gates), checker re-runs 57 default + goldens itself, inspects visual diffs, verifies size/save evidence from artefacts — not from the maker's report.

## 9. Versioning scheme

35 §8 owns mechanics; this section fixes the chapter mapping so players, support, and saves all read the same story.

### 9.1 versionName / versionCode

`[Proposal]` reconciling 35 §8 (`MAJOR*10000 + MINOR*100 + PATCH`):

| Release | versionName | versionCode | Meaning |
|---|---|---|---|
| Closed test builds | `0.1.0`…`0.9.x` | 100…9xx | Pre-production; save reset only if pre-announced (35/27) |
| Chapter 1 production | `1.0.0` | 10000 | First public chapter |
| Chapter 1 hotfixes | `1.0.1`, `1.0.2`… | 10001, 10002… | Fix-forward only (§10) |
| Chapter 2 | `1.1.0` | 10100 | MINOR = chapter − 1 |
| Chapter N | `1.(N-1).0` | `10000 + (N-1)*100` | … |
| Chapter 12 | `1.11.0` | 11100 | Final outlined chapter |
| Post-Ch12 fixes/content | `1.11.x` / `1.12.0`+ | continuing | Only by Neonyne decision |
| Breaking relaunch (if ever) | `2.0.0` | 20000 | Neonyne identity gate; save contract §5 still applies |

Rules `[Proposal]`: versionCode strictly increases, never reused, one code per AAB (35); PATCH resets on MINOR bump; hotfix on an older chapter branch still takes the next code above *current production* (codes are global, not per-branch — a `1.0.3` fix after `1.1.0` shipped is impossible as a downgrade path; fixes land on latest, §10.2).

### 9.2 Content and balance versions

`[Proposal]` `content_version` = highest chapter shipped in the build (integer, in build metadata + release report; not a player gate — flags gate, §7). `balance_version` per 48 §12 (`bal-YYYY.MM.N`), bumped on any tuning change including hotfixes, embedded in save/telemetry/patch notes. A chapter release with tuning changes but no balance_version bump fails review;

### 9.3 Balance patch trust (48 link)

48 §12 governs; chapter-update obligations `[Proposal]`: tuning batched with chapter releases, hotfix only for exploits/ soft-locks; every change old→new + why + expected effect in patch notes (35 wording); existing builds remain legal, removed/ nerfed nodes auto-refund + free respec; no remote-config tuning (offline story game); never strand a mid-chapter save under-band.

## 10. Rollback and hotfix

35 §9 owns rollout mechanics; this section owns chapter-specific failure shape.

### 10.1 Rollback reality

`[Sourced]` Staged rollout is updates-only; halting stops new recipients, existing recipients keep the build; Android will not install a lower versionCode over a higher one (§16; 35 §9). `[Proposal]` Consequences designed-in, not discovered:

- **First cohort is the test.** Chapter releases stage 5% → 20% → 50% → 100% with ≥24 h holds (35 §9 table), advancing only on clean crash/ANR/save-loss signals. Small install base: hold longer, weight closed-track evidence (35 caveat).
- **Halt criteria written before rollout** `[Proposal]`: any confirmed save-loss/migration failure, chapter-gate soft-lock, crash cluster on chapter entry, or size/delta anomaly → halt first, diagnose second. Halt authority and Neonyne notification path named in the release ticket; halting is not a publish decision needing a meeting.
- **Saves written by the bad build are the hard case.** The hotfix must load them (§5.1.1 applies to bad builds too): if the bad build wrote schema v5, the hotfix reads v5 even if it reverts the feature that needed v5. Never ship a hotfix whose only save path is "start over".
- Previous good AAB archived with checksums (35 §3) for halt-substitution and diffing; rebuilding it later is not identical and not a plan.
### 10.2 Hotfix discipline

`[Proposal]` Branch from release tag (37: `release/<version>`, short-lived, merged back); minimal fix only; versionCode next above production; internal-track smoke → closed quick check if time → staged from 5% (faster only with Neonyne go + stated risk, 35 §9).

### 10.3 Communication

35 owns release wording, 27 support/playtest wording (topic 36 cut); `[Proposal]` obligations: halt/hotfix announced promptly with version numbers, who is affected, save safety statement ("your save is safe / do not delete the app" as applicable — uninstall deletes local saves; never advise reinstall as a first resort for a save bug), and next update timing. Silent replacement of a build destroys repro trust (35/27). ---

## 11. Release cadence gates
Gate IDs below are cited qualified outside this file (`68 G0`–`68 G6`, BOUNDARIES tie-break rule 8); bare G-numbers collide across topics.
**Gates (2026-12-28): NOT RUN;** owner = roles/01 + roles/12; checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

10 owns roadmap/milestones; 35 owns Play steps. `[Proposal]` Chapter release = milestone with state + evidence + decision (10 §1), passing these gates in order. No gate is waived by schedule pressure; a failed gate moves the chapter, not the bar.

| Gate | Question | Evidence | Owner / approver |
|---|---|---|---|
| G0 Chapter content complete | Is the chapter final-quality, no placeholders [Canon]? | Content inventory vs plan, independent code QC PASS (58) + Neonyne look verdict | Lead / QC |
| G1 Compatibility | Do all shipped saves load/migrate/play? | Golden corpus green (§5.3), registry diff (§6), skipped-version upgrade test | Integrator / QC |
| G2 Build & size | Is the exact AAB shippable and within budget? | 57 milestone report, size report (§4), target API 36 / 16 KB / signing verified (35) | Release (35) |
| G3 Regression | Do previous chapters still work? | §8 scope green, balance anchors (48 B7), visual diffs reviewed | QC (58) |
| G4 External test | Did real players on real devices play it? | Closed track evidence (35/27); device verdict Neonyne gate | Neonyne |
| G5 Rollout readiness | Can we halt/fix/communicate? | Halt criteria, hotfix branch, patch notes, support template updated | Coordinator |
| G6 Publish | Ship it? | G0–G5 evidence pack | **Neonyne explicit go** |

Cadence rules `[Proposal]`:

- **No public date promises** for chapters (35 wording). Internal forecasts use measured unit cost from the previous chapter (10 §3–4: slice velocity, ×1.5–2 planning-fallacy buffer) and are labelled forecast, never commitment.
- **One chapter in flight.** Next chapter production starts after previous chapter G6 + post-release watch (35: ≥7 days vitals/ review monitoring) + escape retro (§8.3), except disjoint preparation Neonyne directs [Canon Ch2-prep rule generalised]. Parallel chapters multiply regression/merge surface (37) for speed the pipeline cannot verify.
- **Freeze discipline** (10 alpha/beta): feature lock → content lock → RC. New systems land early in a chapter cycle or wait for the next; a system added at RC invalidates G1/G3 evidence.
- **Engine/tool upgrades are their own release.** Blazium version bump, renderer change, target-API bump (annual Play requirement — 35 §2 re-verify each cycle), or Gradle/template change never rides silently inside a chapter release; if forced by Play deadlines, it gets its own gate pass and, where possible, its own update before the chapter.
- **Closed-test continuity:** the 12-testers/14-days requirement (35, new personal accounts) is a Chapter 1 launch gate; later chapters reuse closed track for G4 evidence without re-proving production access `[Verify]` current Play rules each cycle. ---

## 12. Chapter 1 must-not-paint-into-corner list

`[Proposal]` Decisions to make **now**, while Chapter 1 is the only chapter, because each is cheap now and a migration, rewrite, or broken promise later. Owner in brackets; NOT RUN until proven.

1. **Stable IDs everywhere, registry enforced** [56]: quests, flags, items, NPCs, sanctuaries, cells, pickups — no scene paths/node names in saves (20 §2). No chapter number in world IDs (§6).
2. **Save schema v1 + migration harness + goldens** [20/57]: mechanism proven with a test migration before Chapter 2 needs a real one (§5.5).
3. **Absent = default, additive-first design** [20/56]: new content must not require schema bumps by default (§5.2).
4. **Choice/flag semantics frozen once shipped** [13/20]: writers design Chapter 1 flags knowing Chapters 2–12 read them; flag registry documents owner + meaning + default.
5. **Chapter gating as data** [20]: ordered quest chain reads flags; no hard-coded "Chapter 1 build" assumptions (UI text, map bounds, sanctuary list, journal) that assume one chapter. UI must render chapter lists/recaps for N chapters from data.
6. **World structure extensible** [20/21]: cell manifest, region layer, sanctuary network designed for the continent, not Briarford-only; coordinate space compact (±2 km, 20 §8); shipped-region edits later are additive (§5.4).
7. **Shared asset library, no per-region copies** [41/20]: size + delta discipline (§4.2/§4.4) starts at Chapter 1 or never.
8. **Size accounting from the first AAB** [57/35]: compressed download, installed size, largest-files report in every milestone; §4 budgets judged on actuals, not estimates.
9. **Byte-stable shipped files** [41/57]: import settings, compression, paths frozen per asset class; churn is update size (§4.4).
10. **Balance as versioned data** [48/56]: canonical tables, `balance_version` in save from day one, no magic numbers in scenes/scripts that a chapter patch cannot reach.
11. **No future-chapter content in the Chapter 1 build** [35/27; topic 36 cut]: no unused dialogue, later-region assets, or ending data to datamine; strip debug menus. What ships is Chapter 1.
12. **Version identity visible** [35/27]: versionName in-game, in save envelope, in bug template (§9.1).
13. **Offline, account-free, no server dependency** [35/38]: chapter updates must not introduce one casually; any future online feature is a Neonyne decision with Data-safety re-opening (35 §7).
14. **Package/signing permanence** [35]: `com.eclipsia.game`, Play App Signing, upload key backed up — identity mistakes here orphan every installed save's update path.
15. **Target API / 16 KB headroom** [35]: API 36 from 2026-08-31, 16 KB page-size support; annual bumps planned as their own releases (§11), not chapter-release surprises.
16. **Regression segmentation** [57]: playthrough autotest built per-chapter with boundary checkpoints from Chapter 1, so Chapter 5 regression is affordable (§8.3).
17. **Recap/journal surfaces data-driven** [13]: "previously" recap generated from flags (§7.2) — retrofitting after Chapter 3 means Chapter 2 choices were never recorded in recap-usable form.
18. **Support/save-intake path** [27]: players can share a save file for bug reports safely (JSON, data-only — 20 §1); corpus intake process exists before the first save bug.
19. **Halt/hotfix rehearsal** [35]: staged rollout, halt, and fix-forward exercised on closed track before production Chapter 1 depends on them; first production release cannot be staged `[Sourced]` (35 §9), so Chapter 2 is the first staged chapter — rehearse accordingly.
20. **No chapter-skip, no expiry, no entitlement** (§2/§7): promises not made cannot be broken; features not built cannot strand saves. ---

## 13. QC gates (PASS / FAIL / NOT RUN / BLOCKED)
**Gates (2026-12-28): NOT RUN;** owner = roles/01 + roles/12; checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

58 verdict rules: frozen subject, pre-written criteria, maker ≠ checker, PASS bounded with NOT RUN listed. `[Proposal]` Chapter release gate table — every row reported, silence is not a verdict:

| Gate | PASS requires | FAIL example | Default today |
|---|---|---|---|
| U1 Save compatibility | = §11 G1 (owner gate, pointer only — merged cycle 6, no duplicate criterion) | — | DEFERRED (no shipped chapter) |
| U2 ID stability | Registry diff reviewed; no reuse; tombstones honoured | Renamed shipped ID without alias | NOT RUN |
| U3 Packaging/size | = §11 G2 (owner gate, pointer only) | — | DEFERRED until chapter AAB |
| U4 Chapter gating | §7.5 cases pass for new/returning/mid-chapter saves | Gate opens on version/date; fast-travel bypass | NOT RUN |
| U5 Regression | = §11 G3 (owner gate, pointer only) | — | DEFERRED until previous chapter exists |
| U6 Device/external | = §11 G4 (owner gate, pointer only) | — | BLOCKED on Neonyne go |
| U7 Rollout readiness | = §11 G5 (owner gate, pointer only) | — | DEFERRED until rollout |
| U8 Publish | = §11 G6 (owner gate, pointer only) | — | BLOCKED until Neonyne go |

U1/U3/U5–U8 are pointer rows to §11 G1–G6 (merged cycle 6; IDs kept, criteria live only in §11). NOT RUN blocks any "chapter ready" claim (48 §14 principle). BLOCKED names blocker + owner. A chapter may be content-complete (G0) while U1–U8 are NOT RUN — report both truths separately; never average them into a percentage. ---

## 14. Anti-patterns

- **Custom downloader / self-hosted PCK** to "save Play review time" — buys policy risk, hosting cost, and a second update system to secure and support (§3.3).
- **Building on-demand PAD before a size trigger** — permanent pack-state test matrix for a hypothetical (§3.2).
- **Save reset as update strategy** ("Chapter 2 needs a fresh start") — breaks the §5 contract and the §2.1 promise; if ever proposed, it is a Neonyne canon/trust decision announced before players invest, never discovered at update.
- **Renaming IDs/paths for tidiness** between chapters — every rename is a migration + delta-size cost (§4.4/§6).
- **Re-exporting all assets with new settings** in a chapter build — every player re-downloads the game (§4.4).
- **Shipping future-chapter assets early** "to save a later download" — datamined spoilers, install bloat, content that may be cut but cannot be unshipped (35/27).
- **Chapter-skip / default-choice starts** added as convenience (§7.4); **time-limited chapter content** (§2.4); **server- gated chapter availability** (§2.3).
- **Stealth balance changes** inside chapter updates (§9.3); balance hotfixes for non-exploits (48 §12).
- **Date-promising chapters** to players, then cutting regression/compatibility proof to hit the date (§11). Cut content, never proof (§0.7).
- **Hotfix scope creep** — content/balance/asset sweeps riding a fix (§10.2); **rollback fantasies** — planning as if affected players can be downgraded (§10.1).
- **Advising reinstall for save bugs** — deletes local saves (§10.3); **silent build replacement** (35/27).
- **Engine/target-API upgrade hidden in a chapter release** (§11); **two chapters in production in parallel** without disjoint scope + Neonyne direction [Canon].
- **Golden corpus edits to make tests pass** — goldens are evidence; changing one is a reviewed compatibility decision (57 §8), never a maker convenience.
- **Percentage-complete chapter claims** averaging content, compatibility, and device proof (§13). ---

## 15. Open decisions

For Neonyne / coordinator; defaults above are `[Proposal]` until decided. None blocks Chapter 1 work except where marked NOW.

1. **NOW:** Adopt §4 size budgets (esp. ≤200 MB Ch1 download target) or set different caps before asset production scales?
2. **NOW:** Confirm no chapter-skip / no entitlement / no expiry promises (§7.4, §12.20) as standing player-facing stance?
3. **NOW:** Closed-test save-reset policy: are external tester saves owed §5 compatibility into production, or reset with pre-announcement (35/27)? Decide before closed test starts.
4. Chapter cadence ambition (internal forecast only): chapters per year the studio aims for, given measured Ch1 unit cost — sizes regression/content planning (§8.3/§11), never published as dates.
5. PAD escalation trigger values (§4.3) and who owns the Gradle/Play Core integration if triggered (35/57 boundary)?
6. Recap depth: journal text only, or voiced/staged recap (55 owns staging; text dialogue only [Canon] — confirm recap stays text)?
7. New-game-plus / chapter replay: ever? If yes, its save-axis design must precede the chapter that introduces it (§7.5).
8. Post-Chapter-12 stance: fixes only, side chapters, or sequel package? Affects `2.0.0` reservation (§9.1) and support horizon — decide by Chapter 10, not Chapter 12 week.
9. Real-save intake consent/privacy wording (27/38) for corpus growth (§5.3).
10. Minimum Android version / ABI support across 12 chapters (35 open decision): dropping a device class mid-story strands its players' saves — any raise is a Neonyne decision with chapter-boundary timing. ---

## 16. Sources (accessed 2026-12-27; verbatim URLs)

- Sources: 16 pre-trim URL(s) (2026-12-27), not retained — re-verify before quoting (44).

## 17. Checklist — per chapter release (copy-ready)

**Before content lock**

- [ ] Chapter scope vs plan; cut order applied to content, not proof (§8/§11)
- [ ] New IDs registered; no chapter number in world IDs; registry diff clean (§6)
- [ ] Save-schema impact assessed: additive-only, or migration + goldens planned (§5.2)
- [ ] Balance changes listed with `balance_version` bump + patch-note text (§9.3)
- [ ] No future-chapter content/debug in build; spoiler sweep of UI/map/journal (§7.3)
**Compatibility & regression**

- [ ] Golden corpus: previous chapters green + new chapter goldens captured (8–12) (§5.3)
- [ ] Skipped-version upgrade tested (oldest production + previous chapter) (§5.2)
- [ ] Mid-quest / mid-region / gate-state cases tested (§5.4/§7.5)
- [ ] 57 milestone mode green; visual diffs independently reviewed; floors intact (§8)
- [ ] Balance anchors B7 PASS; previous chapters still in band (48)
- [ ] Exact AAB archived + SHA-256; target API/16 KB/signing verified; preset hash recorded
- [ ] Size report vs §4: download, delta, installed, largest files, owners named
- [ ] Fresh install + upgrade-over-previous on device; closed-track evidence (G4)
- [ ] Patch notes + in-game what-changed/recap ready (35/§7.2); support template version updated
- [ ] Halt criteria, halt owner, hotfix branch, comms draft ready (§10)
- [ ] Independent code QC verdict with NOT RUN list (§13); makers did not self-QC code
- [ ] **Neonyne explicit go for this upload + rollout** — no standing approval
- [ ] Staged holds observed; signals checked before each % increase (35 §9)
- [ ] ≥7-day watch; save-loss/crash reports triaged same-day (27)
- [ ] Escapes → new tests/goldens filed before next chapter (§8.3)
- [ ] Release report filed: versions (app/save/content/balance), sizes, evidence, decisions
- [ ] Milestone mirror to GitHub only if separately approved; never force-push [Canon]
