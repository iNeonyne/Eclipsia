# Elyra look update — cycle 9 evidence (maker only, QC owed)

Date: 2026-12-28. Decision: LEDGER **D15** (Neonyne). Maker lane only;
independent QC owed (maker does not self-QC). No `git add`/commit/push
by this lane. No asset integrated. `workflows/` not touched by this
lane (sync list below for the Playbook loop). Tree was already dirty
from parallel lanes before this lane; diffs in listed files may include
those lanes' uncommitted work.

## New lock (verbatim intent)

- Fighting outfit **variant C direction**: combat gown, high-slit
  layered skirt, thigh boots, light armour, less arm armour.
- Crystals **white, never purple**.
- **Black cloth gloves with gold trim KEPT** — replaces the
  skin-hands lock.
- Candidate image (reference only, **not integrated, not approved as
  final sprite**):
  `~/workspace/imagine_media/media-generation-edit-the-first-image-keep-elyr-0-b92ef05b-18de-4000-846a-a60d31ce266f.webp`
  (verified present on disk by this lane; not copied into the repo).
- Earlier pixel sprite candidate **rejected**.
- Final-sprite look verdict remains Neonyne's (LEDGER D3); glove /
  variant-C identity check **NOT RUN** (no new sprite to check).

## What changed

Current-guidance text updated to the lock: studio CURRENT / STATUS /
03-ROADMAP (locks, audit row, Phase C, D3+D15 rows) / LEDGER (D3
wording + new D15) / GATE-MAP (Phase C row) / CREATIVE-DIRECTION /
06-VERTICAL-SLICE-PREP / tickets (header + all cycle-2 constraint
blocks) / ch1-2h QC-GATE F1; docs + story canon Elyra appearance
sections (docs README/AGENT, 00/01/02/04, gdd-canon §26 anchors +
pointers, story-asset-list); game code comments
(`shard_metadata.gd`; `npc_staging.gd` clarified as generic NPC
greybox, not Elyra — no rendering change); sprite_validator identity
notes (docstring only, no behaviour change:
`tools/studio/sprite_validator.py`, `game/tools/sprite_validator.py`
— both state the validator does not verify gloves/outfit).
Candidate-set READMEs (`game/assets/characters/elyra*`) now state the
2026-12-28 identity target and that those candidates predate the lock
(not final). Historical material labelled, not rewritten: studio
CHANGELOG (new entry; older skin-hands entries are dated history),
story CHANGELOG/PROGRESS (new entry), chapter1-assets SPEC/QC-RUBRIC
(superseding banner), fullparallel cycle-1 + ch1-2h candidate table
(inline historical labels), and art candidate/spec files (superseded
banner; body describes the older candidate).

## Changed files (this lane, 53 incl. this evidence)

