# Source

Original Eclipsia skill, written 2026-12-30, docs-only, no scripts,
nothing paid, no external skill copied. Gap check: `level-map-editors`
owns Tiled/LDtk authoring and export, `blazium-tilemap` owns native
TileMapLayer painting, `art-qc` owns scoring, `cainos-style-copy`
owns the Cainos style bible — none owned transition mask math
(Wang/blob reduction, three-terrain junctions), cuts/seams/
repeat-lock criteria, or the 3×3/4×4/10×10 proof contract. This
skill owns only that, plus the user rule "use autotile, don't
hand-make transitions".

Method sources credited generally (standard, widely documented
techniques, restated in our own words): Wang tiles and corner/blob
autotiling with the 47-tile reduction; marching-squares/dual-grid
terrain; Tiled terrain sets and Wang sets (Tiled editor,
GPL-2.0-or-later; docs at mapeditor.org); LDtk IntGrid + AutoLayer
rules (LDtk, MIT); Godot/Blazium TileSet terrains and peering bits.
Eclipsia-specific locks (Chapter 1/Briarford, Cainos Basic 32px
anchor, QC ≥70 move-on, maker never self-QC, candidate ≠ done,
device NOT RUN) come from the user's studio rules recorded
2026-12-29/30. No Cainos art, hexes, or store assets are reproduced
here; raw store PNGs stay out of the repo per studio rule.
