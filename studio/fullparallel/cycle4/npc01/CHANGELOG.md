# NPC-01 changelog / rollback
- scripts/world/npc_staging.gd: 8 Sprite3D billboards -> candidate
  low-poly merged-mesh bodies (1 draw/NPC), idle sway/breath,
  face-player <=6 m else home facing, nameplates kept.
- scripts/ui/cast_catalog.gd: appended BODY_SPECS + npc_body_spec()
  + validate_bodies() only; no existing entries changed.
- Rollback: restore npc_staging.gd.bak / cast_catalog.gd.bak in
  this folder over the two files above. No other files touched.
  (Old billboard PNGs untouched on disk.)
