# Eclipsia Ch1 UI — production-candidate (SPEC F-01..F-09)

Status: **production-candidate, awaiting Neonyne verdict. Not wired** — no code
touched, no wiring conflicts. Installed to
`Assets/Presentation/Production/UI/{HUD,Dialogue,Menus,SanctuaryMenu,Cards,BossObjective,Icons,Screens}/`
with sprite .meta (BILINEAR filter + mipmaps for this AA UI tier — decision
recorded in manifest `filtering_decision`, QC #7; world pixel sprites stay
point/PPU48 — 9-slice borders from `ui_manifest.json`).

Style: navy-black plate / gold trim / white crystal (canon §26). Purple =
corruption only (boss bar/marker, corruption icon) — no purple UI trim
(QC-UI-AUDIO #3 fix). SPEC signal rules honoured: HP pale green-white,
repair GOLD, ult white-violet (locked grey hatched in Ch1). Colour never alone: labels/reasons are UI-side and
required (locked Skill2/3 = CRYSTAL UPGRADE, Ult = CH.8, Form button hidden
in Ch1 — asset exists for later forms).

Contents (113 sprites): 9 HUD buttons × normal/pressed/disabled/locked
(basic Dual Blades, dash, Dawnbrand, skill2, skill3, ult, form, repair,
interact), cooldown veil (Unity Image Radial360), ready-pop ring, HP/repair/
ult/boss/enemy bars (frame+fill+ghost, shield overlay, LOW pulse frame,
repair cost tick), stick base/knob, dialogue plate/name/choice/backlog +
skip/auto/backlog/advance, menu/save/sanctuary/card/boss-nameplate plates,
toggles/slider, sanctuary/objective/interact/pause/map icons, 8 map markers,
service/material/element/corruption/status icons, tree nodes (F-08 Should),
logo + app icon 1024, damage-number atlas (96×128 cells).
Sheets: sheet_buttons_{dark,light}, sheet_icons_markers_{dark,light}.
Previews (mocks, not in-game): preview_hud_mock (correct Ch.1 kit: Form
hidden, Skill2/3 locked Crystal Upgrade, Ult locked Ch.8, sanctuary-safe +
interact + repair READY/cost tick), preview_dialogue_mock (MAREN name plate
anchored inside plate, stage line italic/no plate, skip/auto/backlog
labelled, honest single-node fast-travel header), preview_logo_proof
(filled gold logo on dark + white), preview_markers_proof (8 distinct
silhouettes labelled, 32px + greyscale, dark + light; enemy pack = claw
slashes, no red X).

Hooks for integrator: replace OnGUI TouchHud/DialogueBox visuals only;
HudLayout geometry unchanged (buttons authored 256, display 144–152 ref-px);
event-driven HUD values drive bar fillAmount + ghost drain; cooldown veil
fill = remaining fraction + seconds label; denied = toast reason + H-01
denied sound. F-09 font: Liberation Sans (regular/italic/bold/bold-italic) + Liberation
Serif Bold display, SIL OFL 1.1 — TTFs + LICENSE.txt + bitmap atlas +
coverage record in `font/` + FONT-README.md, installed to
Production/UI/Font/. Logo = filled gold + navy outline + white crystal
(readable dark + light). TMP SDF generation is the wiring-time step. F-08 illustrated map fragment not authored
(Should) — frame + markers only.
Generators: make_ui.py + make_ui_extra.py + make_font_assets.py +
make_previews.py (copies in this folder; run in that order).
