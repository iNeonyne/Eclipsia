---
name: chibi-character
description: >
  Chibi character proportions and readability for Eclipsia — head/body
  ratios, leggy-vs-squat silhouette, face/eye placement, hair volume,
  VRM/MToon/spring-bone import into Blazium, 640 pixel proof. Use for
  Elyra/cast chibi decisions and Mazat/Morphora/Marmor chibi builds.
  Hair/eyes craft = eyes-hair; cape = cloth-cape; editors = mazat-morphora.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Chibi character (Eclipsia)

Owner context: chibi Elyra concept exists, adult concept5 identity
also frozen — style not finally locked, character making paused/
owner-directed only, Mue1 only, no Blender. Judge in-engine 640,
uniform scale only (non-uniform = squished defect), 64 palette.

## Proportions (the repeated failure axis)
- Target ~2.5–3 heads tall, **chibi-but-leggy**: head big, but legs
  long enough to read strides/boots; cape/hem to ankles if ref says so.
  IQC precedent: short stub legs + knee cape scored silhouette 13/20
  and broke the match alone. Measure leg:torso:head on the ref,
  write ratios down, build to numbers not vibes.
- Head width ≈ shoulder width or wider; hair volume wider than head,
  layered locks with air gaps — helmet dome / petal scales = FAIL.
- Hands/feet slightly oversized, pointed/simple; comb fingers and
  blob feet disappear at 640, simplify before adding detail.
- Silhouette test: black-fill front/back at 640 must identify the
  character (halo gap, hair shape, cape split, scarf tail) with no
  colour. Fail = fix proportions before any detail pass.

## Face
- Eyes big, low on face, almond/half-lidded if ref says so — round
  red discs + brow bars read doll, scored face 10/15 precedent.
- Fringe overlaps eye tops slightly; forehead gap fringe↔brows small.
- Pale skin vs hair value separation; grey-tan skin = colour FAIL.
- Face detail budget: eyes + blush/nose hint only at 640; HQ-only
  detail is waste and usually noise.

## VRM / MToon / spring import (Mazat route)
- VRM 1.0 carries humanoid rig + springBone + MToon materials.
  Blazium stock glTF import may drop spring/MToon semantics —
  verify what survived (bones, blendshapes, materials) on import,
  never assume. Free godot-vrm forks exist (VRM importer + MToon +
  spring runtime, Godot 4.3+) — trial in scratch, owner go-ahead
  before adding addon/script code to repo.
- Re-shade to flexible_toon + outline for pixel look; MToon colours
  remapped into 64 palette. Halo/trim gold must not go orange
  in-engine (precedent defect) — check engine shot, not editor.
- Spring chains: hair + cape/skirt only, few chains, temporal proof
  ≥30 frames for clip/flicker; POCO cost decides, townsfolk get
  rigid/cheap lag instead.
- ~29k-tri editor exports need decimate/LOD + material merge before
  crowd use; hero close-up keeps quality, far LOD cuts hard
  (fixed ortho camera = predictable screen size, see lod skill).

## QC
Front/back/head in-engine 640 vs ref side-by-side, scored axes:
silhouette, hair, face, outfit/cape, colour, engine read.
PASS ≥75 + style ≥75; 70–74 usable only; <70 redo. Three-reviewer
loops: honest scores, stuck-loop breaker at 3 no-gain rounds —
never inflate toward a target like 90.
