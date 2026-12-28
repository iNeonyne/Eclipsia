# Elyra 2D MC v2 — HD-2D pixel rework (candidate)

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Playbooks: 04 pixel design for bigger HD-2D characters, 01 §11 HD-2D presentation, 05 §16D 2D rig, 30/31 identity.

- Concept-led body regenerated (black cloak, purple lining/scarf only, white bob, red eyes, broken gold halo, skin hands, full health), no baked shards.
- Downscaled + palette-quantized to 36 colours, binary alpha, 1px dark-violet selout, hand-fixed red eye clusters.
- Cell 128×160 (Playbook hero tier), sprite 84×150 px incl. halo/cloak tail, feet baseline near cell bottom.
- 12 white crystal shards on a separate layer, same cell — never baked into body.
- Files: body / shards / composite 128×160 PNGs, dark+light 4× preview with actual-size cell, make_sprite.py, raw generation kept.

Limits: single south-facing idle pose only; 8 directions, rig layers, walk/combat clips not yet made. Proportions still slimmer than 4–4.5-head proposal. Not integrated in Briarford, device proof NOT RUN. Candidate, Neonyne look verdict pending.
