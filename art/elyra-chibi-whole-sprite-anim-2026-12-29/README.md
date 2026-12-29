# Chibi Elyra whole-sprite animation (candidate)

User direction 2026-12-29: keep working from the 1px-outline chibi, **whole sprite only — no layers**.
Every frame below is one whole sprite cell; no layer files are produced or needed.

- Source: S composite cell from `elyra-chibi-layers-v2-2026-12-29` (108×162, pivot 54,157, 1px outline).
- Sheets (transparent, whole sprite): idle 6f @190ms, walk 8f @130ms, run 8f @80ms, dash 4f @70ms.
- Limb stride baked into frames: legs scissor around hips, arms swing opposite around shoulders,
  bob/lean/squash per cycle; alpha binarized (0 semi-transparent px), feet never below pivot y=157.
- Arena proof: `arena_numbered_proof.png` (1 idle / 2 walk / 3 run / 4 dash) and `arena_proof.gif`
  (run in, dash with whole-sprite ghost afterimages, idle) on a simple procedural field arena + dummy.
- Regenerate: `python3 make_whole_sprite_anim.py`. Manifest: `manifest.json`.

Honest flaws: stride is baked region rotation of the whole sprite, not hand-redrawn limb frames —
cape/centre panel still hide much of the legs front-on, arm swing reads mainly via skin patches,
dash is front-facing (no side dash pose), S direction only (no SE/E/NE/N rows yet),
halo diamond still purple, ~3-head proportions. Candidate only, not final, Gate 1A 0/18,
Unity/device/playtest NOT RUN, user look verdict owed. No weapon/VFX.
