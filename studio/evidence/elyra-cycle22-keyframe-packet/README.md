# Elyra cycle22 — keyframe approval packet (with daggers)

Date: 2026-12-28. Status: **candidate only — Neonyne look/identity
verdict NOT RUN, not integrated, strictly-final art 0.**
Goal: lock ONE keyframe look, then copy style to all dirs/anims
instead of redoing sets. No git/game/workflows edits by this packet.

## Show Neonyne these
- `APPROVAL-keyframe_dark.png` — S ready+daggers / E / N back / W, master scale, dark bg
- `APPROVAL-keyframe_light.png` — same, light bg
- `APPROVAL-keyframe_dark_cellscale.png` — runtime cell scale check
- `south-daggers/preview_grip_{left,right}_zoom.png`, `preview_face_zoom.png`
- `turnaround/preview_spine_zoom_dark.png`

## Verdict questions (only Neonyne can answer)
1. South ready+daggers: is this Elyra? Approve as style keyframe, or what changes?
2. Daggers: length/grip/blades-down pose right?
3. North spine: 8 blue orbs in gold frame — right, or softer/no frame?
4. Scarf: tail length/volume right (E/W streaming tail)?
5. Face/eyes/halo at cell size: readable?

## What was fixed vs cycle21 (measured)
- South daggers (`south-daggers/`): short dual crystal daggers, faceted,
  glowing white cracks, gold guard/pommel, black grip seated in both
  glove fists with finger-wraps; weapon+effects true layers;
  validator --mc-ready PASS 7 files; purple 9.11%; blue front 0;
  feet 736/368; exact recomposite master+cell; 126 colours.
- Turnaround N/E/W (`turnaround/`): halo unified thin ring top y18
  1 component interior transparent; north spine rebuilt as 8 separated
  blue orbs y188-298 upper-back->waist back-only (E/W blue 0);
  scarf-layer head severing bridged (detached max 45-48px);
  dark edge median lum 98 = south; validator --mc-ready PASS 21 files
  no WARN, cell PASS 3 files; feet 736/368; exact recomposite.

## Independent audit of cycle21 (`AUDIT-cycle21-fails.md`)
Conformance FAIL all cycle21 sets; maker validator PASSes don't test
diagonals/orb-count/layer-purity/grip/centre-panel/face. Blocking:
diagonals derived not turnaround, spine merged/speckle, layers impure,
purple >15% in c21a, dagger/grip defects, centre tongue, face offset.
This packet fixes spine/halo/dagger-grip/layers for S/E/N/W keyframes;
diagonals + animation FAILs remain for after keyframe approval.

## Honest limits / NOT RUN
- Inherited south-keyframe issues still visible: pointed centre panel
  between thighs, choker band, grey hem rim, oversized dark-red eyes,
  eye midpoint off-centre (audit §) — fix after verdict, or now if ordered.
- E/W/N derived from cycle21-a transforms, not hand-authored;
  south arms not re-posed (idle pose + daggers).
- Look verdict, integration, device: NOT RUN. Nothing final.
