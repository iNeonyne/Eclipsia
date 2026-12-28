# 68 — Post-Launch Chapter Content Update Pipeline

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Summary card:** Post-launch chapter/content-update pipeline and save compatibility across chapters. 35 owns Play steps, 20 save format.
> **NOT RUN owner:** roles/01 + roles/12. **Unblock:** chapter-update dry run on a real build; every release step needs Neonyne go.

Researched 2026-12-27. Eclipsia: Blazium 0.9.149 / GDScript, 3D isometric, **mobile-only Android**, package
`com.eclipsia.game` [Canon], 12-chapter authored outline, chapter-by-chapter production. This file is the
engineering pipeline for shipping Chapter 2…12 (and hotfixes between them) to players who already have
Chapter 1 saves on their phones — without breaking those saves, bloating the download, or painting Chapter 1
into a corner. It authorises nothing: every push, release, APK/AAB upload and rollout step needs explicit
Neonyne approval; GitHub `iNeonyne/Eclipsia` is milestone mirror only, never force-push [Canon].

**Labels:** `[Canon]` Neonyne/studio-adopted truth · `[Sourced]` stated by a cited source (§16, verbatim
URLs) · `[Proposal]` Eclipsia rule or budget derived from sources — adopt, then validate · `[Verify]` must
be proven in Blazium 0.9.149 / Play Console / on device before claimed. Never quote a `[Proposal]` later as
a fact (44).

**Excluded, never re-propose** [Canon]: localization, accessibility, marketing, monetization. No
live-service revenue, season-pass, gacha or remote-config economy is designed here. "Content update" means
new authored chapters delivered as ordinary Play updates, free of any server dependency unless Neonyne
explicitly approves one.

**Boundaries — who owns what.** This Playbook owns: the chapter-update *delta* — save compatibility across
chapter releases, content-packaging choice (full AAB vs Play Asset Delivery vs PCK), update-size budgets,
chapter gating for returning/new players, per-chapter regression scope, update versioning, rollback/hotfix
shape, release-cadence gates, and the Chapter-1 decisions that must not foreclose Chapters 2–12. It does
**not** re-own: Play Console steps, signing, tracks, staged-rollout mechanics, target-API/16 KB/App Signing
compliance (**35** — target API 36 from 2026-08-31, AAB, new personal account 12 testers / 14 days live
there); save format, atomic writes, streaming cells (**20**); content schemas, stable-ID grammar, tombstones
(**56**); CI stages, goldens, count floors (**57**); QC verdict system (**58**); balance numbers and
patch-trust rules (**48**); roadmap/milestone gates (**10**); community/patch-note wording (**36**);
branching/backup/mirror (**37**). Where this file needs a number from an owner, the owner's wins
(BOUNDARIES). One summary line + link here, never a second table.
---

## 0. Verdict in one page

1. `[Proposal]` **Default delivery for every chapter: one full AAB update through Google Play.** No custom
   downloader, no self-hosted PCK, no CDN. Play delta-patches the update for the player (§3.1); the studio
   ships one artifact, tests one artifact, rolls out one artifact (35 §9 staged rollout). This is the only
   route that is free, policy-clean, offline-after-install, and proven reachable from a Godot-family export
   today.
2. `[Sourced]` Godot-family AAB export already uses Play Asset Delivery's **install-time** subset
   automatically — a single install-time pack, no dynamic-download support (§3.2). So "full AAB" and
   "install-time PAD" are not rivals at Chapter 1 scale; the AAB route inherits the large-size headroom.
3. `[Proposal]` **Fast-follow / on-demand PAD is a triggered escalation, not a starting architecture.** It
   needs a Gradle build + Play Core AssetPackManager integration that Blazium 0.9.149 does not provide out
   of the box `[Verify]`, plus runtime pack-state handling, failure UI, and a second test matrix. Adopt it
   only when a measured size trigger fires (§4.3), never on a forecast.
4. `[Proposal]` **PCK resource packs are an internal packaging tool, not a distribution channel.** A `.pck`
   may ride *inside* the AAB or an asset pack if that ever helps structure; downloading a PCK (which can
   contain scripts `[Sourced]` §3.3) from anywhere other than Play is rejected — policy risk, hosting cost,
   integrity and support burden, all to save bytes Play's delta patching already saves.
5. `[Canon+Proposal]` **Save compatibility is the product.** Versioned JSON envelope + migration chain +
   golden fixtures (20 §5) are kept and extended per chapter (§5): every shipped chapter boundary leaves
   permanent golden saves; every later build must load every earlier shipped save. A chapter update that
   orphans a Chapter 1 save is a ship-blocker, full stop.
6. `[Proposal]` **Chapter gating is data, not download state** (20 §4): all shipped chapters are in the
   install; the ordered main-quest chain + flags decide what is reachable. New players always start at
   Chapter 1; returning players resume exactly where they left, with a recap, never a forced restart or a
   chapter skip (§7).
7. `[Proposal]` **Regression scope grows monotonically and is budgeted like content** (§8): each chapter
   re-proves all previous chapters' main-quest paths, save migrations, and balance anchors through 57's
   pipeline. If regression cannot be afforded, the chapter is not ready — scope cuts come from new content,
   never from compatibility proof.
8. `[Proposal]` **Rollback does not exist; fix-forward does** (§10). Halt protects the not-yet-updated (35
   §9); affected players are rescued only by a higher-versionCode hotfix that also reads saves written by
   the bad build. Design every chapter release assuming the first 5% rollout cohort is the real test.
9. `[Proposal]` **Cadence is gate-driven, never date-driven** (§11): a chapter ships when its content,
   compatibility, regression, device and independent-QC gates pass and Neonyne approves — mirroring 10's
   milestone = state + evidence + decision. No promised interval between chapters is made to players (36
   owns wording); silence beats a missed date.
10. `[Proposal]` Chapter 1 must ship with the §12 must-not-paint list satisfied. Most chapter-update
    disasters are decided at Chapter 1 launch: unstable IDs, no golden saves, scene-path references,
    unversioned balance, no size accounting. §12 is therefore the highest-value section in this file *now*,
    before any Chapter 2 exists.

**Decision question:** how to add Chapters 2–12 to a live install (packaging, size, saves, gating, regression,
versioning, rollback, cadence) at zero recurring cost without breaking players, vs bespoke DLC infrastructure.
Kill threshold for the default: measured §4 budget breach — then §3.2 escalation, re-decided with evidence.
---

## 1. The shape of a chapter update

`[Canon]` Production is chapter-by-chapter: Chapter 1 fully ready (final-quality, independent QC, playtest +
device proof) before later chapters are built; Chapter 2 preparation only if waiting on art. `[Proposal]`
The update pipeline therefore assumes long gaps between chapter releases, a small returning-player base that
may skip several versions, and new players arriving at any chapter count. Four player cohorts must work on
every chapter release day:

