# Story -> Concept -> Character pipeline

Owner gate: **show concept art, owner verdict BEFORE character build.** Proof stops at gate; no sprite/model built beyond anchors/cut list.

## Research basis (similar games first)
- Octopath: concept artist != pixel artist (Ikushima -> Morimoto), exaggerate signature parts, limited colours/strong contrast. Lesson: brief must name signature items + cut list.
- Eastward (~70k hand frames) / Sea of Stars (8-angle, years lighting): hand cost warning. Lesson: tier NPCs, prove one direction first.
- Chrono Trigger small field sprites: 128px is hero-close size, anchors must read native.

## Pipeline
Story/canon extract -> cast registry -> brief -> prompt template -> free generation -> canon/standard review -> independent QC 85+85 -> **OWNER ART GATE (stop, show pictures)** -> anchors/cut list -> MC/NPC character_pipeline handoff (128/4head/160cell/8dir/64/dark/normal/1080) -> temporal/in-engine/POCO/owner final.

Tool: `~/workspace/tools/story-concept/story_concept.py` + `cast.json` (9 characters: Elyra, Nia, Maren Holt, Sister Alba, Tomas Reed, Captain Vey, Selene, Corvin, Battlefield Remnant). Skill: `~/workspace/custom-skills/story-to-concept/SKILL.md`. Repo doc: `studio/STORY-CONCEPT-PIPELINE.md`.

## Proof (stopped at owner gate)
- Elyra: brief/prompt/review/handoff + concept sheet (scratch-generated earlier, reused as pipeline input).
- Sister Alba (NPC): brief/prompt/review/handoff + newly generated concept sheet free.
- No character sprite/model built in this proof. Anchors/cut list only.

## Excluded money list
Retro Diffusion, Tripo/Hyper3D/Meshy credits, Aseprite, TexturePacker, REAPER, Sentry, Play fee, paid packs/skills/generators. Free only: Muse image gen, Krita, Pixelorama, LibreSprite, Unfaker, Pixel Snapper free CLI (ban lifted, merit), rd_mimic/sprite tools, Marmor, Blazium.
