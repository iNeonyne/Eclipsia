# Ch1 far screenshot — real in-engine, 2026-12-29

Blazium 0.9.149, Xvfb real renderer (not --headless dummy), main.tscn,
new game, UI/Label3D hidden, rig frozen, 1280x720.
Script: game/tools/capture_ch1_far.gd (based on capture_town.gd).
Import exit 0 first; capture exit 0; FARCAP PASS x3, draws ~214-215.

- ch1_town_whole52.png — ortho size 52, whole Briarford town readable
- ch1_town_far90.png — ortho 90, whole ground diamond + town far
- ch1_town_far140.png — ortho 140, very far, town tiny

Honest limits: this is Briarford 3D town only. West route
(crater/sanctuary/gate/Remnant) is separate 2D-scale layout data
(west_layout.gd, 3400x1500 px) not present in the 3D main scene,
so no single true in-engine far shot of all Ch1 exists yet.
Grey untextured M2 meshes visible mixed with old textured houses.
Ground plane edge/background visible at far zoom. Candidate only,
Gate 1A 0/18, Ch1 NOT READY, device NOT RUN.