| Cohort | State on update day | Pipeline obligation |
|---|---|---|
| Returning, finished last chapter | Save at chapter boundary, weeks/months old | Load, migrate, recap, new chapter opens from sanctuary (§7) |
| Returning, mid-chapter | Save mid-quest, possibly mid-region | Load, migrate, resume in place; new content must not invalidate current quest stage (§5.4) |
| Skipped versions | Installed build is 2+ chapters behind | Direct upgrade path tested; migrations chain across all intermediate schemas (§5.2) |
| Brand new | No save; installs the multi-chapter build | Starts Chapter 1; later-chapter content present but gated, unspoiled, not downloaded twice (§7.3) |

`[Proposal]` A fifth, invisible cohort: players who never update. They keep playing the old build offline
forever. Nothing in a chapter release may require them to update (no server check, no expiry), and support
answers must name the version they are on (36). Offline, account-free play is a feature (35 §9 kill-switch
note); chapter updates must not smuggle in a dependency that breaks it.

**What a chapter update contains** `[Proposal]`: new region/cells, quests/dialogue, enemies/bosses,
items/skills/forms if canon grants them, audio, UI surfaces, balance table revision (48), save-schema
migration if needed (20), content-schema migrations if needed (56), patch notes (36), and the regression
evidence pack (§8). What it must never contain: future-chapter secrets beyond the shipped chapter
(datamining is assumed — 36 §11.1: strip unused dialogue/future assets), debug menus, placeholder content
presented as final [Canon], or a silent balance rewrite (§9.3).
---

## 2. Reference games — take / adapt / reject

Benchmarked for *update engineering*, not monetization. Three references minimum per studio rule; a fourth
failure-shaped case is included because it teaches the opposite lesson.

### 2.1 Hades II major updates (Supergiant) — TAKE the save promise

- `[Sourced]` Supergiant stated during Early Access that existing save data was intended to transfer all the
  way to v1.0, with starting fresh left as the player's choice; major updates added regions/weapons as free
  automatic downloads with full patch notes (§16).
- **Take:** the explicit, public save-continuity promise across content updates, and patch notes that name
  what changed. Returning players plan around that promise; breaking it once costs more trust than any
  single chapter earns.
- **Adapt:** Eclipsia's chapters are sequential story, not roguelike runs — continuity means
  quest/flag/choice state, not just unlocks. The promise must therefore be stronger and tested harder (§5).
- **Reject:** Early-Access cadence expectations. Hades II could ship major updates to a paying EA audience
  expecting change; Eclipsia Chapter 1 players bought/received a finished chapter. Balance and content
  changes between chapters follow 48 §12 trust rules, not EA norms.

### 2.2 Life is Strange episodic chapters — TAKE carry-over, REJECT entitlement splitting

- `[Sourced]` Episodic releases carried choices/progress episode to episode on one continuing save; later
  chapter content arrived as an update/download and saves carried over, with the game confirming import on
  first open (§16).
- **Take:** one continuing save across chapters; choices recorded once, honoured later; an explicit "your
  save was carried over" confirmation moment instead of silent migration (§7.2).
- **Adapt:** Eclipsia is one open connected world (20), not discrete episode scenes — carry-over includes
  world deltas, sanctuary discovery, cell state. The confirmation UI is cheap; the state surface behind it
  is the work (§5).
- **Reject:** per-episode purchase/entitlement splitting and separate standalone chapter programs.
  `[Proposal]` One package (`com.eclipsia.game`), one install, chapters gated by story state. Entitlement
  checks are a failure mode (wrong edition, wrong account, locked chapter the player finished) bought for
  zero benefit under the excluded-monetization rule.

### 2.3 Another Eden chapter updates (mobile RPG) — ADAPT catch-up, REJECT the machinery

- `[Sourced]` Long-running mobile story RPG adding main-story chapters over years; new/returning players
  face a large backlog, addressed with catch-up campaigns (faster XP/materials) and feature unlocks tied to
  chapter milestones; updates require app version bumps plus additional in-game data downloads (§16).
- **Take:** the backlog problem is real and must be designed for (§7.4): a player arriving at Chapter 7 must
  not face seven chapters of grind tuned for veterans, and feature unlocks should be legible from the
  chapter structure.
- **Adapt:** catch-up as *pacing* (48/19 own numbers: main-quest-only route stays in band, no mandatory
  grind), not as time-limited campaigns. Eclipsia has no server clock and no campaign calendar; anything
  time-limited would punish exactly the returning player it claims to help.
- **Reject:** in-game data-download step after the store update (second progress bar, second failure mode,
  title-screen re-downloads), account/transfer-ID save machinery, and any server-gated chapter availability.
  `[Proposal]` One Play update = playable chapter. If it is not in the AAB, it is not in the chapter.

### 2.4 Sky: Children of the Light seasons — REJECT as a model, keep one warning

- `[Sourced]` Seasonal content rotations on a multi-GB install with online/account progress (§16).
- **Reject:** seasons, rotating availability, online requirement, account-linked progress. Eclipsia chapters
  are permanent authored story; content that expires contradicts the 12-chapter outline [Canon] and the
  offline stance.
- **Keep the warning:** install size creep is how a story game becomes a storage decision on the player's
  phone. §4 budgets exist so Eclipsia never asks a player to delete another game to keep Chapter 9.
---

## 3. Content packaging options

Three candidate routes, judged on cost (free-only [Canon]), policy, Blazium reality, player experience, and
failure modes.

### 3.1 Option A — Full AAB update (DEFAULT)

`[Proposal]` Every chapter ships as a new AAB (35 §3 pipeline), staged rollout (35 §9), same package, higher
versionCode.

- `[Sourced]` Play size limits are on compressed download size: base module 500 MB, each feature module 500
  MB, each asset pack 1.5 GB, modules + install-time packs cumulative 4 GB, on-demand + fast-follow packs
  cumulative 30 GB, whole app 34 GB, max 100 asset packs; apps over 200 MB show mobile-data users a
  non-blocking size dialog (§16). Chapter-scale content fits these ceilings with orders of magnitude to
  spare if §4 budgets hold.
- `[Sourced]` Play delta-patches updates: only changes are downloaded and merged; file-by-file patching
  historically made updates on average ~65% smaller than the full app (§16). The player does **not**
  re-download Chapters 1–6 to get Chapter 7 — provided unchanged files stay byte-stable (§4.4, the hidden
  discipline this option demands).
- Costs: zero hosting, zero bandwidth, zero server. Update integrity, resume, and delivery are Play's
  problem.
- Risks: whole-game regression surface per release (§8 — but that surface exists under every option; AAB
  merely refuses to hide it); review/policy check per update (35 owns); a bad build reaches the rollout
  cohort before halt (§10). No per-chapter opt-out: a player who updates gets all shipped chapters (gated by
  story, §7) — acceptable, and simpler to support.
- `[Verify]` Blazium 0.9.149 AAB export with Gradle build template, target API 36, 16 KB alignment — 35's
  pipeline proof, owed before Chapter 1 launch, re-proven each chapter (§11 gate G2).

### 3.2 Option B — Play Asset Delivery fast-follow / on-demand (ESCALATION ONLY)

