# Elyra rig packs inspect 2026-12-29

Candidate source only, not final/rig-ready, Gate 1A 0/18.

- Pack1 Elyra_Rig_Artwork_Source_Pack_23_lymy.zip 5.7M, 12 files: 10 crops + original atlas + README. Complete zip.
- Pack2 Elyra_Modular_Art_Parts_24_d4jt.zip 2.8M, 4 entries: atlas 1536x1024 + README only. Complete zip, no individual parts.
- Pack1 crops alpha 255 everywhere: opaque grey/purple background baked, neighbour pieces cut at edges. Not usable layers.
- Atlases alpha max 254, ~1.16-1.19M semi pixels, dirty fringe/glow, no fully opaque pixels.
- No pivots, manifest, rig, animation, common canvas, named individual parts.
- Directions: front full body, front/back torso, front/back/side hair shells, side/front legs. No SE/E/NE/N direction sets.
- Painted-under partial: torso/hips/legs some complete shapes; arms/hands hollow cutouts, heads hollow/no neck, cloak/scarf merged shapes, joints not split upper/lower cleanly.
- Locked design match: symmetric cutouts/thigh boots/arm bands, purple major, strong gold, centre panel, white bob crimson eyes. Conflicts: halo eye/rope with dangling purple crystal (lock complete thin gold diamond top, no floating crystals), crystal VFX separate parked, face younger/cuter, cloak bell huge hides stride.
- Video style: painterly-pixel detailed, darker/heavier than bright soft reference; at 140-170px purple/black/white reads, gold/eyes/detail mostly vanish, black merge.
- Verdict: good source/reference for manual cleanup S direction; FAIL rig candidate as delivered. Next isolate/clean alpha, split joints, paint under, pivots, redraw halo, simplify/brighten for 150px, then rig test.
