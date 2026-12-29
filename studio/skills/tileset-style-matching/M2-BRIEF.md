# M2 brief — Cainos-fit env redo checklist

User verdict 2026-12-29: C2 "These don't fit at all". C1/C2 not
integrated. Before any new batch is sent:

- [ ] Style sheet from real Cainos files: exact hex ramps per material,
      outline rule/colour, detail clusters per 32x32 tile, front-face
      ratio (view angle), prop footprints in tiles, shadow
      shape/colour/offset, ground vs prop value bands.
      "Palette approximated" = automatic FAIL.
- [ ] Redraw to measurements: silhouette on tile grid → ramp mids →
      hue-shifted form shading → detail at anchor density/cluster size →
      selout per anchor → separate contact shadow → overhang breaks.
- [ ] Proof strip: each piece beside closest real Cainos prop, same
      scale, numbered. Viewer must not spot the new piece by
      palette/outline/density.
- [ ] Scene mock at game size: real Cainos ground/props + new pieces +
      Elyra-scale figure, judged at 1x first. Greyscale value check.
- [ ] Tiles: 4x4 repeat + 3x3 transition, no seam/pattern lock.
- [ ] Independent QC ≥90% citing style-sheet numbers per axis
      (palette/outline/density/angle/scale/shadow/zoning); any axis
      fail = redo before send. No self-QC, no bare "QC100" claims.
- [ ] Env only, no mobs/characters; free/licence-clean; raw store PNGs
      out of public repo; no spend/publish/push/delete.
- [ ] Candidate only — user look verdict decides. Numbered images.
