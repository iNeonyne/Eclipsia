# A/B decision pack — NPC cell height 1.8 / 2.07 / 2.9 (cycle5)

Disjoint prep, nothing applied. One shared scale: `pixel_size =
cell_m / 384`, feet y368, figure m = figure_px × pixel_size, plate =
figure + 0.28 m. Ortho 9 locked (`CAMERA_ORTHO_SIZE`, main.tscn
size 9.0). Machine-checked: `test_cycle5_ab.py` PASS (39 asserts,
incl. drift alarms on every anchor below).

## Recommendation: 2.07 provisional default; capture A/B before lock

**2.07 is kit-parity** — the only option where bound sprites match
the 5 kit bodies that remain in town and the existing world scale.
Cycle5 patch ships it as the provisional `NPC_CELL_M` so applying
before the decision cannot break town scale; flipping the one const
is the whole A/B. Lock still needs the ortho-9 capture + Neonyne
look verdict (NOT RUN).

| anchor (tree, verified cycle5) | 1.8 | **2.07** | 2.9 |
|---|---|---|---|
| Alba 308px vs kit 1.66 m | 1.44 (−13%) | **1.66 (±0%)** | 2.33 (+40%) |
| Maren 336px vs kit 1.82 m | 1.58 (−14%) | **1.81 (−0.5%)** | 2.54 (+39%) |
| Nia 262px vs kit 1.45 m | 1.23 (−15%) | **1.41 (−2.6%)** | 1.98 (+37%) |
| Elyra 349px figure / % ortho-9 | 1.64 m / 18.2% | **1.88 m / 20.9%** | 2.64 m / 29.3% |
| Guard 352px (tallest NPC) | 1.65 m | 1.90 m | 2.66 m |
| Messenger 258px (child) | 1.21 m | 1.39 m | 1.95 m |
| Cell / feet offset / cell width | 20.0% / 0.825 / 1.20 m | 23.0% / 0.949 / 1.38 m | 32.2% / 1.329 / 1.93 m |
| Alba plate y | 1.72 m | 1.94 m | 2.61 m |

Full figure table (m): shrine 338 / inn 330 / scout 322 / smith 326
= 1.58/1.55/1.51/1.53 @1.8 · 1.82/1.78/1.74/1.76 @2.07 ·
2.55/2.49/2.43/2.46 @2.9.

## Why not the other two (as NPC cell, in this town, today)

- **1.8** (char-scale lane standard, Elyra 18.2% = Playbook 31
  18–22% band): coherent ONLY if everything rescales with it.
  With 5 kit bodies staying (repairer 1.70, trader 1.74,
  villager_man 1.76, woman 1.62), bound Alba/Maren/detailed
  adults (1.44–1.65) read as children beside kit villagers, and
  every adult stands under the 1.7 m greybox door. Choosing 1.8
  = also rescale kit BODY_SPECS, door/awning (2.0 m), fence —
  a world-scale change, not an NPC const. Valid if coordinator
  wants that; cost it as such.
- **2.9**: was never an NPC-cell value. It is the Elyra
  controller's `display_height_m` on a **640×1024 canvas**
  (figure ≈97% ≈ 2.81 m), A/B'd at **cam size 12** (23.4% of
  screen) before the ortho-9 lock. Copied onto a 384 cell at
  ortho 9 it makes NPCs 2.33–2.66 m (+40% vs kit neighbours,
  guard 56% taller than the door, plates ~2.9 m, cell 1.93 m
  wide in 2.2 m lanes). Cycle4 patch defaulted to it; cycle5
  fixes that. Reject as cell; keep only as capture control if
  Neonyne wants the giant read proven on screen.
- **2.07 caveats**: Elyra 20.9% is top of the 18–22% band
  (matches "bigger-than-Octopath" direction); Maren/guard stand
  6–12% over the 1.7 m greybox door (door is greybox-short vs
  kit Maren 1.82 already — env lane may raise doors; do not
  shrink characters to fit a greybox door). Nia/messenger read
  ~1.4 m, older-child, consistent with kit Nia 1.45.

## Elyra parity — do not compare raw numbers across canvases

NPC cell C ↔ Elyra figure parity (349px): controller display =
349·C/384/0.97 → **1.8→1.69, 2.07→1.94, 2.9→2.72**. Current
controller 2.9 = 2.81 m figure = 31.3% of ortho-9 screen: she
towers over NPCs at EVERY cell option until retuned (or the
256×384 Elyra lane replaces the controller, then same cell =
automatic parity). Preserving her ortho-12 screen read at
ortho 9 = display 2.175, figure 2.11 m, equivalent NPC cell
2.32 — between 2.07 and 2.9, i.e. even "keep Elyra as judged"
does not justify cell 2.9. Capture A/B MUST retune Elyra per
option (table above) or NPC scale judgement is contaminated.

## Capture protocol (integrator, after apply; NOT RUN here)

Same town framing, ortho 9, HUD on, three shots differing ONLY in
`NPC_CELL_M` (+ Elyra display per parity table): (1) plaza —
Alba/Nia/Maren + Elyra + kit villager_woman/man + door in frame;
(2) inn front — innkeeper vs re-staged woman/child at well;
(3) E road — guard/scout pair vs signpost/hearth. Judge: bound
vs kit neighbour height, door clearance, plate vs roofline,
lane crowding (cell width), phone-size face read. Then lock:
set const + Elyra value in same commit, update this pack's
verdict line. Device/touch/FPS/playtest: NOT RUN, unchanged.
