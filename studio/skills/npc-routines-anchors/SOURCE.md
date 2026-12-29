# Source

Custom Muse skill, 2026-12-30, docs-only, free, no scripts.
Created to fill a gap found by skill-gap-audit style review: no existing
skill owned NPC routines/anchors.

Gap check: `settlement-design` owns town/settlement logic (districts,
functions, spatial logic) but not per-NPC schedules; `game-ai` owns
decision models (FSM/BT/utility, perception, steering, pathfinding) but
not authored anchors/talk spots/findability; `world-layout-qc` scores
NPC anchors as one QC axis but is QC-only and does not author routines;
`dialogue-systems`/`quest-mission-design` own content, not placement.
This skill owns only routines/anchors/talk spots/schema and points to
those.

Content is original Eclipsia Chapter 1 doctrine (3 anchors home/work/
Market Green, story > event > weather > routine, no clock-gated shops
in Chapter 1, consistency over wandering), aligned with the
world-layout-qc move-on bar (QC ≥70, maker never self-QCs, candidate
≠ done, device NOT RUN). No external skill copied, nothing paid.