`[Sourced]` PAD delivers asset packs (non-code content: textures, materials, sounds) hosted by Play at no
additional cost, in three modes: install-time (with the install, served as split APKs), fast-follow
(auto-downloads right after install, app may start first), on-demand (downloaded when the running app
requests it, expanded into internal storage, located via Play Core API). Play delta-patches packs on update;
previously downloaded fast-follow/ on-demand packs are invalidated and patched during the app update (§16).

- `[Sourced]` Godot-family support is partial: the merged PAD work creates a single **install-time** pack
  automatically on AAB export and explicitly does not add dynamically downloaded packs; community report
  confirms large AAB installs work this way in Godot 4.2 (§16). `[Verify]` in Blazium 0.9.149: export a >500
  MB test AAB, inspect bundle structure, install from internal track (35 gate).
- Therefore fast-follow/on-demand in Eclipsia means: Gradle build (57 currently keeps Gradle off for debug
  APKs; 35 owns release Gradle), custom asset-pack modules per chapter, Play Core AssetPackManager
  integration via Android plugin/GDExtension, runtime state machine (not-downloaded / downloading /
  completed / failed / insufficient-storage), progress UI, offline behaviour, and testing every pack state ×
  save state combination.
- Player benefit is real but narrow: smaller initial install; later chapters download only when reached.
  Player cost is also real: a chapter that is "released" but not yet downloaded, download failure at the
  story gate, storage-full dead ends mid-quest, and support questions ("where is Chapter 5?") that Option A
  cannot produce.
- `[Proposal]` **Trigger to re-decide** (any one, measured, not forecast): compressed install download would
  exceed §4 hard cap; cumulative installed size would exceed §4 cap before Chapter 12 at current per-chapter
  cost; or a single chapter's assets cannot fit install-time limits. Until a trigger fires, PAD dynamic
  modes are a named non-goal — building them "for later" spends Chapter 1 time on Chapter 9's hypothetical
  problem and adds a permanent test matrix.
- If triggered: one pack per chapter (`chapter_02`, …), on-demand requested at the previous chapter's ending
  sanctuary (prefetch while the player reads/recaps), never mid-combat; base install always contains Chapter
  1 + all code + all save/migration logic; pack absence degrades to "chapter not downloaded yet" UI, never a
  crash or a blocked save load. Scripts/code never live solely in a pack (packs are non-code `[Sourced]`);
  chapter logic ships in the base AAB, gated by flags, assets follow.

### 3.3 Option C — Downloaded PCK resource packs (REJECTED as distribution)

`[Sourced]` Godot resource packs (`.pck`/ZIP, `--export-pack`, `ProjectSettings.load_resource_pack()`) can
contain scripts, scenes, shaders, models, textures, audio; same-path files replace earlier ones by default
(load order matters; `replace_files=false` opts out); packs must load as early as possible (first autoload
`_init()`) or preloaded scenes miss them (§16).

- As *distribution*: the studio would host files (cost or fragile free hosting), build a downloader with
  resume/integrity/version negotiation, and answer for every partial-download state.
- `[Sourced]` Play policy: an app may not modify/replace/update itself by any method other than Play's
  update mechanism, and may not download executable code (dex/JAR/.so named) from outside Play; interpreted
  code in a VM/interpreter is excepted but must not enable policy violations (§16). A PCK containing
  GDScript is at best a grey area against that text and at worst a rejection/ removal risk discovered after
  players depend on it. `[Proposal]` Do not bet the game's listing on an interpretation.
- Security mirror of 20 §1: never load executable-bearing content from writable storage as a routine path. A
  downloaded PCK is code execution by design; signature verification would be mandatory and still leaves the
  policy question.
- `[Proposal]` Permitted PCK uses: internal structure inside the AAB (e.g. `--export-pack` smoke in 57 stage
  8 already uses this), local test fixtures, and — if Option B ever triggers — as the payload format inside
  a Play-delivered asset pack, data/assets only, loaded with `replace_files=false` unless a patch override
  is the explicit, reviewed intent. `[Verify]` pack load timing and cache behaviour in Blazium before any
  such use.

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

All numbers `[Proposal]`, starting budgets to replace with measured Chapter 1 actuals; stricter owner budget
wins interim (BOUNDARIES). Measure compressed download size as Play Console calculates it, not raw `.aab`
size `[Sourced]` (§16); 57 stage 8/10 already records pack and APK sizes — extend the report, don't invent a
second tool.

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

Rationale: 200 MB is the sourced mobile-data dialog threshold — crossing it is a player-acquisition cost,
not a hard limit, so it is a target with a named decision, not a silent drift. Per-chapter caps force the
asset discipline 41 owns (texture compression, shared libraries, proxy/LOD) to be exercised per chapter
instead of discovered at Chapter 10. Installed-size caps protect low-storage phones; a story game that
evicts itself for space loses the player permanently.

### 4.2 Where chapter bytes go — accounting, not vibes

`[Proposal]` Every chapter release report (57 milestone mode + 35 §3 archive) records, per chapter and
cumulative: compressed download size, installed size, delta size vs previous production build (Play Console
estimate `[Verify]` where available), and a top-20 largest-files list with owner. Growth without a named
owner file is a defect. Audio and textures are expected dominators; uncompressed audio, duplicate shared
assets per region, and baked-per-cell copies of shared-library content (20 §8) are the usual leaks. Chapter
content must reuse the shared library — copying Briarford's kit into every region multiplies both install
size and delta size when the kit is patched.

### 4.3 Escalation trigger (restated as measurement)

`[Proposal]` Option B (§3.2) is re-decided only when a measured number crosses a ship-block row above, or
when two consecutive chapters cross review triggers with no asset-side remedy. The re-decision is a Neonyne
gate with the size report as evidence — not an engineering fait accompli.

### 4.4 Delta-friendliness discipline

`[Sourced]` Play patches file-by-file on uncompressed content; renames/reordering cost full entries, and
unchanged files patch to near-zero (§16). `[Proposal]` Therefore, between chapter releases:

- Do not rename/move shipped resource paths casually. Path churn is update size. Moves follow 56 §4.2 (ID
  stable, index regenerated) and are batched, justified, and reported in the size delta.
- Do not re-export/recompress unchanged assets with new settings in a chapter build. A texture-format
  improvement that touches every file makes every player re-download the game; schedule such sweeps
  deliberately, announce the large update (36), or don't do them.
- Keep import settings stable per asset class (41 owns); record preset hashes per release (35 §3) so delta
  surprises are explainable.
- Hotfix branches change the minimum files (§10.2); a hotfix that rebuilds the world is a release, with
  release gates.
---

## 5. Save compatibility across chapters

20 owns format/mechanics; this section owns the *cross-release contract* — what a Chapter N build owes a
Chapter M save (M < N).

### 5.1 The contract

`[Proposal]`, non-negotiable per chapter release:

1. **Every shipped save loads.** Any save written by any production build (and any closed-test build that
   reached external testers, unless a reset was announced before they played — 36 §9) loads in the new
   build, migrates, and is playable. No exceptions for "old" chapters; a Chapter 1 save opened after Chapter
   12 ships is a supported path, tested (§5.3).
