# Elyra halo arc + armoured legs — cycle 9 evidence (maker only, QC owed)

Date: 2026-12-28. Decisions: LEDGER **D17** (halo arc, Neonyne idea
2026-12-28; next D number after D16) and **D18** (armoured legs kept,
same recording pass). Maker lane only; independent QC owed (maker does
not self-QC). No `git add`/commit/push by this lane. No asset
integrated. `workflows/` not touched by this lane (sync list below for
the Playbook loop). Tree was already dirty from parallel lanes before
this lane; diffs in listed files may include those lanes' uncommitted
work.

## Canon (Neonyne, 2026-12-28)

- **D17 halo arc:** Elyra starts with a **FULL halo**. It gets more
  damaged/cracked as she becomes more human, and **breaks completely
  at the end**. Halo damage = humanity progress (story arc).
- **Story-permanent, monotonic:** never repaired by healing, rest,
  sanctuary, or death-respawn. A fully healed late-game Elyra still
  wears her cracked/fractured halo; the epilogue Elyra has no halo and
  it does not return.
- **Distinct from D16 battle damage:** D16 left-chassis reveal is
  HP-based (CAST8-03 D1 ≤50% / D2 ≤25%) and reversible by heal. Halo
  stage is story-based and irreversible. The two compose
  orthogonally: any damage tier can show at any halo stage.
- **D18 legs:** armoured legs / thigh boots **KEPT**; the soft
  cloth-leg variant is **NOT chosen**. Less arm armour + black cloth
  gloves with gold trim stay (D15 variant C).
- No halo-stage or legs art integrated/final by these decisions;
  final-sprite look verdict remains Neonyne's (LEDGER D3);
  identity check **NOT RUN** (no new sprite to check). Ch.1 art reads
  as H0 (full halo) + armoured legs.
- Not to be confused with **Cinder Halo**, the Ch.2 Sword skill (a
  shard ring) — a separate thing from her head halo.

## State table (stage plan; beat mapping = PROPOSAL)

Endpoints (full at start, broken/absent at end), monotonic
progression, and permanence are canon. The five-stage split and every
chapter/trigger mapping below are **proposal**, inferred from the
existing chapter beats (doc 02 / gdd-canon chapter outline) — not
canon until Neonyne/studio confirms. Within a stage the cracks may
visibly worsen at sub-beats without new sprite sets.

| Stage | Halo read | Proposed chapters | Proposed trigger / humanity beat (existing canon beats) | Status |
|---|---|---|---|---|
| H0 | Full, intact thin antique-gold halo | Ch.1–2 | Awakening, Nia names her, first meal/soup recipe, Cinder Halo succeeds protecting Nia | Canon: full at start. Proposal: stays intact through Ch.2 |
| H1 | Hairline crack (single fine crack, ring complete) | End Ch.3 → Ch.4 | Nia dies shielding her, crystals destabilise, entity first notices her; grief carried South, soup attempt fails kindly, Pip refuses Nia-debt, Maren leaves | Proposal |
| H2 | Cracked (multiple cracks, ring still complete) | Ch.5–8 | "Made to kill a god" revelation (Ch.5), Morvain mercy-kill + world reaction (Ch.7), Eclipse Requiem / Aurelith fragment / Nia-voice refused (Ch.8) | Proposal |
| H3 | Fractured, missing segment (ring visibly incomplete) | Ch.9–11 | Chooses the name Elyra again at the grave + Maren's confession (Ch.9), kills Ashkar defending people + Nia-shape refused (Ch.10), free choice serve-then-open (Ch.11) | Proposal |
| H4 | Broken / absent (no halo layer) | Ch.12 finale → epilogue | Kill/free Aevon → absorb corruption → lose powers; quiet meal/garden epilogue | Canon: breaks completely at the end. Proposal: break lands with/after absorption, so the free choice is made still wearing the fractured H3 halo |

Continuity notes recorded with the mapping: flashback/memory scenes
read the halo as it was then; characters may notice the cracks
(staging/dialogue not authorised by this note); per-character
consistency holds **within** a stage — same crack pattern across
directions/actions/portraits — the stage change is the authored
exception.

