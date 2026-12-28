# Elyra android cues — cycle 9 evidence (maker only, QC owed)

Date: 2026-12-28. Decision: LEDGER **D16** (Neonyne; new entry —
D15 was the latest existing decision, fighting outfit variant C).
Maker lane only; independent QC owed (maker does not self-QC).
No `git add`/commit/push by this lane. No asset integrated.
`workflows/` not touched by this lane (sync list below for the
Playbook loop). Tree was already dirty from parallel lanes before
this lane; diffs in listed files may include those lanes'
uncommitted work.

## Decision (verbatim intent)

- **Options 1+2 combined.** At full health: subtle seams, gold
  ear units, ring irises, sternum port. When hurt: left chassis
  damage reveal.
- **Ceramic doll option 3 NOT chosen.**
- Sits with D15: fighting outfit variant C, black cloth gloves
  with gold trim, white crystals never purple.
- No asset integrated/final by this decision; final-sprite look
  verdict remains Neonyne's (LEDGER D3); android-cues identity
  check **NOT RUN** (no new sprite to check).

## Damage-state mapping (CAST8-03)

- Tier 0 / full health: subtle seams, gold ear units, ring
  irises, sternum port.
- D1 (≤50% HP): left chassis reveal begins.
- D2 (≤25% HP): left chassis reveal progressed / further exposed.
- No D1/D2 art exists yet; CAST8-03 selection falls back to base
  honestly (`d1:fallback_base:…`). This lane changed code
  comments only — no behaviour change.
- Supersedes the 2026-12-27 studio-delegated "#8 human-look /
  low-health robot reveal rejected as canon" note (marked
  superseded in doc 06 / story roadmap mirror + gdd-canon, not
  deleted).

## What changed

Studio LEDGER (new D16 row + D3 wording), CURRENT, STATUS,
03-ROADMAP (locks, D3+D16 rows, D1–D16 header),
CREATIVE-DIRECTION, GATE-MAP (Phase C row), 06-VERTICAL-SLICE-PREP,
tickets (header + all 12 constraint blocks), ch1-2h QC-GATE F1,
studio CHANGELOG (new entry); canon docs/story Elyra appearance
(docs README/AGENT, 00/01/02/04 incl. damage-state bullet + asset
table row, 06 roadmap item 8 + supersession marks, gdd-canon §26
bullet + front-matter/§2.2 pointers + supersession mark,
story-asset-list, PIXEL_ART_PRODUCTION_BIBLE low-health rule,
chapter1-assets SPEC/QC-RUBRIC banners + stale human-look rows,
story CHANGELOG/PROGRESS new entries; story/roadmap.md kept
byte-identical to docs/docs/06 mirror); game code comments only
(`elyra_hd2d_controller.gd` header + `set_damage_state`,
`damage_variant.gd` header, CAST8-03 test header) and
sprite_validator identity notes (docstring only, both copies —
validator does not verify android cues).

## Changed files (this lane, 31 incl. this evidence)

studio/LEDGER.md, studio/CURRENT.md, studio/STATUS.md,
studio/03-ROADMAP-P0-P1.md,
studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md,
studio/GATE-MAP.md, studio/06-VERTICAL-SLICE-PREP.md,
studio/tickets/P0-P1-TICKETS.md, studio/ch1-2h/QC-GATE.md,
studio/CHANGELOG.md, docs/README.md, docs/AGENT.md,
docs/docs/00_MASTER_GDD.md, docs/docs/01_LORE_WORLD_BIBLE.md,
docs/docs/02_STORY_BIBLE.md, docs/docs/04_ART_ASSET_BIBLE.md,
docs/docs/06_ROADMAP_AND_ACCEPTANCE.md, story/gdd-canon.md,
story/story-asset-list.md, story/roadmap.md,
story/PIXEL_ART_PRODUCTION_BIBLE.md,
story/chapter1-assets/SPEC.md, story/chapter1-assets/QC-RUBRIC.md,
story/CHANGELOG.md, story/PROGRESS.md,
game/scripts/hd2d/elyra_hd2d_controller.gd,
game/scripts/hd2d/damage_variant.gd,
game/tests/gdscript/test_cast8_03_damage_variant.gd,
tools/studio/sprite_validator.py, game/tools/sprite_validator.py,
studio/evidence/elyra-android-cues-cycle9/README.md (this file).

## Grep verification (maker-run, 2026-12-28)

- `D16` present in LEDGER/CURRENT/STATUS/03-ROADMAP/
  CREATIVE-DIRECTION, docs README/AGENT/00/01/02/04/06,
  story gdd-canon/story-asset-list/roadmap, and both CAST8-03
  code files (per-file counts 1–4).
- 57 hits for `ring irises|sternum port|left chassis|ceramic
  doll` across studio/docs/story/game/tools (`.md/.gd/.py`,
  excluding `studio/evidence/` and `workflows/`); every
  `ceramic doll` hit reads "option 3 NOT chosen" (some wrapped
  across lines).
- Remaining `human-look|robot reveal` hits outside
  `studio/evidence/`+`workflows/` are only superseded-labelled
  2026-12-27 notes (doc 06/story roadmap, gdd-canon) and one
  dated 2026-12-26 story/PROGRESS history entry under the new
  D16 entry. No current-guidance statement still calls the
  reveal concept-only/not-canon.
- `python3 -m py_compile` PASS on both sprite_validators
  (docstring edits only). `cmp` docs/docs/06 vs story/roadmap:
  identical. No tests run (comment/doc edits only); QC owed.

## workflows/ sync list for the Playbook loop (NOT edited here)

Playbook loop to sync Elyra identity/damage-state wording to
D15+D16 (variant C; black cloth gloves gold trim; white crystals
never purple; android cues options 1+2 — full-health subtle
seams, gold ear units, ring irises, sternum port; hurt = left
chassis damage reveal; ceramic doll option 3 NOT chosen):

- workflows/BOUNDARIES.md — highest priority, it is the lock table
- workflows/31-character-design.md (§6A damage-state DMG0–DMG4 —
  also reconcile its ≤70/≤40/≤15% stages with CAST8-03 D1/D2
  ≤50/≤25% + D16 left-chassis progression; not harmonised here)
- workflows/121-hd2d-sprite-cast-contract.md (§4 damage-state
  DMG0–DMG3, same threshold reconciliation owed)
- workflows/120-ai-2d-sprite-cleanup-consistency.md
- workflows/30-art-direction-bible.md
- workflows/01-godot-3d-isometric.md,
  workflows/02-blender-character.md,
  workflows/03-prop-modeling.md,
  workflows/04-pixel-textures-3d.md,
  workflows/05-rig-animation.md,
  workflows/41-asset-pipeline-import-validation.md,
  workflows/54-hand-painted-pixel-texture-production.md,
  workflows/61-enemy-creature-roster-design.md,
  workflows/67-dialogue-portraits-expression-art.md
- workflows/roles/05-character-art.md,
  workflows/roles/08-rig-animation.md
- workflows/find_playbook.py (identity/damage search keywords)

Until that sync lands, workflows/ does not yet state D16;
studio/docs/story above are the updated record. QC owed on this
lane's edits; look verdict Neonyne's.
