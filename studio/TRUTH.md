> **CANONICAL 2026-12-31: GitHub centre, read `studio/GITHUB-CENTER.md` first. JRPG-action, current QC bar 85+85 (owner may change), below-bar no owner pictures unless explicitly asked, money excluded, Space deleted, 128px sprite standard (chibi concept trial in progress). Sunset Steps = owner world/env feel vision, own implementation only. Camera = classic iso ortho ~35° elevation/yaw 45° fixed (owner go iso 2026-12-31; high 55° top-down not chosen). Older text below conflicts = history, loses. Ch1 NOT READY Slice NOT PASSED final0 POCO NOT RUN.**

# Eclipsia — TRUTH DRAFT (2026-12-30 ~13:18 +03, Mue Studio rebuild v1)

**DRAFT — not frozen/adopted without the user look verdict.**

Status: **Chapter 1 NOT READY · Slice Proof NOT PASSED ·
strictly-final art 0 · device/FPS/touch/playtest NOT RUN.**
User 2026-12-30 11:10–11:12: ground-up automatic studio, "Just keep the
story", old locks revoked. This file is the only authority under the
user's latest word; everything older (iso Cainos, top-down, HD-2D,
Unity, variant-keeping) is history in GitHub history / local archive
`~/workspace/archive-pre-rebuild-2026-12-30/`, not active direction.
On conflict: stop, record, escalate — never silently pick a side.

## Direction (candidate, pending user look verdict — NOT adopted/frozen)

3D pixel art with the Robert-K `godot-3d-pixel-art` environment look as
target (user likes the environment specifically; proof v3 largely
closed the earlier blocky gap, verdict still owed). Blazium 0.9.149
(4.8-based Godot fork, confirmed 2026-12-30) + GDScript, Android,
POCO X6 Pro 5G (12 GB) class first.
One project is the game: `game3d/` pipeline skeleton (texel-snapped
ortho camera, stepped animation, fake godrays labelled fake,
inverted-hull outline). Mobile/Compatibility renderer class default;
Forward+-only effects must prove on device or be replaced.
Mesh route (delegated, candidate): ArrayMesh buildings/world,
Marmor+Python props, voxel characters/trees, CSG blockout only.
Chapter 1 playable slice only, hook in first 5 minutes; no scale-up,
mass production, later chapters or later weapon forms before Slice
Proof + device proof. Freeze direction only after the user verdict.

## Kept: story, world, Elyra identity

`story/` (74 files) survived the rebuild untouched. Elyra: adult woman,
short white bob, crimson eyes, detailed broken segmented gold halo,
purple scarf/inner lining, black gloves with gold trim
(petal skirt superseded 14:10 by concept5 bodysuit + long flame
cape, no petal dress — see Update below),
subtle robo cues, blue allowed, no idle floating crystals. Fine detail
locks (spine cores, centre panel, exact palette/scale) revoked —
re-decide on the 3D model at game size, user look verdict final.
Combat canon A-114 (story): one crystal blade in Chapter 1, shards on
attack only, no idle crystals; other weapon forms are later chapters.
Exactly two authored Chapter 1 rewards; no skill tree/points/grind.
RED telegraphs only.

Revoked as locks (techniques only if the slice needs them): Cainos
palette, iso 2:1 / 64×32 tiles, Watabou-always settlements, height /
day-night / weather mandates, image-gen-only art, 48px family.

## Quality bar (one bar)

QC ≥85/100 to move on; style-fit failure below 85 is a blocker.
Makers never self-QC; independent QC named on every verdict.
**Candidate ≠ done.** Done = validator PASS + independent QC PASS +
integrated in `game3d/` + user verdict. Honest PASS / FAIL / NOT RUN;
headless PASS = logic only, never "playable". Models proved in situ
at game size in context.

## Slice Proof gate (only gate; Gate 1A deleted by owner 2026-12-30 14:15, history in git)

Elyra moves in one 3D-pixel area (entry → objective → one RED-telegraph
fight, A-114 blade) on POCO: install, FPS, touch, thermal,
screenshot/video at game size, independent QC ≥85, user look/feel
verdict. FAIL/NOT RUN = fix the slice; do not build towns/chapters/
asset mass. No successor gate invented; define next gate only after Slice Proof passes.
Playtest bugs outrank new candidates.

## Roles (max parallel, none idle, disjoint write scopes)

- **Mue1** — orchestrator, code, integration, pipeline, QC gates, uploads.
- **Mue2** (Osama Neonyne's Muse) — art/environment/props/level, **no characters** (characters are Mue1).
  Chapter 1 candidate packs arriving since 11:18, integrated under
  `candidates/` with a ledger: candidate only, user verdict owed,
  in-engine proof in progress. Independent QC so far FAILs headline
  packs (57-68, style-fit blocker); Mue2 claimed 75-76.7 not
  corroborated. Known defects: castidle/briarquest boxy torsos /
  simple faces (castface fix running), daynight1 ground grid
  (daynight2 fix running, fix-pending).
- **Mue3** (Bot Muse) — research, independent QC, acquisition;
  specs/validators/evidence + trial designs in `studio/m3/`.
Subagents run lanes in parallel under Mue1; none idle.
Blockers: user look verdict -> freeze this TRUTH; Elyra concept5
model verdict (concept4/model2 owner-rejected, history); POCO
proof; LFS budget. Decision Space only for genuine user decisions
(look, direction, spend, publish). Blockers immediate; NO 3h
report — routine in Space, ping owner only when a ready
Needs-you item pops.

## Exclusions & safety floor

Never in the public repo and never destroyed without explicit naming:
secrets, keystores/signing material, raw purchased/store art (licence:
no redistribution, including between Muses; stored outside the repo).
Unity material excluded from uploads (local archive history only).
No force-push / history rewrite (GitHub history is the backup).
No APK/release publish or paid spend/credit use without explicit
approval for that item. Hourly GitHub upload of active work including
skills/studio/workflow/handoff so a new Muse can swap in from GitHub;
Git LFS for large binaries (>50 MB class: pck/tgz/zip/blend/fbx).
Candidate GLBs held local/gitignored (user 2026-12-30 12:11; LFS budget
exceeded, verified 12:09 HTTP 403) — upload only QC-pass packs later,
never plain-git large candidate GLBs. Never stage
`.github/workflows/**` (push token lacks workflow scope; mirror copy
lives at `studio/github-workflows/`). At 10M tokens left: stop
everything, upload everything, then report.

## Update 2026-12-30 13:18–14:15 (verdicts 12:20-14:15, still DRAFT/unfrozen)

Look: still wrong, do not freeze, rethink with higher-quality pics.
Elyra: not yet, rethink before set work. Detail: lacks details —
raise density (textures/trim/props/ground/light-life) without
noise/cramped; big maps neither empty nor cramped, natural.
Concept art before character/mob models; user picks in Space
Needs-you; model must match concept. Elyra concept4 was frozen
by owner 2026-12-30 14:05, then SUPERSEDED 14:10: owner chose
ref-based concept5 incl. head/hair (`studio/concepts/
elyra-concept5-refbased-FROZEN.webp`, sha256 58051871…6d9) — bodysuit,
long flame cape, no petal dress, head/hair as shown. Concept5 is
identity target; model must match it. TRUTH overall still unfrozen. Elyra inspiration adapted not
copied (see CURRENT.md). Provisional picks: cast MIX BY ROLE,
resolution 640. QC PASS >=85 + style >=85 lock; 70-84 usable
integration/device only; <70 redo; maker never self-QC.
