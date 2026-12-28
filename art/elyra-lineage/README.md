# Elyra lineage candidate — NOT final (audit order 2, 2026-12-28)
See LINEAGE_DECISION.md (one lineage + frozen references) and ANIMATION_SET.md.
Build: `build_lineage.py` (Blender 5.2.4 headless, deterministic). Validate: `validate_glb.py`.

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

| | dialogue | gameplay |
|---|---|---|
| GLB | elyra_lineage_dialogue.glb (9.6 MB) | elyra_lineage_gameplay.glb (7.5 MB) |
| Tris | 91,368 | 46,051 |
| Meshes / surfaces | 20 / 23 | 20 / 23 |
| Materials | 8 zones | 8 zones (same) |
| Joints | 64 | 64 (same rig+sockets) |
| Shards | 12 separate shard_00..11 | 12 |
| Anims | dash, death, dualblades_contact, hurt, idle_loop, run_loop, talk_loop, walk_loop | same |
| Face morphs | yes | yes |

Proof: GLB JSON parse PASS both; contact_sheet.png (iso/front/back/face, idle) +
pose_sheet.png (run/hurt/death/talk/dualblades/walk/dash) Cycles CPU ortho.
Identity reads: white bob, red eyes, gold ribbon halo/ear units, black cloak,
purple scarf/lining only, skin hands, 12 white shards.
Owed/FAIL: face lash/brow repaint (alpha strips removed), hair strand texture
(flat white), halo rune emissive (merged gold), death pose ground settle,
deformation/clipping review in motion.
NOT RUN: Blazium import, in-engine capture, device/FPS/touch, Neonyne verdict.
No game integration (perf lane), nothing published/exported.