2. **Migration is forward-only and lossless-or-explained.** Fields are added with defaults (absent =
   default, 20 §2), transformed by pure migration functions (20 §5), or — if content was cut — mapped to a
   successor/tombstone (56 §4.3) with the player-visible effect named in patch notes. Silent loss of
   progress, items, choices, or unlocks is a ship-blocker.
3. **Newer save, older build refuses cleanly** (20 §5): clear "update the game" message, file untouched,
   autosave never clobbers it. This protects downgrade/reinstall and the §10 halt scenario.
4. **Pre-migration backup kept** (20 §5–6): first write after migration preserves the pre-migration file; a
   bad migration is recoverable for one generation, and support can ask for the quarantined/backup file (36
   intake).
5. **Choices are forever.** Story flags/choice records from Chapter 1 keep their meaning in Chapter 12 (20
   §4, 56 §4). Writers may revise future canon [Canon]; they may not reinterpret a recorded player choice
   into a different choice.

### 5.2 Version axes — keep them separate

`[Proposal]` Four independent counters; confusing them is the classic chapter-update bug:

| Axis | Owner | Bumps when | Stored where |
|---|---|---|---|
| `versionCode` / `versionName` | 35 §8 | Every upload | AAB manifest; save envelope `game_version` (diagnostic) |
| Save `schema_version` | 20 §5 | Breaking save shape/semantics only | Save envelope |
| Content schema versions (per kind) | 56 §5 | Breaking content-data change | Content files; migrated offline, never at runtime |
| `balance_version` | 48 §12 | Any tuning change | Save, telemetry, patch notes |

Additive content (new quest, new flag, new item) bumps **none** of the schema axes — defaults carry old
saves. A chapter that bumps save schema must justify why additive design failed; schema bumps are reviewed
like API breaks, because they are.

Skipped-version upgrades: migrations chain v1→v2→…→vN in memory (20 §5), so a player jumping Chapter 2 →
Chapter 7 runs every intermediate migration. `[Proposal]` Test the chain end-to-end from the oldest shipped
schema, not only step-by-step: individually correct migrations can compose into an illegal state (quest
stage renamed twice, item mapped to a since-tombstoned successor).

### 5.3 Migration goldens — the permanent corpus

`[Proposal]` extending 20 §5 / 57 §8 (goldens committed, reviewed, never auto-updated; maker never
self-approves a golden change):

- **Capture points per chapter:** fresh start, mid-chapter (each main-quest stage boundary at least once),
  chapter-end boundary save, 100%-side-content save, death/respawn state, every difficulty preset, each
  weapon form unlocked/equipped. Minimum `[Proposal]`: 8–12 goldens per shipped chapter, named
  `golden_ch<NN>_<point>_schema<v>.json`, captured from the actual production-candidate build — never
  hand-authored to look right.
- **Corpus is append-only.** Goldens from shipped chapters are never edited or deleted (deletion rules
  [Canon] do not apply to compatibility evidence; they are small JSON). A golden that no longer loads is a
  failing test, not a stale fixture.
- **CI assertion per golden** (57 stage 6): load → migrate → validate invariants (quest states legal,
  sanctuary known, inventory non-negative, flags typed, position resolvable or sanctuary fallback — 20 §3) →
  re-save → reload → state equal. Plus semantic assertions a schema check cannot make: completed chapters
  stay completed, choices intact, unlocks present, chapter gate state correct for that save's progress.
- **Count floor** (57 §8): golden count is a floored metric; a chapter release that adds no goldens fails
  review, and lowering the floor needs the named-deletion ticket 57 requires.
- **Real-save intake:** with player consent via 36 support flow, anonymised real saves that exposed bugs
  join the corpus (scrubbed, renamed). Synthetic goldens prove the paths we imagined; real saves prove the
  paths players took.

### 5.4 Mid-quest and world-state hazards

Chapter content lands in a world the player may be standing in. `[Proposal]` Per chapter, explicitly review:

- **Quest stage surgery:** splitting/merging/renaming a shipped quest stage is a save-schema event (20 §5).
  Prefer adding stages after shipped ones; if surgery is unavoidable, migration maps every old stage to a
  legal new stage and goldens cover saves sitting on each affected stage.
- **Region changes under the player:** new cells, moved NPCs, changed sanctuary placement, re-routed roads
  in shipped regions. Saved position must resolve (cell ID + offset, 20 §3) or fall back to last sanctuary
  with a plain-language notice — never spawn inside geometry or an unloaded cell (20 §7/§12 verify step).
  `[Proposal]` Prefer additive world change in shipped regions; destructive edits to Chapter 1 geography in
  Chapter 5 need a migration story for saves standing there.
- **NPC/companion state:** characters who move, die, or change role between chapters (canon arcs) —
  per-character save state (20 §3) must reconcile with new chapter defaults; a character the player never
  met must not be treated as met, and vice versa.
- **Inventory/economy:** removed items map to successor or compensation (48 §12 refund principle); currency
  conversions are migration functions with goldens, announced in patch notes.
- **Difficulty/assist settings** live outside slots (20 §1) and survive updates untouched; a chapter must
  not reset settings as a side effect of migration.

### 5.5 What Chapter 1 must already prove

`[Proposal]` Before Chapter 1 production: schema v1 locked with ID registry (20 workflow), migration chain
harness running with a deliberate v1→v2 test migration (even if v2 never ships — prove the mechanism before
it is load-bearing), golden corpus seeded from closed-test builds, future-version refusal tested, corruption
recovery drilled (20 Testing). Chapter 2 is the first real test; Chapter 1 is when the test rig is built.
NOT RUN status for each is reported honestly until run (§13).
---

## 6. Data ID stability across chapters

56 owns grammar/rename/tombstone mechanics (§4 there); the chapter-update obligations are:

- `[Proposal]` **IDs shipped in a chapter are permanent API.** Quest, flag, item, enemy, NPC, POI,
  sanctuary, cell, dialogue IDs referenced by saves or other content never change meaning and are never
  reused (56 §4.2 banned row). Display names are free; IDs are not.
- `[Proposal]` **No chapter number in IDs that must survive chapters** (56 §4.1): Briarford, its NPCs and
  sanctuaries exist after Chapter 1. Chapter-scoped quest/flag IDs may carry the chapter; world IDs must
  not, or Chapter 7 content will either lie in its IDs or force a migration.
- `[Proposal]` **Alias/tombstone registry is shipped content**, append-only, validated in CI (56 §4.3): new
  references to tombstoned IDs fail; aliases resolve old saves only. Each chapter release diffs the registry
  — a chapter that renames shipped IDs without registry entries fails the gate.
- `[Proposal]` **Registry diff as release evidence:** chapter report lists IDs added / aliased / tombstoned
  counts. A surprising tombstone count in a content chapter is a review trigger (what shipped content just
  died, and whose save references it?).
- ResourceUIDs keep engine references across file moves but do not replace content IDs (56 §4.3) `[Verify]`
  Blazium headless UID behaviour when agents move files via shell.
---

## 7. Chapter gating — returning and new players