Open questions (not decided here): exact trigger beats/stage count;
whether the red forehead gem and gold ear units stay after H4 (only
the halo is canon-broken); crack side/pattern; portrait, icon and
splash treatment per stage; chapter-select / NG+ halo behaviour.

## Sprite variants + save/resolver plan (proposal, no code/art landed)

- **Halo as a separate layer, like the shards:** body frames are
  authored once (halo-free or H0-reading until the layer lands);
  per-stage overlay sets H0–H3 synced to body direction/action/frame
  phase; **H4 = no halo layer** (no art). This avoids re-authoring
  body × damage-tier (0/D1/D2) × halo-stage (H0–H4) combinations —
  the layers compose. Shard layer stays invariant (exactly 12).
- **Naming (proposal, CAST8-03 page style):**
  `atlas/elyra_<action>_halo_h1.png` … `_h3.png` (same 256×384 cell
  grid / row order as body), anims `<state>_<dir>_h<stage>` if merged;
  dialogue-portrait variants per stage H0–H3, none at H4. A stage
  counts present only when **all 8 dirs** carry it (partial = absent,
  same rule as CAST8-03 damage variants, so facing changes never pop).
- **Save flag (proposal):** `elyra_halo_stage` int 0–4 in the save
  state, default/legacy 0, granted only by authored story beats;
  writes are monotonic (`max(old, new)`) — heal/rest/sanctuary/
  death-respawn code paths never touch it. Corrupt/out-of-range
  values clamp + log (never silently reset a progressed halo to H0
  without an error record; derive-from-story-flags backfill is a
  studio call, cf. D12 `skill_milestones` shape). New game resets to
  H0; chapter-select/NG+ behaviour open (above).
- **Resolver seam (proposal, CAST8-03 style):** a pure-logic
  `halo_variant.gd` beside `damage_variant.gd` — stage → suffix/label,
  present-set check, honest fallback to the nearest **lower** present
  stage with a status string (e.g. `h2:fallback_h0:idle`), never
  claiming art that does not exist. This lane changed **comments
  only** in `damage_variant.gd` / `elyra_hd2d_controller.gd`
  (clarifying the pre-existing "D2 halo is separate art" line: halo
  stage is orthogonal to HP tier and must not be driven by it) — no
  behaviour change, no resolver implemented.

## Validator / identity notes

- Both `sprite_validator.py` copies: docstring identity note added
  (D17 halo arc + D18 legs). The validator checks colours/cell/shards
  only and does **NOT** verify halo stage, crack pattern, or legs —
  that is Neonyne's look verdict (D3).
- Future check (proposal, not built): `_h0`–`_h4` filename token +
  per-stage direction completeness; gold-presence must stay WARN-only
  because H4 legitimately has no halo (ear units/belt clasp gold may
  also change — open question above).

## What changed

Studio LEDGER (new D17 + D18 rows, D3 wording), CURRENT, STATUS,
03-ROADMAP (locks, D3/D17/D18 rows, D1–D18 header),
CREATIVE-DIRECTION (visual bullet + §4.4 canon locks), studio
CHANGELOG (new entry); canon docs/story Elyra sections (docs
README/AGENT, 00 appearance + chapter-structure halo note, 01, 02
protagonist arc + chapter outline halo mapping + epilogue, 04
identity bullets + asset-table row, 06 decision item 8b — numbering
preserved — with `story/roadmap.md` kept byte-identical to the doc 06
mirror, gdd-canon §26 bullets + chapter-list halo note,
story-asset-list Elyra row + halo-layer row, PIXEL_ART_PRODUCTION_BIBLE,
story CHANGELOG/PROGRESS new entries); game code comments only
(`damage_variant.gd`, `elyra_hd2d_controller.gd`) and sprite_validator
identity notes (docstring only, both copies).

## Changed files (this lane, 24 incl. this evidence)

