# Elyra Tripo reference images

Made 2026-12-29 from the user turnaround sheet (`source-turnaround.jpg`,
1344x756). Each view cropped, background removed (rembg isnet-anime +
background-gradient mask repair for the black dress), placed on plain
mid-grey (#b0b0b0 — separates white hair and black dress), 1024x1024,
same scale and feet baseline in all four views. Title/labels/grid removed.

Upload to Tripo multi-view in this order: front, left, back, right
(`elyra-tripo-front.png`, `elyra-tripo-left.png`, `elyra-tripo-back.png`,
`elyra-tripo-right.png`). Contact sheet is for viewing only, do not upload.

Caveats:
- Source figure is only ~632px tall, upscaled to ~890px; detail is soft.
- Tripo will copy what it sees: long purple scarf tails, halo ring,
  centre front panel, heeled boots, blue spine core (back).
- Minor cutout remnants: faint dark patches behind legs, tiny speckles
  on back panel, small floor shadow under feet.
- Candidate reference only — not final art, user look verdict pending.
- Free-plan Tripo output is public/non-commercial (test only).

Regenerate: `python3 make_refs.py` (needs `cutout-anime.png` present).
