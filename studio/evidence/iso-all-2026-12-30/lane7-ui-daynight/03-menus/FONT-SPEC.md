# Font spec — candidate, SPEC ONLY (no font bundled)

- **status**: SPEC ONLY - no font file bundled, license check + user pick owed, final 0
- **role**: dialogue/menus/HUD numerals; must read at 720p on POCO X6 Pro, arm's length
- **style**: chunky pixel / humanist, warm, Cainos family; not thin, not sci-fi
- **sizes_px_at_720p**: {'dialogue': 28, 'menu_item': 26, 'menu_heading': 34, 'hud_numeral': 24, 'small_label_min': 20}
- **line_height**: 1.25
- **letter_spacing_px**: 0
- **colors**: {'text': '#F0E4C8', 'heading': '#C6A740', 'disabled': '#8A7A63', 'outline': '#4F2913', 'shadow': '2px warm brown, no black'}
- **outline_px**: 2
- **safe_area**: keep text >=48px from screen edges (notch), touch targets >=64px
- **coverage_needed**: ['Latin', 'Arabic (localization check owed)', 'digits', 'punctuation']
- **candidate_classes_to_license_check**: ['pixel bitmap (e.g. VT323/Silkscreen class)', 'humanist sans fallback for Arabic']
- **engine**: Blazium LabelSettings + FontVariation; MSDF off for pixel font, nearest filter
- **proof_note**: proof_menus uses DejaVu Bold as PLACEHOLDER metrics demo only, not the game font