studio/LEDGER.md, studio/CURRENT.md, studio/STATUS.md,
studio/03-ROADMAP-P0-P1.md,
studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md,
studio/CHANGELOG.md, docs/README.md, docs/AGENT.md,
docs/docs/00_MASTER_GDD.md, docs/docs/01_LORE_WORLD_BIBLE.md,
docs/docs/02_STORY_BIBLE.md, docs/docs/04_ART_ASSET_BIBLE.md,
docs/docs/06_ROADMAP_AND_ACCEPTANCE.md, story/gdd-canon.md,
story/roadmap.md, story/story-asset-list.md, story/CHANGELOG.md,
story/PROGRESS.md, story/PIXEL_ART_PRODUCTION_BIBLE.md,
tools/studio/sprite_validator.py, game/tools/sprite_validator.py,
game/scripts/hd2d/damage_variant.gd,
game/scripts/hd2d/elyra_hd2d_controller.gd,
studio/evidence/elyra-halo-arc-cycle9/README.md (this file).

## Grep verification (maker-run, 2026-12-28)

- `D17` and `D18` present in every changed file above (per-file line
  counts 1–4; LEDGER/CURRENT/STATUS/03-ROADMAP/CREATIVE-DIRECTION,
  docs README/AGENT/00/01/02/04/06, story gdd-canon/roadmap/
  story-asset-list/CHANGELOG/PROGRESS/PIXEL bible, both validators,
  both CAST8-03 code files).
- `story-permanent` in 19 studio/docs/story files (excl. evidence);
  `soft cloth-leg` NOT-chosen wording in 11 files across
  studio/docs/story/game/tools (excl. evidence), every hit reads
  "NOT chosen" alongside armoured legs/thigh boots KEPT.
- Historical `halo arc` hits outside the changed set
  (`docs/docs/source/Original_Consolidated_GDD.md`, `story/plan.md`,
  `story/framework.md`, `story/first-area/asset-checklist.md`) are the
  old halo/crescent **shape** phrase in superseded design text, not
  D17 — left as history, not current guidance.
- `python3 -m py_compile` PASS on both sprite_validators (docstring
  edits only). `cmp` docs/docs/06 vs story/roadmap: identical. No
  tests run (comment/doc edits only); QC owed.

## workflows/ sync list for the Playbook loop (NOT edited here)

Playbook loop to sync Elyra identity wording to D17+D18 (halo arc
H0 full → H1 hairline → H2 cracked → H3 fractured/missing segment →
H4 broken/absent; story-permanent, never heal/rest-repaired, distinct
from D16 HP chassis reveal; halo = separate layer like shards + save
stage flag; armoured legs/thigh boots KEPT, soft cloth-leg NOT
chosen; less arm armour + black cloth gloves gold trim stay):

- workflows/BOUNDARIES.md — highest priority, it is the lock table
- workflows/31-character-design.md (identity + §6A damage-state —
  add halo stage as the orthogonal story axis; legs D18)
- workflows/121-hd2d-sprite-cast-contract.md (halo-layer variant
  contract, `_h<stage>` naming/completeness, validator notes)
- workflows/120-ai-2d-sprite-cleanup-consistency.md (per-stage crack
  pattern consistency)
- workflows/30-art-direction-bible.md
- workflows/63-character-arcs-antagonist-design.md,
  workflows/62-chapter-arc-structure-pacing.md,
  workflows/59-lore-worldbuilding-canon-continuity.md,
  workflows/13-game-writing-story-dialogue-lore-quests.md
  (halo arc as humanity-progress read; beat mapping proposal)
- workflows/20-save-streaming.md (`elyra_halo_stage` save flag,
  monotonic writes, legacy/corrupt handling)
- workflows/67-dialogue-portraits-expression-art.md (portrait halo
  variants per stage), workflows/51-icon-making-game-ui.md
  (icon/splash halo stage — open question)
- workflows/70-elyra-shard-forms-production.md (halo layer vs shard
  layer vs Cinder Halo skill naming), workflows/15-vfx.md
- workflows/01-godot-3d-isometric.md,
  workflows/02-blender-character.md,
  workflows/03-prop-modeling.md,
  workflows/04-pixel-textures-3d.md,
  workflows/05-rig-animation.md,
  workflows/41-asset-pipeline-import-validation.md,
  workflows/54-hand-painted-pixel-texture-production.md,
  workflows/61-enemy-creature-roster-design.md
- workflows/roles/05-character-art.md,
  workflows/roles/08-rig-animation.md
- workflows/find_playbook.py (halo-arc / armoured-legs search keywords)

Until that sync lands, workflows/ does not yet state D17/D18;
studio/docs/story above are the updated record. QC owed on this
lane's edits; look verdict Neonyne's.
