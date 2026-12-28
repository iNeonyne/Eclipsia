# Walk-test + telegraph-readability proof plan (after freeze; NOT RUN yet)

Canonical detail: `~/workspace/your_files/ground-fix2-proof/`
(01 walk, 02 telegraph, 03 frozen gate, 04 recapture, 05 scoring,
fixtures-proof.json). This file is the lead execution order; the proof
pack owns fixture coordinates. Real Unity captures only, internal only
(screenshots to Neonyne OFF), candidate labelling on every file.

## Camera / capture contract (every shot)

2400×1080, ortho 6.0 (close fixtures 3.5 where stated), iso rule
`GroundToRender(focus, band) + (0,+1.2)`, Elyra at focus+(-1.2,-1.6)
unless fixture overrides, same facing/idle, day stage, animated water
frozen t=0. Per capture: colour + grayscale + 50% (1200×540) + JSON
sidecar (fixture, focus, band, ortho, Elyra pos/facing, freeze stamp,
magenta px, per-view renderer + ground-group counts — never session-
cumulative, materials present, staged/unstaged, before-pair ref).
Pairs labelled `fix1 → fix2`; original pair only Briarford market.
Contact sheets generated AFTER captures; mtime newer than every capture.

## Gate first (03 checklist)

Freeze announced, stamp recorded (time Asia/Damascus + hash manifest),
no Unity process holding project, licence verified. Compile clean,
`run_self_tests.sh` exact count, `run_gate.py` stamped (RED/UNFROZEN =
cannot pass), validators (west-map, Tiled, level-walk, collision/
sorting, gate1a geometry, naming, art256 0 ground entries, benchmark),
field metrics vs gates, mutation check, atlas pages recorded.

## Walk W1–W10 (01) — sorting/collision/shadow

W1 market stall+well loop (42,-32); W2 house row fronts/behind corner;
W3 sanctuary stairs/court (16,13) b1; W4 Aldenmere shelf lip (12,56) b1;
W5 Millow yard (-42,-30) roof-artefact regression; W6 millrace banks +
footbridge (-51.9,-24), Elyra NOT in channel; W7 ford cross both ways
(50.7,-31.5); W8 graves weave (6,-37.5); W9 arena perimeter (0,27) b2;
W10 S5 board rebuilt in production art (grey slabs = automatic FAIL).
Pass: occlusion = foot-Y/band at every waypoint, no pop at crossover,
feet never in blocking footprint/roof/deep water, shadow centred
±0.15u, collision stop = readable edge (water/cliff/ford), footstep
surface recorded. Grayscale+50% for W1/W3/W4/W10.

## Telegraph T1–T10 (02) — readability on new ground

T1 boss slam, T2 sweep cone, T3 boss pool (clearing 0,27); T4 cone+
circle crater (7,1); T5 circle on corruption (-44,40); T6 circle+line
cobble market (staged, labelled); T7 heavy ring marble sanctuary
(staged); T8 rusher line banner road (42,-16); T9 circle marsh
(50.6,-51); T10 S6 board 4 shapes × 4 materials. Freeze ≥0.85 lock +
mid-windup; tier in sidecar (.45/.60/.85/1.05s). Pass = safe area
identifiable at 50% grayscale <1s on every material (reviewer yes/no
per shot), drawn shape == strike shape, enemy separable on
corruption/ash, no pool rectangle/frame line loudest, telegraph edge
not sorted under decals. Known drawn≠strike P0: capture as-is, reviewer
scores; ground pack does not fix it and must not stage around it.

## Recapture 23 fixtures (04)

15 fixtures + S1–S6 + S2/S6 details, same camera as fix1; restaging:
Elyra out of millrace/marsh channel, Millow yard on ground, S5
production art, S3 junction-as-place, S4 no foam lines/marsh checker,
S1 ortho 6.0+3.5 with tuft habitat (none on marble/paving).
Count check: derivatives = 2× captures, sidecars = 1×.

## Verdict

Independent reviewer (made none of fix2/Q-2/Q-0 ground) scores sheet 05
(D1–D8, R1–R12, P0-1..5). Any bold FAIL = send back, 0 final. Final
needs consistency + measured rubric + in-engine playtest + device proof
where applicable (scene/Gate POCO level, not per-tile). NOT RUN /
BLOCKED downgrades verdict and is named. No Final Assets promotion,
no APK/publish without Neonyne go.