20 §4: gating is data (flags/quest state), diegetic gates read the same state, streaming never decides quest
availability.

### 7.1 Returning player, finished previous chapter

`[Proposal]` On first launch after update: save loads/migrates → carry-over confirmation (§7.2) → spawn at
last sanctuary (or saved position if safe, §5.4) → new chapter hook presented in-world (quest becomes
available; marker/compass per 46) + journal recap entry. No forced cutscene before control returns; the
player may ignore the new chapter and keep exploring shipped regions — side content, sanctuaries and fast
travel from earlier chapters remain fully functional. Chapter availability must never lock previously open
world content.

### 7.2 Recap — the returning-player contract

`[Proposal]` Every chapter release ships:

- **"Previously" recap:** short journal/codex entry (13 owns surfaces) summarising story state *as this save
  recorded it* (choices made, characters met) — generated from flags, not a generic trailer text. Skippable,
  re-readable.
- **Controls/systems refresher:** optional, diegetic where possible (sanctuary training, journal), covering
  only systems the new chapter assumes. Returning after months, the player has forgotten the dash-cancel;
  the game must not punish that in the first fight (34 owns difficulty bands; first encounter of a chapter
  is a re-onboarding encounter `[Proposal]`).
- **What changed notice:** patch-note summary in-game (balance changes affecting their build named, §9.3;
  new chapter entry point; known issues). Plain words, spoiler-free (36 §9).

### 7.3 New player in a multi-chapter build

`[Proposal]` Starts Chapter 1 exactly as Chapter 1 players did: same tutorial (33), same gating, later
regions present in the install but diegetically gated (blocked pass, hostile band, ordered quest chain
[Canon]) and unspoiled — map/journal/UI must not leak later-chapter names, bosses, or twists (36 §11 spoiler
taxonomy applied to UI). Install size is the only tax new players pay for shipped chapters, which is why §4
caps matter. No "skip to latest chapter" at launch of any chapter; see §7.4 for the only sanctioned catch-up
shape.

### 7.4 Catch-up without skipping story

`[Proposal]` Backlog is pacing, not access (adapted §2.3):

- Main-quest-only route through shipped chapters stays in band without side grind at every chapter boundary
  (48 B3/B7 gates); re-verify per chapter, because new systems (forms, skills) change old-chapter clear
  speed.
- Power curve must not strand a returning mid-chapter save under-band after balance changes (48 §12) or
  over-band into triviality that breaks story beats.
- `[Proposal]` A chapter-skip / story-so-far start is a **Neonyne canon/identity decision**, not an
  engineering convenience: choices are the save's substance (§5.1.5); a skip must invent default choices,
  which rewrites the player's story. Default answer: no skip. Revisit only with evidence (support/feedback
  via 36) that backlog, not difficulty, is blocking players — and then as a designed feature with
  default-choice disclosure, never a debug menu shipped by accident.

### 7.5 Gating failure modes to test

`[Proposal]` Per chapter (57 playthrough stage + QC): gate opens exactly on previous-chapter completion flag
(not on download, version, or date); gate stays closed for mid-previous-chapter saves; fast travel cannot
bypass a story gate into unshipped- for-this-save content (sanctuary discovery state is save data);
death/respawn cannot strand the player on the wrong side of a one-way gate; new-game-plus or replay
features, if ever added, are separate save axes and must not corrupt chapter state `[Verify]` — none assumed
here.
---

## 8. Regression scope per chapter

57 owns pipeline mechanics (stages 0–11, modes, floors, goldens); 58 owns verdicts. This section owns *what
scope a chapter release must re-prove* — the scope grows with shipped chapters and is planned, not
improvised at freeze.

### 8.1 Always (every chapter + every hotfix)

`[Proposal]`

- 57 default mode green on the release candidate; milestone mode (visual + debug APK + clean-room) before
  any Neonyne approval ask. Device stage only with per-run Neonyne go (57 §11) — otherwise device = NOT RUN,
  stated.
- Save goldens: full corpus (§5.3) load/migrate/invariants.
- Content validation: 56 layers L2–L3 (schema, references, canon locks, tombstone rules, pack smoke).
- Balance anchors: 48 B7 chapter acceptance — previous chapters' anchors still in band after new additions.
- Size report vs §4 budgets; delta-size explanation.
- Fresh install + upgrade-over-previous-production install test (35 §3 step 5), including skipped-version
  upgrade (§5.2) from the oldest production build still plausibly installed `[Proposal]`: at minimum
  previous chapter and Chapter 1 builds.

### 8.2 Per-chapter additions (cumulative)

| Scope item | Ch2 release | Ch5 release | Ch12 release |
|---|---|---|---|
| Main-quest autotest route | Ch1+Ch2 | Ch1–Ch5 | Ch1–Ch12 (segmented, §8.3) |
| Golden saves asserted | Ch1+Ch2 corpus | Ch1–Ch5 corpus | Full corpus |
| Boss/encounter anchors | Ch1–2 bosses | All shipped bosses | All shipped bosses |
| Sanctuary/fast-travel pairs | All shipped | All shipped (sampled pairs + all new) | Sampled + all new `[Proposal]` |
| Traversal soak (20 Testing) | Shipped regions | New region + border crossings to old | New region + crossings |
| Visual goldens (57 stage 9) | Changed rigs + Ch1 hero rigs | Changed + hero rigs per region | Changed + hero rigs |

`[Proposal]` Sampling is allowed only where 58 allows it: homogeneous, proven-pipeline checks. Save
migration, quest-gate logic, and balance anchors are never sampled — they are the compatibility contract.

### 8.3 Keeping regression affordable

Regression cost grows ~linearly with chapters; agent time is the budget. `[Proposal]`:

- **Segment the playthrough autotest per chapter** with checkpoint saves at boundaries (goldens double as
  entry points), so a Chapter 9 change re-runs Chapter 9 segment + boundary assertions + full save corpus,
  while milestone mode runs the full chain. Segment entry from golden saves also proves mid-story entry
  states continuously.
- **Deterministic, seeded, headless first** (57/40): anything provable without rendering or device is proven
  there, every time. Device/visual proof is reserved for what only it can prove (58 evidence order) and is
  explicitly NOT RUN otherwise.
- **Flake discipline** (57 §8): quarantine with expiry, never rerun-until-green. A chapter release on a
  quarantined compatibility test is BLOCKED, not PASS-with-note.
- **Regression budget in the chapter plan** (10): estimate from previous chapter actuals (×1.5 familiar-work
  heuristic, 10 §4), named owner, cut order protects regression last (§0.7).
- **Escape feedback** (58 §15): every post-release defect that regression should have caught adds a
  test/golden before the next chapter; repeat escapes change the gate, not just the code.

### 8.4 Independent QC

`[Canon]` Makers never self-QC substantial work. `[Proposal]` Chapter release QC (58): frozen RC +
pre-written criteria (§13 gates), checker re-runs 57 default + goldens itself, inspects visual diffs,
verifies size/save evidence from artefacts — not from the maker's report. PASS is bounded: build, criteria,
evidence, NOT RUN list (device, listening, identity, publish remain Neonyne gates).
---

