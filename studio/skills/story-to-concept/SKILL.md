---
name: story-to-concept
description: Eclipsia story -> concept art -> character pipeline. Extract cast from canon, brief, prompt consistent sheet, free generation, canon/standard review, OWNER ART GATE (show art, verdict before any character build), anchors/cut list, handoff to MC/NPC pipeline. QC lock 85+85, money excluded.
---
# Story -> Concept -> Character

## Owner art gate (hard)
Concept art must be SHOWN to owner and owner verdict received BEFORE character
build starts for that character. No sprite/model/masters beyond anchors/cut list
until owner approves art. Report stops at gate with pictures + fix notes.

## Stages
0. Research similar games first (Octopath Ikushima->Morimoto exaggerate signature;
   Eastward/Sea of Stars hand cost; Chrono small field sprites). Options, not invention.
1. Extract cast from story/canon files (voice cards, gdd-canon, chapter drafts).
   Registry: `~/workspace/tools/story-concept/cast.json`. Latest owner locks win over old canon art.
2. Brief per character: role, personality, silhouette, signature items, palette, canon locks.
   Tool: `python3 ~/workspace/tools/story-concept/story_concept.py brief|prompt|review|handoff|all <id>`
3. Prompt consistent sheet: hero 3/4, FRONT/SIDE/BACK same height/baseline, expressions,
   detail close-ups, real palette strip. Exactly 4 heads stated + measured on review.
4. Generate FREE only. Money excluded: no Retro Diffusion/Tripo/Hyper3D/Aseprite/paid packs.
   Free routes: Muse image generation, Krita/Pixelorama hand concept, owner-supplied art.
5. Review vs canon + standard (128/4head/160cell/8dir/64/dark outline): proportions measured,
   asymmetry side, identity in expressions, palette real, anchors read at 128, cut list.
   Independent QC >=85 visual + >=85 style to lock; maker != reviewer; owner verdict final.
6. **OWNER GATE: show art pictures, ranked fix notes, QC scores. STOP. Wait verdict.**
7. Only after approval: anchors/cut list -> handoff MC/NPC `character_pipeline.py`
   scaffold/clean/validate/pack, prove S+walk, temporal, in-engine 1080, POCO.
Concept = reference only, redraw simplified, never trace/convert image itself.
Candidate != done. Chapter1 NOT READY / Slice NOT PASSED until evidence changes.
