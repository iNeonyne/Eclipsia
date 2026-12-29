# Elyra reference directions (PixelLab inputs)

Extracted exactly from `workspace/user/files/1000536793_35_sc5o.png` (5 views:
S / SE / E / NE / N). Cape and halo NOT redrawn — only background/labels removed,
downscaled, alpha binarized. NW/W/SW are exact mirrors of NE/E/SE.

- 8 separate transparent PNGs, 128x128, binary alpha (0 semi-transparent px)
- Feet pivot (64,124); figure height 122px, bottom y=124, top y=3
- `numbered_proof_8dir.png`: 1 S, 2 SE, 3 E, 4 NE, 5 N, 6 NW, 7 W, 8 SW (3x nearest, checkerboard, red pivot)
- `manifest.json`: source bboxes, hashes, bboxes, opaque counts
- Regenerate: `python3 extract_ref_directions.py`

Candidate only, not final art. PixelLab import not run in this lane.