## 9. Versioning scheme

35 §8 owns mechanics; this section fixes the chapter mapping so players, support, and saves all read the
same story.

### 9.1 versionName / versionCode

`[Proposal]` reconciling 35 §8 (`MAJOR*10000 + MINOR*100 + PATCH`):

| Release | versionName | versionCode | Meaning |
|---|---|---|---|
| Closed test builds | `0.1.0`…`0.9.x` | 100…9xx | Pre-production; save reset only if pre-announced (36) |
| Chapter 1 production | `1.0.0` | 10000 | First public chapter |
| Chapter 1 hotfixes | `1.0.1`, `1.0.2`… | 10001, 10002… | Fix-forward only (§10) |
| Chapter 2 | `1.1.0` | 10100 | MINOR = chapter − 1 |
| Chapter N | `1.(N-1).0` | `10000 + (N-1)*100` | … |
| Chapter 12 | `1.11.0` | 11100 | Final outlined chapter |
| Post-Ch12 fixes/content | `1.11.x` / `1.12.0`+ | continuing | Only by Neonyne decision |
| Breaking relaunch (if ever) | `2.0.0` | 20000 | Neonyne identity gate; save contract §5 still applies |

Rules `[Proposal]`: versionCode strictly increases, never reused, one code per AAB (35); PATCH resets on
MINOR bump; hotfix on an older chapter branch still takes the next code above *current production* (codes
are global, not per-branch — a `1.0.3` fix after `1.1.0` shipped is impossible as a downgrade path; fixes
land on latest, §10.2). versionName is shown in-game (title/ settings) and in every bug report template (36
§6) — "which build?" must always be answerable. Save envelope records `game_version` + `balance_version` +
`schema_version` (§5.2) so a shared save identifies its origin build.

### 9.2 Content and balance versions

`[Proposal]` `content_version` = highest chapter shipped in the build (integer, in build metadata + release
report; not a player gate — flags gate, §7). `balance_version` per 48 §12 (`bal-YYYY.MM.N`), bumped on any
tuning change including hotfixes, embedded in save/telemetry/patch notes. A chapter release with tuning
changes but no balance_version bump fails review; a balance-only hotfix is legal and named as such.

### 9.3 Balance patch trust (48 link)

48 §12 governs; chapter-update obligations `[Proposal]`: tuning batched with chapter releases, hotfix only
for exploits/ soft-locks; every change old→new + why + expected effect in patch notes (36 wording); existing
builds remain legal, removed/ nerfed nodes auto-refund + free respec; no remote-config tuning (offline story
game); never strand a mid-chapter save under-band. Stealth tuning in a chapter update is a trust defect even
if the numbers improve — returning players compare against memory.
---

## 10. Rollback and hotfix

35 §9 owns rollout mechanics; this section owns chapter-specific failure shape.

### 10.1 Rollback reality

`[Sourced]` Staged rollout is updates-only; halting stops new recipients, existing recipients keep the
build; Android will not install a lower versionCode over a higher one (§16; 35 §9). `[Proposal]`
Consequences designed-in, not discovered:

- **First cohort is the test.** Chapter releases stage 5% → 20% → 50% → 100% with ≥24 h holds (35 §9 table),
  advancing only on clean crash/ANR/save-loss signals. Small install base: hold longer, weight closed-track
  evidence (35 caveat).
- **Halt criteria written before rollout** `[Proposal]`: any confirmed save-loss/migration failure,
  chapter-gate soft-lock, crash cluster on chapter entry, or size/delta anomaly → halt first, diagnose
  second. Halt authority and Neonyne notification path named in the release ticket; halting is not a publish
  decision needing a meeting.
- **Saves written by the bad build are the hard case.** The hotfix must load them (§5.1.1 applies to bad
  builds too): if the bad build wrote schema v5, the hotfix reads v5 even if it reverts the feature that
  needed v5. Never ship a hotfix whose only save path is "start over".
- Previous good AAB archived with checksums (35 §3) for halt-substitution and diffing; rebuilding it later
  is not identical and not a plan.

### 10.2 Hotfix discipline

`[Proposal]` Branch from release tag (37: `release/<version>`, short-lived, merged back); minimal fix only;
versionCode next above production; internal-track smoke → closed quick check if time → staged from 5%
(faster only with Neonyne go + stated risk, 35 §9). Mandatory hotfix tests: reproduction case, save-compat
both directions (pre-bad save, bad-build save), chapter-gate state, size delta within §4 hotfix budget. No
content additions, no balance sweeps, no asset re-exports in a hotfix (§4.4). If the fix needs a save
migration, it is a release, not a hotfix — gates re-apply.

### 10.3 Communication

36 owns wording; `[Proposal]` obligations: halt/hotfix announced promptly with version numbers, who is
affected, save safety statement ("your save is safe / do not delete the app" as applicable — uninstall
deletes local saves; never advise reinstall as a first resort for a save bug), and next update timing.
Silent replacement of a build destroys repro trust (36 §9.3).
---

## 11. Release cadence gates

10 owns roadmap/milestones; 35 owns Play steps. `[Proposal]` Chapter release = milestone with state +
evidence + decision (10 §1), passing these gates in order. No gate is waived by schedule pressure; a failed
gate moves the chapter, not the bar.

| Gate | Question | Evidence | Owner / approver |
|---|---|---|---|
| G0 Chapter content complete | Is the chapter final-quality, no placeholders [Canon]? | Content inventory vs plan, independent QC PASS (58) | Lead / QC |
| G1 Compatibility | Do all shipped saves load/migrate/play? | Golden corpus green (§5.3), registry diff (§6), skipped-version upgrade test | Integrator / QC |
| G2 Build & size | Is the exact AAB shippable and within budget? | 57 milestone report, size report (§4), target API 36 / 16 KB / signing verified (35) | Release (35) |
| G3 Regression | Do previous chapters still work? | §8 scope green, balance anchors (48 B7), visual diffs reviewed | QC (58) |
| G4 External test | Did real players on real devices play it? | Closed track evidence (35/36); device verdict Neonyne gate | Neonyne |
| G5 Rollout readiness | Can we halt/fix/communicate? | Halt criteria, hotfix branch, patch notes, support template updated | Coordinator |
| G6 Publish | Ship it? | G0–G5 evidence pack | **Neonyne explicit go** |

Cadence rules `[Proposal]`:

- **No public date promises** for chapters (36 wording). Internal forecasts use measured unit cost from the
  previous chapter (10 §3–4: slice velocity, ×1.5–2 planning-fallacy buffer) and are labelled forecast,
  never commitment.
- **One chapter in flight.** Next chapter production starts after previous chapter G6 + post-release watch
  (35: ≥7 days vitals/ review monitoring) + escape retro (§8.3), except disjoint preparation Neonyne directs
  [Canon Ch2-prep rule generalised]. Parallel chapters multiply regression/merge surface (37) for speed the
  pipeline cannot verify.
- **Freeze discipline** (10 alpha/beta): feature lock → content lock → RC. New systems land early in a
  chapter cycle or wait for the next; a system added at RC invalidates G1/G3 evidence.
