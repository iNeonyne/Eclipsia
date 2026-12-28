# NPC-01 staging bodies (B3) — PASS (candidate)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.

Inventory: no suitable existing 3D NPC/character model in
registry/assets (only Elyra GLBs — MC stopped, untouched; rest
props/buildings/trees). Built 8 candidate low-poly kit bodies in
code (cloak cone+capsule torso/arms+shoulder bar+sphere head+
hood/hat/cap/bun/hair+apron/pack/staff/scarf), merged 1 vertex-
colour mesh/NPC, specs in CastCatalog.BODY_SPECS (distinct palette/
height/silhouette per role, Playbook 31/47). Idle sway/breath
per-NPC phase, face-player <=6m else home facing, nameplates
(named only, fixed iso yaw — Label3D billboard text mirrored),
contact-disc MultiMesh, actor cull kept. Positions unchanged.
Proof: headless main boot clean (0 script/parse errors);
staged=8 missing=[] validate_bodies=[]; face-player tick moved
Alba yaw toward focus. Draws: staging 14 (8 bodies+5 plates+1
disc MM) = same as billboard era; lean-scene frame 21 incl
ground/shadows. Pic plaza_npcs.png real Blazium renderer, real
staging positions (6 plaza NPCs in frame; repairer/trader at
their far posts off-frame). Full-scene capture_town timed out
240s no image — lean capture used, town geometry not shown.
Defects: pawn/cone-like, stiff arms, no faces/legs/animation
clips, flat vertex colour (candidate staging, not final art).
QC owed: cycle4/5 tests assert Sprite3D bodies — update owed
(tests outside touch scope, NOT RUN); in-town capture; device.
Neonyne look verdict NOT RUN. Rollback: CHANGELOG.md + .bak files.