AGENTS.md (current-direction bullet), studio/CURRENT.md, studio/STATUS.md, studio/03-ROADMAP-P0-P1.md,
studio/LEDGER.md, studio/GATE-MAP.md,
studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md,
studio/06-VERTICAL-SLICE-PREP.md, studio/tickets/P0-P1-TICKETS.md,
studio/ch1-2h/QC-GATE.md, studio/fullparallel/cycle1/qc-promotion.md,
studio/CHANGELOG.md, docs/README.md, docs/AGENT.md,
docs/docs/00_MASTER_GDD.md, docs/docs/01_LORE_WORLD_BIBLE.md,
docs/docs/02_STORY_BIBLE.md, docs/docs/04_ART_ASSET_BIBLE.md,
story/gdd-canon.md, story/story-asset-list.md,
story/chapter1-assets/SPEC.md, story/chapter1-assets/QC-RUBRIC.md,
story/CHANGELOG.md, story/PROGRESS.md,
game/assets/characters/elyra/README.md,
game/assets/characters/elyra_ch1/README.md,
game/scripts/hd2d/shard_metadata.gd,
game/scripts/world/npc_staging.gd,
tools/studio/sprite_validator.py, game/tools/sprite_validator.py,
art/elyra-16dir-stretch/README.md, art/elyra-2d-mc-v2/README.md,
art/elyra-ch1-final/README.md, art/elyra-hd2d-8dir/README.md,
art/elyra-lineage/LINEAGE_DECISION.md, art/elyra-lineage/README.md,
art/elyra-merged-cycle1/README.md,
art/elyra-uploaded-improved/README.md,
art/elyra-vroid-parallel/integrated/README.md,
art/qc-ch1-baseline/cycle2/CHECKLIST.md,
art/vroid-elyra-base/README.md,
art/elyra-vroid-parallel/clothing/build_clothing.py,
art/art-bible-scrape/ART_BIBLE_ALL_SOURCES.md,
art/ch1-assets/ASSET_LIST_CH1.md,
art/ch1-assets/LORE_ASSET_DETAILS.md,
art/ch1-assets/elyra/README.md,
art/ch1-assets/pixellab-test/README.md,
art/ch2-assets/ASSET_LIST_CH2.md, art/cycle5-shard-weapons/cast.md,
art/eclipsia-docs-refresh/CONTENT.md,
art/elyra-vroid-parallel/qc/QC_CHECKLIST_elyra_vroid.md,
art/elyra-vroid-parallel/rig/RIG_PLAN.md,
studio/evidence/elyra-look-update-cycle9/README.md (this file).

## Grep verification (maker-run, 2026-12-28)

`grep -rniE "skin hands|skin-hands"` over studio/docs/game/story/art/
tools (`.md/.gd/.py`), excluding `studio/evidence/` and `workflows/`:
remaining hits are only (a) "replaces skin-hands lock" phrasing in the
new lock text, (b) dated/historical entries in studio CHANGELOG,
(c) inline-labelled historical candidate descriptions (ch1-2h table,
fullparallel cycle-1, art candidate files under superseded banners),
(d) generic NPC greybox comment in `npc_staging.gd` (explicitly not
Elyra). **No remaining skin-hands lock statement in current guidance
outside historical evidence.** Historical evidence left untouched:
studio/evidence/cast8dir-cycle3/README.md,
studio/evidence/character-cycle2/{README.md,audit_character_sprites.py},
studio/evidence/gate1a-cycle3/README.md,
studio/evidence/navy-cycle3/README.md.
`python3 -m py_compile` PASS on both sprite_validators +
build_clothing.py (docstring/comment edits only).

## workflows/ sync list for the Playbook loop (NOT edited here)

Files still stating skin-hands / mechanical-gloves / armour-dress
Elyra identity; Playbook loop to sync to D15 (variant C combat gown,
high-slit layered skirt, thigh boots, light armour, less arm armour;
white crystals never purple; black cloth gloves with gold trim kept):

- workflows/BOUNDARIES.md (PB-D3 skin hands NOT mechanical gloves;
  cast-contract row) — highest priority, it is the lock table
- workflows/31-character-design.md (§6A skin hands, identity card)
- workflows/121-hd2d-sprite-cast-contract.md (DMG0 skin hands)
- workflows/120-ai-2d-sprite-cleanup-consistency.md
- workflows/30-art-direction-bible.md
- workflows/70-elyra-shard-forms-production.md (open skin hands conduct)
- workflows/02-blender-character.md (skin hands, NOT glove shells)
- workflows/05-rig-animation.md, workflows/28-engine-blazium-godot-deep.md
- workflows/01-godot-3d-isometric.md, workflows/04-pixel-textures-3d.md,
  workflows/12-blender-3d-modeling-deep.md,
  workflows/41-asset-pipeline-import-validation.md,
  workflows/55-cutscene-dialogue-staging.md,
  workflows/61-enemy-creature-roster-design.md,
  workflows/67-dialogue-portraits-expression-art.md
- workflows/roles/05-character-art.md (skin hands LOCKED — no gloves),
  workflows/roles/08-rig-animation.md
- workflows/find_playbook.py (skin-hands search keywords)

Until that sync lands, workflows/ contradicts D15; studio/docs/story
above are the updated record. QC owed on this lane's edits.