- **Engine/tool upgrades are their own release.** Blazium version bump, renderer change, target-API bump
  (annual Play requirement — 35 §2 re-verify each cycle), or Gradle/template change never rides silently
  inside a chapter release; if forced by Play deadlines, it gets its own gate pass and, where possible, its
  own update before the chapter.
- **Closed-test continuity:** the 12-testers/14-days requirement (35, new personal accounts) is a Chapter 1
  launch gate; later chapters reuse closed track for G4 evidence without re-proving production access
  `[Verify]` current Play rules each cycle.
---

## 12. Chapter 1 must-not-paint-into-corner list

`[Proposal]` Decisions to make **now**, while Chapter 1 is the only chapter, because each is cheap now and a
migration, rewrite, or broken promise later. Owner in brackets; NOT RUN until proven.

1. **Stable IDs everywhere, registry enforced** [56]: quests, flags, items, NPCs, sanctuaries, cells,
   pickups — no scene paths/node names in saves (20 §2). No chapter number in world IDs (§6).
2. **Save schema v1 + migration harness + goldens** [20/57]: mechanism proven with a test migration before
   Chapter 2 needs a real one (§5.5).
3. **Absent = default, additive-first design** [20/56]: new content must not require schema bumps by default
   (§5.2).
4. **Choice/flag semantics frozen once shipped** [13/20]: writers design Chapter 1 flags knowing Chapters
   2–12 read them; flag registry documents owner + meaning + default.
5. **Chapter gating as data** [20]: ordered quest chain reads flags; no hard-coded "Chapter 1 build"
   assumptions (UI text, map bounds, sanctuary list, journal) that assume one chapter. UI must render
   chapter lists/recaps for N chapters from data.
6. **World structure extensible** [20/21]: cell manifest, region layer, sanctuary network designed for the
   continent, not Briarford-only; coordinate space compact (±2 km, 20 §8); shipped-region edits later are
   additive (§5.4).
7. **Shared asset library, no per-region copies** [41/20]: size + delta discipline (§4.2/§4.4) starts at
   Chapter 1 or never.
8. **Size accounting from the first AAB** [57/35]: compressed download, installed size, largest-files report
   in every milestone; §4 budgets judged on actuals, not estimates.
9. **Byte-stable shipped files** [41/57]: import settings, compression, paths frozen per asset class; churn
   is update size (§4.4).
10. **Balance as versioned data** [48/56]: canonical tables, `balance_version` in save from day one, no
    magic numbers in scenes/scripts that a chapter patch cannot reach.
11. **No future-chapter content in the Chapter 1 build** [36]: no unused dialogue, later-region assets, or
    ending data to datamine; strip debug menus. What ships is Chapter 1.
12. **Version identity visible** [35/36]: versionName in-game, in save envelope, in bug template (§9.1).
13. **Offline, account-free, no server dependency** [35/38]: chapter updates must not introduce one
    casually; any future online feature is a Neonyne decision with Data-safety re-opening (35 §7).
14. **Package/signing permanence** [35]: `com.eclipsia.game`, Play App Signing, upload key backed up —
    identity mistakes here orphan every installed save's update path.
15. **Target API / 16 KB headroom** [35]: API 36 from 2026-08-31, 16 KB page-size support; annual bumps
    planned as their own releases (§11), not chapter-release surprises.
16. **Regression segmentation** [57]: playthrough autotest built per-chapter with boundary checkpoints from
    Chapter 1, so Chapter 5 regression is affordable (§8.3).
17. **Recap/journal surfaces data-driven** [13]: "previously" recap generated from flags (§7.2) —
    retrofitting after Chapter 3 means Chapter 2 choices were never recorded in recap-usable form.
18. **Support/save-intake path** [36]: players can share a save file for bug reports safely (JSON, data-only
    — 20 §1); corpus intake process exists before the first save bug.
19. **Halt/hotfix rehearsal** [35]: staged rollout, halt, and fix-forward exercised on closed track before
    production Chapter 1 depends on them; first production release cannot be staged `[Sourced]` (35 §9), so
    Chapter 2 is the first staged chapter — rehearse accordingly.
20. **No chapter-skip, no expiry, no entitlement** (§2/§7): promises not made cannot be broken; features not
    built cannot strand saves.
---

## 13. QC gates (PASS / FAIL / NOT RUN / BLOCKED)

58 verdict rules: frozen subject, pre-written criteria, maker ≠ checker, PASS bounded with NOT RUN listed.
`[Proposal]` Chapter release gate table — every row reported, silence is not a verdict:

| Gate | PASS requires | FAIL example | Default today |
|---|---|---|---|
| U1 Save compatibility | Full golden corpus (§5.3) load/migrate/invariants green; skipped-version upgrade tested | Any shipped golden fails; silent progress loss | NOT RUN (no shipped chapter) |
| U2 ID stability | Registry diff reviewed; no reuse; tombstones honoured | Renamed shipped ID without alias | NOT RUN |
| U3 Packaging/size | AAB within §4 budgets; delta explained; install-time PAD behaviour verified in Blazium | >ship-block size; unexplained delta | NOT RUN |
| U4 Chapter gating | §7.5 cases pass for new/returning/mid-chapter saves | Gate opens on version/date; fast-travel bypass | NOT RUN |
| U5 Regression | §8 scope green in 57 milestone mode; balance B7 PASS | Quarantined compatibility test; anchor out of band | NOT RUN |
| U6 Device/external | Closed-track + device evidence; Neonyne device verdict | Editor-only proof claimed as device proof | NOT RUN / BLOCKED on Neonyne go |
| U7 Rollout readiness | Halt criteria, hotfix branch, patch notes, archived AAB+checksums | No halt owner; notes promise unshipped content | NOT RUN |
| U8 Publish | G0–G5 pack + explicit Neonyne go for this upload/rollout | Standing approval assumed | BLOCKED until Neonyne go |

NOT RUN blocks any "chapter ready" claim (48 §14 principle). BLOCKED names blocker + owner. A chapter may be
content-complete (G0) while U1–U8 are NOT RUN — report both truths separately; never average them into a
percentage.
---

## 14. Anti-patterns

- **Custom downloader / self-hosted PCK** to "save Play review time" — buys policy risk, hosting cost, and a
  second update system to secure and support (§3.3).
- **Building on-demand PAD before a size trigger** — permanent pack-state test matrix for a hypothetical
  (§3.2).
- **Save reset as update strategy** ("Chapter 2 needs a fresh start") — breaks the §5 contract and the §2.1
  promise; if ever proposed, it is a Neonyne canon/trust decision announced before players invest, never
  discovered at update.
- **Renaming IDs/paths for tidiness** between chapters — every rename is a migration + delta-size cost
  (§4.4/§6).
- **Re-exporting all assets with new settings** in a chapter build — every player re-downloads the game
  (§4.4).
- **Shipping future-chapter assets early** "to save a later download" — datamined spoilers, install bloat,
  content that may be cut but cannot be unshipped (36 §11).
