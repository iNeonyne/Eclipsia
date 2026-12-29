# 124 — Total Size Budget: 12 GB Optimize Target, No Hard Cap (Allocation, Play Packs, Growth Gates)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: total-size optimization allocation (12 GB optimize target, no hard cap) + growth/optimization gates. 68 owns chapter-update pipeline + §4 targets, 41 per-asset budgets, 35 Play steps. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 124 maker; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18; cycle-20 audit 15/15 hard PASS, duplicate fixed, static WARN vs ~512 MiB guide, G6 still NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra cycle-20 8-dir/portrait/weapon candidates validator PASS, artist/integration/user verdict NOT RUN, not 100%, not final. **Pixel Snapper banned (PB-D13); Unfaker allowed.** Gates below stay NOT RUN until evidence runs.

**Status of the 12 GB figure (latest user lock, 2026-12-28): 12 GB is
an optimize target, no hard cap.** Optimize toward 12 GB on installed
size and cumulative download; crossing/forecasting over 12 GB triggers
optimization, re-allocation and a Neonyne-visible growth review — it is
not by itself an automatic hard stop, and it is never a quota to fill.
Sourced Play delivery limits (§5.1) and stricter owner planning targets
(68 §4.1) still apply as their own rules. Nothing here authorises
publishing or sending an APK/AAB anywhere. **Not D27:** this 12 GB is
installed/download size; LEDGER D27's 12 GB is RAM class (no hard RAM
cap, ~512 MiB sprite guide) — never conflated. **Residency adoption
EXECUTED cycle 18** (cycle-20 audit 15/15 hard PASS, static WARN vs ~512 MiB guide, G6 NOT PASS, CURRENT). Cast size
inputs use the latest identity locks (no ear units/chest core, blue
segmented spine core back only (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, no
floating crystals, short dual crystal daggers, normal palette,
android-flat softened portraits, 512×768 master → 256×384 shipped cell,
no borders; fix cast art authorized, Elyra direction approved — neither
authorises size growth or passes a size gate).

**100% done definition (MC-ready packet, no exceptions):** an Elyra/MC asset or set is **100% done as a candidate packet only when (1) validator PASS on the exact files (no FAIL; WARNs recorded, a waiver never converts a FAIL to PASS), (2) artist review PASS — production-axis review with no standing artist FAIL / uncleared LOCK defect (critique/conformance only, PB-D14: no independent art-QC gate, taste never blocks), and (3) integrated in-engine in the real scene/dialogue (not an evidence folder, contact sheet or offline composite).** Only then is it shown to Neonyne as a verdict ask. **100% done ≠ final: candidates are not final, and the user (Neonyne) look verdict on that integrated result is final** — final/approved only on her PASS for that exact version; changed pixels are a new candidate. Any missing leg = <100% candidate, not shown as a verdict ask; report each leg PASS/FAIL/NOT RUN. Validator PASS alone, artist PASS alone, integration alone, or an earlier direction approval never equals 100% or final.

Size consequence: only 100%-done candidate packets are shown for a verdict and only user-PASS versions are final/shippable as final; candidate/masters/evidence bytes in a build still count toward measured size if shipped in it (never hidden), and a size PASS never makes an asset 100% or final.

## 0. Verdict in one page

1. **Optimize target, both axes, no hard cap:** optimize lifetime
   **installed size toward ≤12 GB** and **cumulative per-device
   download toward ≤12 GB**, whichever pressures first,
   measured at Chapter 12 completion including all retained chapter
   content, engine, and packs on device. Saves, cache, and user data are
   budgeted separately (§2) and never hidden inside the 12 GB target.
2. `[Proposal]` **68 §4.1 stays the planning target.** Ch1 download
   ≤200 MB, per-chapter added download ≤120 MB, installed ≤900 MB after
   Ch6 / ≤1.6 GB after Ch12 (68 §4.1) remain planning targets. The 12 GB
   optimize envelope is headroom to optimize within; spending toward/
   past it goes through the §8 optimization/growth review with a named
   reason (e.g. voiced dialogue, larger regions) — no hard cap at 12 GB,
   and it does not repeal 68 by existing.
3. `[Sourced, via 68 §3.1 / 35]` **12 GB cannot be an initial download.**
   Play compressed-download limits: base module 500 MB, each feature
   module 500 MB, each asset pack 1.5 GB, modules + install-time packs
   cumulative 4 GB, on-demand + fast-follow packs cumulative 30 GB,
   whole app 34 GB, max 100 asset packs; >200 MB shows mobile-data users
   a size dialog. Spending past ~4 GB therefore *requires* Play Asset
   Delivery on-demand/fast-follow packs (§5) — the escalation 68 §3.2
   already defines as triggered, never default.
4. `[Proposal]` Optimization allocation (§4): engine/shared core 600 MB + chapter
   envelopes Ch1 500 MB rising to Ch12 1,100 MB (10,600 MB total) +
   800 MB unallocated reserve = **12,000 MB**. Every chapter envelope
   fits inside one 1.5 GB asset pack with margin, by design.
5. `[Proposal]` Compression discipline (§6) is where size is actually
   won: ETC2 town textures under locked `gl_compatibility` (ASTC savings
   are **not bookable** until proven — §6.1), lossless cast/UI/portraits,
   Ogg Vorbis audio per 14, `gltfpack -noq -kn -km` only for meshes
   (BOUNDARIES). No format sweep may be re-exported across shipped
   content without a delta-size decision (68 §4.4).
6. All size claims are **NOT RUN** until measured on a real release AAB
   and device (§7, §10). A debug APK size proves nothing about Play
   download size (29).

**Recorded decision:** 12 GB = optimize target, **no hard cap**
(above). Remaining decisions are allocation/optimization choices
(§12), not whether 12 GB is a hard optimize target.

## 1. Scope and ownership

- **124 owns:** the 12 GB optimize-target definition (no hard cap), its
  allocation by chapter and asset class, envelope burn-rate/optimization
  gates, and the cut/optimize order when an envelope is pressured.
- **68 owns:** chapter-update packaging route (full AAB default, PAD
  escalation §3.2), §4.1 size targets, delta-friendliness (§4.4),
  save-compat across chapters. 124 allocates *inside* 68's route; it
  does not re-decide it.
- **41 owns:** per-asset budgets, import presets, atlas/residency packs
  (§17), manifest/provenance. 124's class percentages are envelopes;
  41's per-asset caps are how an asset earns its bytes.
- **35 owns:** Play Console steps, signing, tracks, rollout. **28 owns**
  engine/export facts. **29 owns** device tiers. **14 owns** audio
  formats/bitrates. **57 owns** CI size reporting stages.
- Conflict rule: if 124's envelope and an owner file's cap disagree, the
  stricter number binds interim and the conflict is reported to Playbook
  Scout (role 17) — never silently resolved by editing the other file
  from a 124 ticket.

Known conflict already on record: 28 §15.2 item 17 states a Chapter 1
AAB download target of ~600 MB–1 GB, while 68 §4.1 (owner) states
≤200 MB target / >350 MB ship-block. Stricter wins: **≤200 MB binds**
(§3); 28's figure is treated as superseded pending Scout correction.
This file does not edit 28.

## 2. Definitions — what counts, in what units

Ambiguous size words are how budgets die. Every report (§7) uses these
exact metrics; a bare "the game is X GB" is a defect.

| Metric | Definition | Counts toward 12 GB? |
|---|---|---|
| Per-device compressed download | Play Console / bundletool estimate for one device config (ABI + texture targeting applied) | Yes — cumulative axis |
| Installed size | Bytes on device after install: base + splits + install-time packs + downloaded on-demand packs, as Android Settings reports app size excluding cache/user data | Yes — installed axis |
| Update delta | Bytes a returning player downloads for one chapter/hotfix (Play delta patch, 68 §4.4) | Yes — every byte actually downloaded feeds the cumulative axis (incl. re-downloads, §5.4); only the new-content portion charges a chapter envelope |
| Pack size | Compressed download size of one asset pack | Yes, inside its chapter envelope |
| Cache | Regenerable runtime cache (shader cache, thumbnails); budget + LRU per 29/20 | No — capped separately, ≤200 MB `[Proposal]` |
| Saves/settings | `user://` data; per-slot ≤2 MB target, 8 MB cap (68 §4.1, 20 §3) | No — capped separately |
| Source/repo size | Art sources, Blender files, evidence, tools on the studio machine | Never — not a player metric |

- **Units:** budget arithmetic in decimal MB (1 GB = 1,000 MB) so tables
  sum exactly. Device/OS reports may use MiB/GiB; the report records
  both and judges against the decimal budget without rounding up
  headroom.
- **Both axes are measured and optimized** (neither is a hard cap at 12 GB; §8 triggers optimization/review, Play's own limits in §5.1 still apply). Installed is normally the larger number (lossless
  PNG and Ogg expand at runtime, not on disk; AAB compression shrinks
  download below installed). Never convert one axis to the other with an
  assumed ratio — measure both (§7).
- **Retained content counts.** A chapter the player finished still
  counts while its assets remain on device. Deleting completed-chapter
  packs (§5.4) is a product decision with replay/NG+ consequences
  (94), not an accounting trick.

## 3. Reconciling Chapter 1 ≤200 MB download

68 §4.1: Ch1 compressed download **≤200 MB target** (under the Play
mobile-data dialog threshold), >200 MB review, **>350 MB ship-block
without a Neonyne decision**. The 12 GB optimize target (no hard cap) changes none of this:
Chapter 1 is an acquisition surface, and a small first download is
worth more than envelope headroom.

Worked Ch1 download budget `[Proposal]`, summing inside 200 MB from
existing owner caps:

| Slice | Cap (compressed download) | Owner |
|---|---|---|
| Engine + native libs + code + UI + fonts | ≤80 MB | 29 (component optimize target) |
| Audio: music ≤25 + ambience ≤8 + SFX ≤12 | ≤45 MB | 14 §14 / 29 |
| Cast sprites + portraits + dual-dagger layer | ≤35 MB | 41 §17 / 121 |
| Town environment (textures, meshes, vegetation) | ≤30 MB | 41 / 45 / 69 |
| VFX, data, text, navmesh, misc | ≤10 MB | 15 / 56 / 111 |
| **Total** | **≤200 MB** | 68 §4.1 |

- These are optimize targets to measure against, not estimates of current size:
  no release AAB has been measured (**NOT RUN**, §10). The engine slice
  is the highest risk — if the Blazium arm64 runtime + code alone
  approaches 80 MB compressed, the cast/town slices shrink or the
  >200 MB review trigger fires with evidence, not vibes.
- Arm64-only (28/29) is assumed; shipping a second ABI roughly doubles
  native-lib download per affected config and must re-open this table.
- Ch1 installed size will exceed 200 MB; that is expected and reported,
  but the *download* target is the acquisition gate.
- If Ch1 cannot fit ≤350 MB even after the §9 cut order, that is a
  Neonyne decision packet (accept dialog + larger download, move
  content to a fast-follow pack, or cut scope) — never a silent drift
  into the 12 GB optimize envelope.

## 4. Allocation of the 12 GB optimize target (no hard cap)

### 4.1 By chapter `[Proposal]`

Lifetime installed-size envelopes. Later chapters get more because
regions, cast, and audio libraries accumulate — but each envelope is a
optimization budget for *new retained bytes that chapter adds*, including
its share of shared-library growth, so envelopes sum to the 12 GB target
without double counting. Envelopes are not hard caps.

| Envelope | MB | Cumulative MB | Delivery shape (§5) |
|---|---:|---:|---|
| Engine + shared core (runtime, code, UI, fonts, shared systems) | 600 | 600 | Base module + install-time |
| Chapter 1 | 500 | 1,100 | Install-time (download ≤200, §3) |
| Chapter 2 | 800 | 1,900 | Install-time or pack |
| Chapter 3 | 800 | 2,700 | Install-time or pack |
| Chapter 4 | 800 | 3,500 | Install-time limit pressure nears (§5) |
| Chapter 5 | 900 | 4,400 | On-demand pack |
| Chapter 6 | 900 | 5,300 | On-demand pack |
| Chapter 7 | 900 | 6,200 | On-demand pack |
| Chapter 8 | 900 | 7,100 | On-demand pack |
| Chapter 9 | 1,000 | 8,100 | On-demand pack |
| Chapter 10 | 1,000 | 9,100 | On-demand pack |
| Chapter 11 | 1,000 | 10,100 | On-demand pack |
| Chapter 12 | 1,100 | 11,200 | On-demand pack |
| Unallocated reserve (growth-gate release only, §8) | 800 | **12,000** | — |

Rules:

- **Reserve is not a chapter.** The 800 MB reserve is released only by
  the §8 growth gate with a named cause; unspent reserve at Ch12 is
  success, not waste.
- **Envelopes are optimization budgets, not hard caps and not fill targets.** Planning still aims at
  68 §4.1 (≤120 MB added download per chapter, ≤1.6 GB installed after
  Ch12). A chapter that lands at 150 MB installed has not "wasted"
  650 MB of envelope; it has banked headroom.
- **Borrowing between chapters** requires a ledger entry (§7.3):
  source envelope, destination, MB, reason, approver. Borrowing from
  reserve or from a future chapter's envelope is a coordinator decision;
  borrowing that pushes cumulative forecast over the 12 GB optimize target triggers optimization + a Neonyne-visible
  decision.
- Chapter count is the 12-chapter working outline (62); if the count
  changes, envelopes are re-allocated around 12,000 MB — the optimize target
  does not grow with chapter count unless Neonyne re-confirms it.
- Post-Ch12 content (68 §9.2) has **no envelope**. It spends reserve
  only, or waits for a Neonyne growth/optimization decision (12 GB itself is no hard cap).

### 4.2 By asset class `[Proposal]`

Class shares apply to the 10,600 MB chapter pool (engine/core and
reserve excluded). They are portfolio guardrails across the whole game,
not per-chapter quotas — a dialogue-heavy chapter may spend more on
portraits if a combat chapter spends less, provided the lifetime class
total and chapter envelope both hold.

| Asset class | Share | Lifetime optimize budget (MB) | Primary owners |
|---|---:|---:|---|
| Environment: town/terrain textures, meshes, vegetation, props | 38% | 4,028 | 41, 53, 45, 69, 03 |
| Cast: sprite atlases (512×768 masters are source, 256×384 cells ship), android-flat softened portraits, dual-dagger layer, enemy/NPC variants | 22% | 2,332 | 121, 41 §17, 67, 110 |
| Audio: music, ambience, SFX, (voice if ever approved) | 15% | 1,590 | 14, 109 |
| VFX + animation data | 7% | 742 | 15, 05 |
| Levels, navmesh, game data, text strings (localisation excluded, BOUNDARIES rule 6) | 5% | 530 | 06, 111, 56, 13 |
| Cutscene/video (in-engine preferred, 55) | 3% | 318 | 55 |
| Overhead: duplication, alignment, pack metadata, slack | 10% | 1,060 | 41, 57 |
| **Chapter pool** | **100%** | **10,600** | |

- Overhead at 10% is a confession, not a plan: if measured overhead
  exceeds it, the cause (duplicated textures across packs, unshared
  materials, alignment padding) is fixed before any class optimize budget rises.
- Voice acting is **not approved scope** and has no line here; it would
  live inside Audio's optimize budget and, at roughly 0.5–1 MB per minute of
  compressed mono speech `[Proposal arithmetic]`, is the single fastest
  way to spend the envelope. Approving voice re-opens this table.
- Video is budgeted tightly because in-engine cutscenes (55) reuse shipped
  assets; pre-rendered video duplicates them at codec bitrates.

## 5. Play delivery limits and pack architecture

### 5.1 Hard limits `[Sourced via 68 §3.1 / 35; re-verify in Play Console before first release — NOT RUN]`

| Limit (compressed download) | Value | 124 consequence |
|---|---:|---|
| Base module | 500 MB | Base target ≤400 MB, review >450 MB (68 §4.1); code + Ch1-critical content only |
| Each feature module | 500 MB | Not planned; a feature module is not a chapter pack |
| Each asset pack | 1.5 GB | Chapter envelopes ≤1.1 GB fit one pack each (§4.1) |
| Modules + install-time packs, cumulative | 4 GB | Install-time-only delivery dies around Ch4 at full envelope spend |
| On-demand + fast-follow packs, cumulative | 30 GB | 12 GB optimize target fits with margin |
| Whole app | 34 GB | Sourced Play limit; 12 GB optimize target pressures first (no hard cap) |
| Max asset packs | 100 | One pack per chapter = 12 packs; no per-region pack explosion |
| Mobile-data dialog | >200 MB | Ch1 target (§3); later packs download on Wi-Fi-friendly terms |

### 5.2 Delivery shape by growth stage `[Proposal, inside 68 §3]`

1. **Stage A — install-time only (default, 68 Option A).** Full AAB,
   Godot-family install-time pack, Play delta updates. Valid while
   cumulative install-time download stays ≤4 GB and 68 §4.1 targets
   hold. This is the expected shape for Ch1 and, if 68 targets are met,
   possibly the whole game.
2. **Stage B — fast-follow for the newest chapter.** Only if initial
   download must stay small while total content grows: Ch1 + code
   install first, latest chapter auto-downloads after. Player may start
   before it lands; UI must say so honestly (83).
3. **Stage C — on-demand chapter packs.** One pack per chapter
   (`chapter_02` … per 68 §3.2), requested/prefetched at the previous
   chapter's ending sanctuary — never mid-combat, never at a story gate
   with no warning. Base always contains Ch1, all code, all
   save/migration logic (68 §3.2). Pack absence degrades to a
   "chapter not downloaded yet" state, never a crash or blocked save.

Stage transitions are **triggered by measurement** (68 §4.3): a
ship-block breach, or two consecutive review-trigger chapters with no
asset-side remedy. Building Stage C machinery "because 12 GB" before a
trigger fires is rejected — it is Gradle + Play Core plugin + runtime
state machine + failure UI + a second test matrix (68 §3.2), spent
against an optimize target that may never be approached.
Pack absence must never become a border: traversal stays open
with soft gating only (D28 — `sealed_by_story` interactable
locks, quest refusal, band scaling; streaming proximity-only,
story flags never gate loading). A player who walks into a
not-yet-downloaded chapter area early gets exploration +
honest not-downloaded state, never an invisible wall or a
story-flag load gate.

### 5.3 Pack discipline `[Proposal]`

- One pack = one chapter envelope = one ledger line. Shared-library
  assets live in the earliest pack that needs them and are never
  duplicated into later packs; duplication is charged to Overhead (§4.2)
  and reported in the top-20 list (§7).
- Pack contents are data/assets only. Downloaded PCK as distribution
  stays rejected (68 §3.3); a `.pck` inside a Play-delivered pack is
  permitted structure, loaded `replace_files=false` unless a reviewed
  patch override is the intent.
- Texture-format targeting (ASTC vs ETC2 variants) must never ship both
  variants to the same device; per-device download is the judged metric
  (§2), and variant duplication in the AAB is reported separately so it
  cannot hide.
- Every pack state (not-downloaded / downloading / failed /
  insufficient-storage / ready) has UI, a retry path, and a save-safe
  exit. Storage-full mid-download must not corrupt saves or soft-lock
  the main quest (104 fault containment).

### 5.4 Deleting completed-chapter packs `[Proposal — Neonyne decision]`

Offering "remove Chapter N content to free space" (re-downloadable via
Play) can keep *installed* size far below the optimize target while cumulative
download stays honest. Costs: replay/NG+/chapter-select (94) then needs
re-download, offline replay breaks, and support inherits "where did my
chapter go" cases. Default: **retain everything**; deletion is opt-in
per player if ever offered, never automatic, never for the chapter a
save currently occupies.

## 6. Compression discipline

Compression is applied per asset class by its owner; 124 sets the
accounting rule: **only measured savings count.** A format's theoretical
ratio books zero MB until a shipped-format asset is measured in the AAB.

### 6.1 Textures — ETC2 reality, ASTC honesty

- Renderer is locked `gl_compatibility` (PB-D6). Per 28 §11.1 and 29,
  VRAM-compressed 3D textures are **ETC2 in Compatibility; the ASTC half
  of the import flag is inert** there. BOUNDARIES/41 wording ("ASTC
  large tiling environment") is therefore conditional on a renderer or
  import-path proof that does not exist yet (**NOT RUN**).
- Consequence: budgets in this file assume **ETC2 town textures**
  (RGB 4 bpp / RGBA 8 bpp, mips +33%; 28 §11.1 arithmetic) and book
  **zero ASTC savings**. If ASTC is later proven in the shipped
  renderer (e.g. 6×6 ≈3.56 bpp, 8×8 = 2 bpp), the saving is banked as
  headroom or spent via §8 — never pre-spent in a plan.
- **Cast/UI/portrait/hero atlases: lossless, no mips, never VRAM
  compression** (41 §17.5, BOUNDARIES). ETC2/ASTC shift flat pixel
  colours and alpha edges (41 §16 measured damage); palette exactness
  is an identity issue, not a size lever. Size levers for cast are
  trim, mirroring where 121 allows, atlas packing utilisation, frame
  economy, and direction count (8 guaranteed / 16 stretch, PB-D1) —
  in that order.
- Town textures: shared atlases/materials across the building kit (69),
  tiling over unique, caps per 04/41 at locked 128 px/m (hero/trim/atlas
  256², 512 only on proof — BOUNDARIES texel row; no 512–2048 town caps),
  ORM only if briefed under 41's no-normal/ORM default (then packed into
  one texture), extracted (not embedded-duplicated) glTF textures (28/41).
- Lossless PNG optimisation (oxipng; pngquant only where palette
  exactness is proven unaffected, 41 gate) is download-size work:
  it shrinks the AAB, not VRAM. Report which axis a saving lands on.

### 6.2 Meshes and scenes

- Only `gltfpack -noq -kn -km` may touch engine GLBs (BOUNDARIES). No
  Draco, no meshopt, no quantization, no KTX2/WebP until Blazium smoke
  proof — each is a size temptation that currently risks import
  breakage for unmeasured gain.
- Size levers that are safe now: LOD chains (41 §6), shared materials,
  merged static geometry per chunk/material, MultiMesh repeats (never the dual daggers / floating crystals — no floating crystals), deleting unseen geometry, collision proxies
  instead of render-mesh collision.
- Scene/data files: stable paths and import presets between releases
  (68 §4.4). Renames and re-exports are update-download size; a
  "free" cleanup that touches every file costs every player a
  re-download.

### 6.3 Audio

- Formats/bitrates are 14's: music Ogg Vorbis stereo 96–128 kbps,
  ambience 64–96 kbps, long SFX 80–112 kbps, short SFX WAV mono with
  QOA import, no MP3 loops (14 §14). Ch1 caps: music ≤25 MB, ambience
  ≤8 MB, SFX ≤12 MB.
- Arithmetic for planning `[Proposal]`: 128 kbps stereo ≈0.96 MB/min
  (14); halving bitrate halves minutes-or-megabytes — the trade is
  audible and needs a listening verdict (14), not just a size report.
- Levers in order: trim silence/loop tails, mono for positional SFX,
  fewer stems (bake mixes where interactivity is unused), shorter
  ambience loops with crossfades, bitrate reduction per class, cut
  tracks. Never: MP3 loop padding, uncompressed music, per-region
  duplicate beds that differ only in EQ.
- Audio is the class most likely to justify envelope spend (more
  regions = more beds/tracks) and the easiest to audit per minute;
  every chapter report states audio minutes by class alongside MB.

### 6.4 What compression may never do

- Shift cast palette/identity (121, PB-D1–PB-D5), blur telegraph
  readability (RED shape+colour, PB-D5), or break accessibility
  baselines (PB-D11) to save bytes.
- Trade a measured saving now for an unmeasured runtime cost (decode
  spikes, transcode hitches — 113) without device evidence.
- Recompress shipped content in a chapter build without a delta-size
  decision and player-facing update note (68 §4.4, 35).

## 7. Measurement — no number without a method

### 7.1 Required measurements per milestone/chapter `[Proposal, extends 68 §4.2 / 57]`

Extend the existing 57 stage 8/10 size recording; do not invent a
second tool. Each milestone report records:

1. Raw `.aab` size (diagnostic only — never the judged metric).
2. Per-device compressed download (bundletool size estimate and, once
   uploaded, Play Console figure; record both, judge on Console).
3. Base module compressed size vs 400/450/500 MB ladder (§5.1).
4. Per-pack compressed size vs its chapter envelope (§4.1).
5. Installed size on a real device (Settings app size, cache excluded),
   device + Android version named.
6. Update delta vs previous production build (Play Console estimate
   where available; otherwise bundletool/file-diff estimate labelled
   as such).
7. Top-20 largest files with owner file and asset class (§4.2).
8. Class totals vs §4.2 caps; chapter total vs §4.1 envelope;
   cumulative vs 12,000 MB and vs 68 §4.1 targets.
9. Import-preset hash set (35 §3) so delta surprises are explainable.

### 7.2 Method rules

- **Release AAB or it didn't happen.** Debug APK size, editor project
  folder size, and `.pck` size are diagnostics. Size gates judge only
  the signed release AAB a player would receive (35 pipeline), arm64,
  debug off.
- Measure the **same device config** every time (ABI, texture variant,
  density splits) and name it; a size improvement that is really a
  config change is fraud against the ledger.
- Forecasts are labelled forecasts: `forecast = measured per-chapter
  average × remaining chapters + reserve`, recomputed each chapter.
  A forecast crossing a §8 trigger fires the gate early — that is its
  job.
- Independent QC: size reports are checked by someone other than the
  maker of the assets being measured (PB-D14 code-QC principle applied
  to proof claims; art identity remains Neonyne's look verdict).

### 7.3 The size ledger

One append-only ledger (location: milestone evidence per 57/35 §3
archive; format `[Proposal]`) with one row per chapter release:
date, versionCode, metrics §7.1 items 2–8, envelope balance after the
chapter, borrowings (§4.1), gate verdicts (§8), approver. Growth
without a named owner is a defect (68 §4.2). The ledger is the only
place "how big is Eclipsia" is answered from.

## 8. Growth gates

Gates fire on measurement or forecast, whichever first. "Review" =
coordinator decision with size report; "ship-block" = chapter does not
ship until resolved or Neonyne decides with the report in hand.

| Gate | Trigger | Consequence |
|---|---|---|
| G-SZ1 Ch1 download | >200 MB review; >350 MB ship-block | §3 decision packet; 68 §4.1 |
| G-SZ2 Per-chapter added download | >180 MB review; >250 MB ship-block | 68 §4.1; cut order §9 before envelope borrowing |
| G-SZ3 Chapter envelope | Chapter retained bytes > §4.1 envelope | Borrow via ledger or cut (§9); reserve spend = coordinator + reason |
| G-SZ4 Burn rate | Cumulative installed >50% of 12 GB before Ch6, or >75% before Ch9, or forecast >12 GB at any point | Optimization/growth review: optimize, re-allocate, or cut scope with Neonyne visibility — before next chapter production (crossing 12 GB alone is not a hard stop) |
| G-SZ5 Install-time limit pressure | Cumulative install-time download forecast >3.5 GB | Stage B/C decision packet (68 §3.2 trigger); do not discover the 4 GB wall at upload |
| G-SZ6 Base module | >450 MB review; 500 MB hard Play limit | Move content to install-time pack; base = code + Ch1-critical only |
| G-SZ7 Single pack | >1.2 GB review; 1.5 GB hard Play limit | Split chapter pack or cut; splitting re-opens §5.3 discipline |
| G-SZ8 Class budget | Any §4.2 class forecast over lifetime optimize budget | Class owner presents optimization lever plan (§6) before new production in that class |
| G-SZ9 Hotfix delta | >60 MB review; >100 MB reclassify as release | 68 §4.1/§10.2; minimum-files discipline |
| G-SZ10 Reserve | Reserve <200 MB remaining before Ch10 | Neonyne decision packet: optimization, scope, or deletion policy (§5.4) |

- Passing a gate is evidence-based: the size report (§7) plus the
  decision, recorded in the ledger. A gate with no measurement is
  **NOT RUN**, and dependent "within budget" claims stay blocked
  (BOUNDARIES NOT-RUN aging, rule 7).
- Gates G-SZ4/G-SZ5/G-SZ10 are deliberately early: by the time the
  12 GB optimize target itself is pressured, cheap remedies should already be in flight.

## 9. Cut order — what shrinks first

When an envelope or gate is breached, cut in this order; stop as soon
as the number fits. Each step is cheaper in player experience than the
next.

1. **Waste:** unused/duplicate assets, duplicated textures across packs,
   debug/test content in release, oversized icons/splash, embedded
   copies of shared textures.
2. **Packing:** atlas re-pack for utilisation, trim transparent padding (no borders are authored),
   mirror where 121 allows, shared materials, ORM packing.
   (Residency load/evict is a RAM-guide lever under D27, not a
   download/installed-size cut — never book it as size saved.)
3. **Recompression within class rules (§6):** PNG optimisation, audio
   trim/mono/stem-baking, ETC2 where lossless was used by habit on
   non-palette town textures.
4. **Resolution/bitrate steps:** town texture cap one step down on
   non-hero surfaces, ambience/music bitrate one step down with
   listening check (14), VFX flipbook frame counts.
5. **Variant economy:** 16-dir stretch back to 8-dir guarantee (PB-D1),
   enemy variant count (110), damage-overlay count within 121, portrait
   expression count (67), weather/festival one-off assets (72/89).
6. **Optional-content deferral:** side regions/quests move to a later
   chapter envelope or post-Ch12 reserve decision — deferred, with
   save/flag safety (66), never half-shipped.
7. **Delivery shape:** fast-follow/on-demand staging (§5.2), opt-in
   completed-chapter deletion (§5.4) — these move bytes off the
   *initial/install* axis; they do not reduce cumulative content and
   must not be reported as cuts.
8. **Scope:** region size, chapter length, chapter count re-allocation
   around the 12 GB optimize target (§4.1, no hard cap). Coordinator + Neonyne decision; roadmap (10)
   updated in the same change.

**Never cut for size:** save compatibility/migrations (68 §5),
accessibility baseline (PB-D11), telegraph readability (PB-D5), Elyra
identity/normal-palette exactness (121: no ear units/chest core, spine back only, purple scarf + inside lining (<15%), gloves kept), no floating crystals / short dual crystal daggers, main-quest completability, or the size ledger itself.

## 10. Gates and NOT RUN register

All gates **NOT RUN 2026-12-28**; owner = 124 maker unless named;
unblock = the evidence named. NOT RUN ages per BOUNDARIES rule 7;
gate/critical-path items older than one cycle escalate.

| ID | Gate | Pass evidence | Status |
|---|---|---|---|
| 124-SZ1 | 12 GB optimize/no-hard-cap applied | Allocation, gates and ledger use optimize-target wording (§0/§4/§8); no hard-cap claim in reports | NOT RUN — wording recorded, measurement evidence owed |
| 124-SZ2 | Ch1 size truth | Signed release AAB measured per §7.1; download vs §3 table; device installed size named | NOT RUN — no release AAB measured |
| 124-SZ3 | Base-module ladder | Base compressed size vs 400/450/500 MB from same AAB | NOT RUN — with SZ2 |
| 124-SZ4 | Play limits re-verified | Current Play Console/docs limits checked against §5.1 table, dated | NOT RUN — values sourced via 68/35, not re-verified |
| 124-SZ5 | ASTC reality | Import/renderer proof whether ASTC is live or inert in shipped `gl_compatibility` build (28/41) | NOT RUN — budgets assume ETC2 |
| 124-SZ6 | Ledger exists | Size ledger (§7.3) created and first row filled from SZ2 measurements | NOT RUN — blocked on SZ2 |
| 124-SZ7 | PAD escalation readiness | Only if G-SZ5 fires: Stage B/C prototype + pack-state test matrix (68 §3.2) | DEFERRED — trigger not fired |
| 124-SZ8 | Cut-order dry run | One chapter-sized asset set taken through §9 steps 1–4 with before/after MB | NOT RUN |

## 11. Anti-patterns

- **Budget-as-target:** producing content *because* envelope remains.
  Staying comfortably under the optimize target is the win condition; exceeding it triggers optimization, not an automatic hard stop.
- **Quoting repo/source size** (art sources, evidence, tools) as game
  size, or debug APK size as Play download size.
- **Booking ASTC/KTX2/Draco savings** before Blazium proof (§6.1–6.2).
- **Format sweep across shipped content** in a chapter build — every
  player re-downloads the game (68 §4.4).
- **Duplicating shared assets per chapter pack** to make packs
  "self-contained"; charge duplication to Overhead and fix it.
- **Shipping future-chapter assets early** inside Ch1 to "save a later
  download" — bloat, spoilers, un-unshippable cuts (68 §14).
- **Hiding bytes in cache/user data** or calling deletion (§5.4) a cut.
- **Per-region pack explosion** toward the 100-pack limit; one chapter,
  one pack, one ledger line.
- **Silent borrowing** between envelopes without a ledger row.

## 12. Open decisions

1. **Neonyne/coordinator:** allocation/optimization choices around the
   recorded 12 GB optimize target (no hard cap), relation to 68 §4.1
   planning targets, approval rule for spend beyond owner ship-blocks.
2. **Neonyne:** voice acting ever? It re-opens §4.2 Audio and the
   optimization allocation.
3. **Neonyne/coordinator:** opt-in completed-chapter pack deletion
   (§5.4) — offer, never, or decide at G-SZ10?
4. **Coordinator/Scout:** correct 28 §15.2 item 17 (~600 MB–1 GB Ch1)
   to point at 68 §4.1 / this file §3; 124 added to BOUNDARIES ownership + ROUTER/finder 2026-12-28 (done).
5. **41/28:** ASTC-in-Compatibility proof or permanent ETC2 wording
   alignment across 41/BOUNDARIES (124-SZ5).

## 13. Checklist — per chapter release (copy-ready)

- [ ] Release AAB built via 35 pipeline; versionCode bumped (68 §9)
- [ ] §7.1 measurements recorded; judged on per-device download +
      installed, not raw AAB
- [ ] Chapter vs §4.1 envelope; class totals vs §4.2; cumulative vs
      12,000 MB and vs 68 §4.1 targets
- [ ] Top-20 largest files with owners; duplication charged to Overhead
- [ ] Delta vs previous production build; path/preset churn explained
      (68 §4.4)
- [ ] Growth gates §8 evaluated; verdicts + approver in ledger (§7.3)
- [ ] Borrowings/reserve spend recorded with reason, or none
- [ ] Pack states tested if Stage B/C (download, fail, storage-full,
      save-safe exit)
- [ ] Independent QC checked the size report (maker ≠ checker)
- [ ] Shipped cast/MC assets are user-PASS final versions (100%
      packet = validator + artist + integrated; candidate ≠ final);
      any candidate bytes in the build are counted, not hidden
- [ ] Publish/send still needs explicit Neonyne go — size PASS is not
      release approval

## 14. Sources

Local owners (read for this file): `68-post-launch-chapter-content-update-pipeline.md`
§3–§4 (packaging routes, Play limits, size targets, delta discipline);
`28-engine-blazium-godot-deep.md` §10–§11, §15.2 (AAB/Gradle, ETC2/ASTC
in Compatibility, superseded Ch1 size figure); `29-mobile-only-android.md`
(component optimize targets, size summary pointer, arm64); `41-asset-pipeline-import-validation.md`
§5–§7, §16–§17 (per-asset budgets, lossless/ASTC boundary, cast packs);
`14-audio-music.md` §14 (formats, bitrates, Ch1 audio caps);
`35-release-google-play.md` (Play limits, AAB pipeline);
`BOUNDARIES.md` (PB-D1–PB-D15, header spec, stricter-wins, NOT-RUN
aging). Play limit values are as sourced in 68 §3.1/35 §2 and must be
re-verified against current Play documentation before first release
(124-SZ4, NOT RUN).
