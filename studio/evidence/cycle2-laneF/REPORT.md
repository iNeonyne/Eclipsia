# Cycle2 Lane F — UI/HUD/icons (candidates only, NOT final, user verdict owed)

## Licence search first (numbered, verified from search snippets + local NOTES; no download/spend)
1. Cainos Pixel Art Icon Pack - RPG — ALREADY OWNED locally, 107x32x32. Licence: free+commercial, modify, no redistribute/resell raw, credit appreciated. Source: cainos.itch.io/pixel-art-icon-pack-rpg (local NOTES.md). Raw PNGs stay OUT of repo — evidence HUDs here are *_noraw (our icons only); full mock with Cainos icons is in ~/workspace/your_files/cycle2-ui/ only.
2. CSAF Free Game Icon Pack 117 — free/royalty-free commercial, no credit, no resell pack. csaf.itch.io/free-game-icon-pack — NOT downloaded: style unproven vs Cainos, Cainos already covers items.
3. OfflineForge 500+ RPG UI/HUD — 50 free CC0 demo, full $5 PAID = rejected (no spend). offlineforge.itch.io
4. Slopbot Pixel Quest UI Kit — free commercial, no credit, no resell/AI-train. shinebigbrightsales.itch.io/pixel-quest-pixel-ui-kit — panels/bars candidate if Cainos-panel look fails; NOT downloaded (our parchment panel matches Cainos palette closer).
5. Anois Pixel RPG Starter — free commercial, no attribution, no resell. anoisek.itch.io/pixel-rpg-starter — not downloaded, duplicate coverage.
Verdict: no new download needed; gaps are Eclipsia-specific (crystal blade/ult/updater) no pack will match.

## Inventory: Cainos 107 vs needs
| Need | Cainos | Status |
|---|---|---|
| HP | Misc/Heart + Red Potion | HAVE candidate; bar made in mock |
| Stamina | — | MISSING -> made 01 leaf |
| Blade skill (A-114 ONE crystal blade) | Silver/Golden Sword (generic, Bow also candidate for later ranged, NOT Ch1 blade) | MISSING exact -> made 02 crystal blade; Skill button uses Cainos Crystal |
| Ult later locked | — | MISSING -> made 03 halo+lock, greyed, labelled ULT LOCK |
| Quest | Scroll/Book | HAVE + made 04 ! marker |
| Dialogue | Envolop (mail, wrong read) | MISSING -> made 05 bubble |
| Inventory | Equipment/Bag | HAVE |
| Map | Misc/Map | HAVE |
| Settings | Misc/Gear | HAVE |
| Updater | — | MISSING -> made 06 download |
| Dash / Interact / Pause / Check | — | made 07/08/09/10 |
Full 107 list: Equipment11 Food11 Material8 Misc19 Monster8 Ore&Gem19 Potion11 Weapon&Tool20 = 107, all 32x32, white sticker outline, soft shading.

## Made (32x32, white sticker outline like Cainos, exact palette)
Palette exact: brown #4F2913, shadow #311512, parchment #F3EBD9/#E2D5C1, wood #765B3C, olive #72751B/#888431, stone #878579, crystal #C3DFE1/#53CEE7, heart #CD5B4E, gold #C6A740. Purple #6B4C9A only Elyra accent (grip/portrait/ult).
Icons 01-10 in icons/ + 04_icon-sheet_missing_x6.png numbered.

## HUD layout proof (numbered)
01_hud_1280x720.png / 02_hud_1920x1080.png (your_files, with Cainos icons; *_noraw in evidence)
03_panels_dialogue_inventory_updater_1280x720.png — inventory 6x3 slots 72x64, settings sliders, updater row, dialogue box+portrait+skip.
Layout: TL vitals (portrait+HP+stamina), TR quest tracker + Map/Bag/Gear, BL joystick, BR action cluster, centre interact prompt. RED only = enemy telegraph ellipse (+ muted heart-red HP bar, conventional; flag if user wants HP non-red).
Touch targets @720p (scale x1.5 @1080p): BLADE 144px, SKILL/DASH 104px, ULT 92px, Map/Bag/Gear 72px, joystick base 190/thumb 70, interact 64. On POCO ~155mm landscape width: 72px≈8.7mm, 92px≈11mm, 144px≈17mm — all >= ~9mm except interact prompt (contextual, whole Talk area tappable in real build, make hitbox >=96px). Safe margin >=18px; keep TR buttons clear of punch-hole corner in real build (mirror option owed).
Background in mock is schematic (grass #72751B/path/houses), NOT town art.

## PASS/FAIL/NOT RUN
PASS: inventory count 107 verified on disk; licence verified; 10 missing icons made 32x32; HUD mocks at 720p+1080p; touch sizes measured in px; A-114 one blade only, ult locked, RED telegraph only.
FAIL: none in scope. Known weak: blade guard chunky, stamina leaf may read as item not stamina — user look verdict owed.
NOT RUN: device POCO touch/FPS, in-engine integration (no combat/town code edited), independent QC, user verdict, font choice (DejaVu placeholder), notch/punch-hole, colourblind check.
Candidates only — nothing final/done.