- **Chapter-skip / default-choice starts** added as convenience (§7.4); **time-limited chapter content**
  (§2.4); **server- gated chapter availability** (§2.3).
- **Stealth balance changes** inside chapter updates (§9.3); balance hotfixes for non-exploits (48 §12).
- **Date-promising chapters** to players, then cutting regression/compatibility proof to hit the date (§11).
  Cut content, never proof (§0.7).
- **Hotfix scope creep** — content/balance/asset sweeps riding a fix (§10.2); **rollback fantasies** —
  planning as if affected players can be downgraded (§10.1).
- **Advising reinstall for save bugs** — deletes local saves (§10.3); **silent build replacement** (36
  §9.3).
- **Engine/target-API upgrade hidden in a chapter release** (§11); **two chapters in production in
  parallel** without disjoint scope + Neonyne direction [Canon].
- **Golden corpus edits to make tests pass** — goldens are evidence; changing one is a reviewed
  compatibility decision (57 §8), never a maker convenience.
- **Percentage-complete chapter claims** averaging content, compatibility, and device proof (§13).
---

## 15. Open decisions

For Neonyne / coordinator; defaults above are `[Proposal]` until decided. None blocks Chapter 1 work except
where marked NOW.

1. **NOW:** Adopt §4 size budgets (esp. ≤200 MB Ch1 download target) or set different caps before asset
   production scales?
2. **NOW:** Confirm no chapter-skip / no entitlement / no expiry promises (§7.4, §12.20) as standing
   player-facing stance?
3. **NOW:** Closed-test save-reset policy: are external tester saves owed §5 compatibility into production,
   or reset with pre-announcement (36)? Decide before closed test starts.
4. Chapter cadence ambition (internal forecast only): chapters per year the studio aims for, given measured
   Ch1 unit cost — sizes regression/content planning (§8.3/§11), never published as dates.
5. PAD escalation trigger values (§4.3) and who owns the Gradle/Play Core integration if triggered (35/57
   boundary)?
6. Recap depth: journal text only, or voiced/staged recap (55 owns staging; text dialogue only [Canon] —
   confirm recap stays text)?
7. New-game-plus / chapter replay: ever? If yes, its save-axis design must precede the chapter that
   introduces it (§7.5).
8. Post-Chapter-12 stance: fixes only, side chapters, or sequel package? Affects `2.0.0` reservation (§9.1)
   and support horizon — decide by Chapter 10, not Chapter 12 week.
9. Real-save intake consent/privacy wording (36/38) for corpus growth (§5.3).
10. Minimum Android version / ABI support across 12 chapters (35 open decision): dropping a device class
    mid-story strands its players' saves — any raise is a Neonyne decision with chapter-boundary timing.
---

## 16. Sources (accessed 2026-12-27; verbatim URLs)

Play / Android (re-verify before each release — 35 volatile-facts rule):

- Play size limits (base 500 MB, asset pack 1.5 GB, install-time cumulative 4 GB, on-demand/fast-follow 30
  GB, total 34 GB, 200 MB mobile-data dialog, compressed download size):
  https://support.google.com/googleplay/android-developer/answer/9859372?hl=en-GB
- Android App Bundle FAQ (500 MB base module, 4 GB per-device cumulative, no expansion files for AABs):
  https://developer.android.com/guide/app-bundle/faq
- Introducing Play Asset Delivery (three delivery modes, Play delta patching, in-app updates):
  https://android-developers.googleblog.com/2020/06/introducing-google-play-asset-delivery.html
- Play delta/file-by-file patching (update size reduction):
  https://android-developers.googleblog.com/2016/12/saving-data-reducing-the-size-of-app-updates-by-65-percent.html
  and https://android-developers.googleblog.com/2016/07/improvements-for-smaller-app-downloads.html?m=0
- Device and network abuse policy (no self-update outside Play, no downloaded executable code, interpreter
  exception): https://support.google.com/googleplay/android-developer/answer/16559646?hl=en-GB
- Staged rollout mechanics summary checked against Play Console Help (updates only, halt semantics, no
  downgrade): https://appranker.net/blog/google-play-staged-rollout

Godot / Blazium prior (upstream = strong prior, not proof — 44):

- Exporting packs, patches, and mods (PCK contents incl. scripts, `load_resource_pack`, replace-by-default,
  load-early rule): https://docs.godotengine.org/en/4.6/tutorials/export/exporting_pcks.html
- Godot PAD support scope (single install-time pack, no dynamic packs):
  https://github.com/godotengine/godot/pull/52526
- PAD in Godot 4.2 community report (large AAB via install-time):
  https://forum.godotengine.org/t/is-play-asset-delivery-supported-in-godot-4-2/55900

Reference games:

- Hades II Olympic Update (major update shape, free automatic download, patch notes):
  https://www.supergiantgames.com/blog/hades2-olympic-update/
- Hades II save-transfer intent discussion (Supergiant statement quoted):
  https://steamcommunity.com/app/1145350/discussions/0/591759268792833954/
- Life is Strange: Double Exposure FAQ (chapters as update, saves carry over, import confirmation):
  https://lifeisstrange.square-enix-games.com/en-us/games/life-is-strange-double-exposure/faq
- Another Eden catch-up campaign / backlog: https://www.pocketgamer.com/another-eden/catch-up-campaign/
- Another Eden update notice (app version + data download, chapter-gated features):
  https://api-ap.another-eden.games/asset/notice_v2/view/506?language=en
- Sky seasonal model / install size (rejected model, warning):
  https://www.gamesindigo.com/2026/12/sky-children-of-light-iphone-guide.html

Internal owners cited: 10 roadmap · 13 writing/journal · 20 save/streaming · 21 world · 33 tutorial · 34
difficulty · 35 Play release · 36 community · 37 version control · 38 security/privacy · 41 asset pipeline ·
44 research method · 46 navigation · 48 balance · 55 staging · 56 content data/IDs · 57 CI · 58 QC ·
BOUNDARIES.md (precedence). Canon + master directive win on any conflict with this file.
---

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

**Build, size, release (35 owns steps)**

- [ ] Exact AAB archived + SHA-256; target API/16 KB/signing verified; preset hash recorded
- [ ] Size report vs §4: download, delta, installed, largest files, owners named
- [ ] Fresh install + upgrade-over-previous on device; closed-track evidence (G4)
- [ ] Patch notes + in-game what-changed/recap ready (36/§7.2); support template version updated
- [ ] Halt criteria, halt owner, hotfix branch, comms draft ready (§10)
- [ ] Independent QC verdict with NOT RUN list (§13); makers did not self-QC
- [ ] **Neonyne explicit go for this upload + rollout** — no standing approval

**After rollout**

- [ ] Staged holds observed; signals checked before each % increase (35 §9)
- [ ] ≥7-day watch; save-loss/crash reports triaged same-day (36)
- [ ] Escapes → new tests/goldens filed before next chapter (§8.3)
- [ ] Release report filed: versions (app/save/content/balance), sizes, evidence, decisions
- [ ] Milestone mirror to GitHub only if separately approved; never force-push [Canon]
