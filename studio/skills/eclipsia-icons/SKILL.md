---
name: eclipsia-icons
description: Eclipsia game icons — AI sheet to simplify-pixel route, shared master palette, consistency validator, 48px read, independent QC 85+85. Stage inside UI/UX pipeline, not a separate pipeline.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-31"}
---

# Eclipsia icons (consistency first)

Read `studio/ICONS-PIPELINE.md` + `studio/tools/icons/icon-spec.json`
in the repo before making icons; GitHub centre wins over memory.

## Route (owner pick 3)
AI sheet (one per batch, fix only muddy icons) → simplify script with
identical params → shared master-palette remap → consistency validator
→ independent QC → in-HUD iso proof → owner verdict. No hand-drawn
one-offs, no paid icon packs (money excluded), no billion images.

## Consistency contract
128 cell, glyph ≤112px, padding ≥8, centred ≤2px, binary alpha,
≤16 colours **from the shared 16-colour master palette in the spec**
(per-icon quantize palettes drift — banned for lock), dark outline
~2 logical px, upper-left light, same visual weight across the set,
reads at 48px without a label. Purple = corruption/shard only.

## Validator
`python3 studio/tools/icons/icon_consistency.py DIR --pattern 'ai_*.png'`
(add `--remap OUT` to palette-remap first). Checks cell/alpha/colours/
palette/padding/centre/duplicates/48px coverage. PASS is structural
only; look needs independent QC ≥85+85, anchor floor 80 (48px read,
silhouette, palette, outline/light), maker never self-QC.

## Current state
Set v2 FAIL 85/82 candidate; remapped set validator 16/16, look QC /
owner / POCO NOT RUN. Fix shading/outline/HEAL/HALO/DODGE/USE before
regen. Below-bar pictures only when owner explicitly asks.
