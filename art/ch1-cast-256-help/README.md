# Cast 256 help — Elyra despill + Tomas/Vey (CANDIDATE)

Agent 2/16. Candidate only, not final, Gate 1A not passed. No deletes by this
agent, no APK/publish/GitHub push, no canon changes. Ground/env files untouched.

## Elyra C hood-off despill
Only pixels in the validator magenta/vivid-purple bands were desaturated
toward luminance until exiting both bands (10,508 px). Alpha, dimensions,
grid, foot row and opaque count unchanged; identity unchanged (purple scarf
now muted plum, still purple-family).

- Before: magenta 0.132% (2,465 px), vivid purple 0.5522% (10,308 px) — FAIL vs 0.05/0.5 limits
- After: magenta 0.0%, vivid purple 0.0%, semi-alpha 0 — PASS
- Copies updated identically (md5 a8ab9854…): `Assets/Resources/Production256/CHAR_ElyraCHoodOff_Sheet_256.png`
  and source `your_files/elyra-c-approved/elyra_C_hood_down_body_8dir_6frame_256ppu_cell512x768.png`.
  Note: the Presentation pair copy was already removed by a parallel dedupe
  agent during this ticket; if it is restored it must be re-copied from Resources.
- `validate_ch1_art256.py` now reports zero magenta/vivid-purple fail lines.
  It remains red overall for other agents' items (pair-tree gaps from dedupe,
  canvas-vs-Android-cap density) — not palette.

## Tomas Reed + Captain Vey sheets (candidate, not integrated)
- `cast256_tomas_8dir_7frame_256ppu_cell512x768.png` — 3584×6144, rows
  S,SE,E,NE,N,NW,W,SW; cols idle0,idle1,walk0..3,act; cell 512×768, foot 640,
  height 344 px all directions. Magenta 0.0208%, vivid purple 0.1003%, semi-alpha 0.
- `cast256_vey_8dir_7frame_256ppu_cell512x768.png` — same grid, height 368 px.
  Magenta 0.0143%, vivid purple 0.0322%, semi-alpha 0. **Vey is Ch.3-facing
  candidate only; do not wire into the Chapter 1 spine.**
- Identity from legacy CastHD refs: Tomas olive flat cap, green tunic/brown
  vest, patched trousers, staff, map scroll (act = offering scroll); Vey navy
  hooded cloak, muted red cross, sheathed sword (act = halt/order hand).
- Salvages (generation cells wrong, documented in manifest.json): Vey NE/N/NW
  walkB mirrored from walkA (cells held Tomas), Vey W idle from walkB,
  Tomas SW idle/walk mirrored from SE (garbled/back cells).
- Derived frames: idle1 squash, walk1/walk3 bob — same method as existing cast.
- `cast_side_by_side_S_idle_white_dark.png`: Elyra C, Nia, Maren, Alba, Tomas,
  Vey at true relative scale, white top / dark bottom. Tomas/Vey read in-family;
  pixel clusters slightly chunkier than Elyra C (known cast256 limit).

## Integrator next steps
Register CHAR_Tomas/CHAR_Vey candidate sheets + metas (256 PPU, point filter)
in the Production256 manifest(s) per current dedupe/split convention, wire
Tomas as Millow NPC if/when scheduled, keep Vey unwired until Ch.3.
Independent QC + in-engine playtest + device proof still owed before final.
Strictly-final remains 10 HD props.
