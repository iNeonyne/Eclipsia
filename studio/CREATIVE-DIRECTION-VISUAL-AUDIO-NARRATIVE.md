> **HISTORY / SUPERSEDED (stale-info-audit banner 2026-12-30):** This document is from the Unity / 3D / HD-2D era and is **history/variant only — do not follow where it conflicts** with current truth: final game **2D high top-down, Cainos style anchor, Blazium + GDScript, Unity stopped** (Unity APK stopped by user 2026-12-29), whole-sprite chibi no parts/layers, A-114 one crystal blade, Chapter 1 NOT READY / Gate 1A 0/18. Current authority: `studio/HANDOFF-NEW-MUSE.md` → `studio/WORKFLOW-2026-12-29.md` → `studio/CURRENT.md` truth block. Nothing deleted; kept as variant/history.

> **SUPERSEDED IN PART 2026-12-29 (story/roadmap review):** §2 visual
> direction (HD-2D, isometric 3D world, 256x384 detailed cast, 12
> shards, chest core/ear-unit/spine-core variants) is superseded by
> high top-down 2.5D, Cainos 32x32 style anchor, chibi whole-sprite
> Elyra variant 3 elegant, no floating crystals/spine cores in idle,
> no weapon/VFX until user opens it. §3 audio and §4 narrative/canon
> remain valid; canon locks unchanged. See WORKFLOW-2026-12-29 §1/§16.

# Eclipsia — Creative Direction: Visuals, Audio & Narrative

**Decision record:** 2026-12-28  
**Authority:** Latest explicit Neonyne choices in the visual-direction session; audio direction delegated to the assistant; narrative mandate approved by Neonyne ("Yes, do that").  
**Status:** Approved high-level creative direction. Implementation details, budgets and production gates remain subject to the owning Playbooks, canon, real-renderer tests and Android validation.

> This document consolidates creative direction. It does not replace the canon GDD, Lore & World Bible, Story Bible, Art & Asset Bible, audio workflow, technical specifications, or production roadmap. Where implementation details conflict, the established source-of-truth hierarchy and owner Playbooks remain authoritative. Do not duplicate their detailed tables here.

## 1. Creative north star

Eclipsia is a story-driven dark-fantasy action RPG presented as detailed HD-2D: an isometric 3D world with richly crafted pixel-art presentation and expressive, traditional 2D pixel-art characters. Its identity should feel mysterious, emotionally resonant, tactile, atmospheric and readable during demanding action.

The three disciplines must reinforce one another:

- **Visuals:** beautiful, legible worlds with strong regional identity and memorable silhouettes.
- **Audio:** a recognisable sonic identity for Elyra, the crystal shards, the world, enemies and major story moments.
- **Narrative:** an emotionally compelling authored story in which exploration, characters, places, music and gameplay reveal the world naturally.

Quality is not measured by asset quantity or effect density. Every detail must support readability, atmosphere, character, world identity or gameplay.

## 2. Visual direction

### 2.1 Approved direction

The user selected the following visual direction:

| Area | Approved choice | Direction |
|---|---|---|
| Overall presentation | HD-2D | Isometric 3D environments with detailed pixel-art presentation. |
| Characters | Traditional pixel-art characters | Detailed 2D pixel-art sprites in the 3D world; do not silently revert to 3D character models. |
| Character detail | Very high detail | Carefully crafted faces, expressions, hair, clothing, accessories, silhouettes and combat animation. |
| Camera | Isometric / three-quarter | Isometric presentation is the default. |
| Environment style | Region-dependent | Settlements, wilderness, ruins, dungeons and divine places each have a distinct visual identity. |
| Colour direction | Contrast-driven | Palette and contrast change with region, mood and narrative state, while obeying established colour/canon laws. |
| Lighting | Cinematic hybrid | Cinematic depth and dynamic 3D illumination combined with pixel-art-aware highlights, shadows and controlled contrast. |
| Terrain | Complete terrain system | Detailed materials, natural transitions, elevation, vegetation, water and layered geography; avoid flat, featureless ground. |
| Weather / atmosphere | Full atmospheric system | Natural weather plus supernatural and regional atmospheric effects. |
| Environmental interaction | Full interaction direction | The world should react meaningfully; choose authored interactions with gameplay or atmospheric purpose rather than making every object destructible. |
| Camera presentation | Hybrid | Isometric by default, with controlled cinematic movement and zoom. Optional rotation is a researched, scoped capability—not a reason to break the current camera contract or first-area scope. |
| Combat VFX | Adaptive | Spectacular for ultimates, major abilities, bosses and story moments; restrained and readable in ordinary combat. |

### 2.2 Art craft

- Use crisp pixel clusters, deliberate silhouettes, coherent material rendering and high detail rather than chunky low-resolution pixel art.
- Buildings should feel richly detailed, warm and lived-in: layered stone and timber, dense greenery and flowers, blue-slate and terracotta roof variation, warm windows, and strong readable silhouettes.
- Ground must have material variation and natural transitions: grass, dirt, stone, cobbles, roots, flowers, rocks, paths, water and terrain forms should create believable depth.
- Use regional palettes and material language. Living settlements may feel warm and inhabited; wilderness should feel organic; ruins should feel aged and atmospheric; corrupted areas should feel visibly unnatural; divine places should feel otherworldly.
- Preserve established palette/canon laws. In particular, do not casually repurpose the reserved meanings of white, purple or red. **Blue is allowed (Neonyne, 2026-12-28, LEDGER D21): the no-blue rule is REMOVED, navy is no longer a violation, and navy-as-violation purges stop; residual navy is not FAIL.** D14 heraldry (approved 2026-12-28) stands and is not reverted: warm ink-black field + red cross/accents + gold trim for that heraldry — blue elsewhere/in new work needs no substitute or purge. Elyra (2026-12-28, LEDGER D15): fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock), 12 shards. Candidate reference only: `~/workspace/imagine_media/media-generation-edit-the-first-image-keep-elyr-0-b92ef05b-18de-4000-846a-a60d31ce266f.webp` — not integrated, not approved as final sprite; earlier pixel sprite candidate rejected. Android cues (Neonyne, 2026-12-28, LEDGER D16 as amended by D21; options 1+2 combined): at full health subtle seams, ring irises, **small glowing BLUE chest core (approved direction, supersedes no-chest-core lock)**; **dress gold reduced**; **ear-unit choice PENDING (disc / fin / none)**; when hurt, left chassis damage reveal. Ceramic doll option 3 NOT chosen. Final palette still PENDING. CAST8-03 mapping: tier 0 / full health = subtle seams, ring irises, small glowing blue chest core, ear unit per pending pick; D1 (≤50% HP) = left chassis reveal begins; D2 (≤25% HP) = left chassis reveal progressed / further exposed. No D1/D2 art exists yet; selection falls back to base honestly.
- The previously discussed 256-PPU Halo arc (Neonyne, 2026-12-28, LEDGER D17): Elyra starts with a FULL halo; it gets more damaged/cracked as she becomes more human and breaks completely at the end — halo damage = humanity progress (story arc), story-permanent and monotonic, never repaired by healing/rest/sanctuary/death-respawn, and distinct from the D16 battle-damage left-chassis reveal (HP-based, reversible by heal). Stage plan H0 full → H1 hairline crack → H2 cracked → H3 fractured/missing segment → H4 broken/absent (finale/epilogue); endpoints + permanence are canon, the chapter/beat mapping is proposal (state table in `studio/evidence/elyra-halo-arc-cycle9/`). Halo is a separate sprite layer like the shards (stage flag in save; orthogonal to CAST8-03 damage tier), so body frames are not re-authored per stage. No halo-stage art integrated/final; look verdict Neonyne's (D3). Not to be confused with the Cinder Halo skill. Legs (Neonyne, 2026-12-28, LEDGER D18): armoured legs / thigh boots KEPT; the soft cloth-leg variant is NOT chosen. Less arm armour + black cloth gloves with gold trim stay (D15). target is a visual-density reference, not a literal engine setting. Translate it into the current Blazium sprite scale, texture resolution, camera zoom and environment-to-character density. Existing 256×384 Elyra / environment-fit research and its gates remain the implementation reference.
- Maintain consistent detail, lighting response, grounding, scale and value hierarchy between the 2D cast and 3D environments.

### 2.3 Atmosphere, motion and interaction

The intended full-game direction includes:
- Rain, storms, snow, wind, changing skies, fog, mist, dust, ash and drifting particles where regionally appropriate.
- Supernatural phenomena tied to divine history and corruption, keeping corruption visually distinct from Elyra's white crystal identity.
- Responsive foliage, water and selected props; meaningful mechanisms, environmental puzzles, hidden paths and combat interactions.
- Terrain with elevation, slopes, cliffs, bridges, layered geography and readable navigation.
- Cinematic framing for important story moments and boss encounters without compromising combat control or spatial readability.

These are direction-level approvals, not permission to implement every system in the current first-area slice. Weather gameplay consequences, full destruction simulation, optional camera rotation and other costly systems require a scoped design ticket, research and performance evidence. Mood and atmosphere must not obscure navigation, enemy telegraphs or touch-screen readability.

### 2.4 Animation, VFX and UI

- Give Elyra and major characters the highest animation quality priority.
- Movement, attacks, dodges, parries, hit reactions, transitions and recoveries must communicate weight, timing and intent.
- Crystal-shard transformations and each form/element need unmistakable visual identities.
- Keep ordinary combat effects restrained enough to read multiple enemies and telegraphs on a phone. Reserve large, layered spectacle for high-value moments.
- UI should feel native to Eclipsia's world while remaining clear, accessible and touch-friendly.

### 2.5 Visual production and validation

The owning references remain:
- `docs/docs/04_ART_ASSET_BIBLE.md`
- `workflows/04-pixel-textures-3d.md`
- `workflows/24-shader-lighting-3d-iso.md`
- `workflows/05-rig-animation.md`
- `workflows/15-vfx.md`
- `workflows/50-isometric-game-design.md`
- `workflows/53-terrain-ground-roads-water.md`
- `workflows/72-weather-day-night-gameplay.md`

Research and prototype before production. Validate in the real Blazium renderer, at phone resolution, with independent QA and measured Android performance. Existing gates such as HD-2D/environment-fit/lighting-map gates remain NOT RUN until evidence is recorded. Do not label concepts or candidates as final.

## 3. Audio direction

### 3.1 Sonic identity

**Target:** emotional, atmospheric and powerful, with restraint and strong gameplay information.

Use a cinematic dark-fantasy musical palette—strings, piano, sparse plucked/harp-like tones, low pads, restrained percussion and selective choral/ethereal textures—without turning every region or encounter into a constant full-orchestra wall. Silence and quiet ambience are deliberate parts of the score.

### 3.2 Music

- Build memorable motifs for Elyra, major characters, regions and important story themes.
- Let motifs evolve as the story and characters change.
- Use adaptive music for exploration, tension, combat, bosses, sanctuary and dialogue.
- Combine vertical stem layering for moment-to-moment intensity, horizontal transitions for gameplay-state changes, and rare stingers for meaningful events.
- Give regions and major bosses distinct musical identities.
- Keep music calm and supportive under text dialogue; avoid overwhelming the reading experience.

### 3.3 Elyra and crystal-shard sound

- Elyra's crystal identity should sound bright, glassy, pitched, clean and recognisable.
- Give shard assembly, disassembly, form changes, attacks, skills and ultimate a coherent family of sounds.
- Different forms and elemental identities should be distinguishable by rhythm, pitch, timbre and impact.
- Avoid generic laser/sci-fi zaps and conventional solid-weapon draw sounds: the shards assemble into forms; they are not conventional looted weapons.
- Corruption should be sonically distinct: detuned, reversed, inharmonic, granular or otherwise wrong, never simply another elemental palette.

### 3.4 Combat and world sound

- Combat sounds must communicate information first: enemy telegraphs, off-screen danger, attack type, hit confirmation, parry/dodge success, Elyra damage, low-health danger, shard transformation and boss phase changes.
- Every important gameplay cue must remain distinguishable on a phone speaker and have a visual counterpart when accessibility or fairness requires it.
- Give enemy classes and bosses distinct signatures.
- Use surface-specific footsteps and foley.
- Build regional ambience from place-specific beds and emitters: wind, rain, water, wildlife, hearths, workshops, cloth, market murmur and the acoustic character of ruins or sanctuaries.
- Use silence and sparse ambience deliberately; avoid constant noise and repetitive stingers.

### 3.5 Dialogue and voice policy

**Retain the existing text-first, text-only dialogue direction. Do not introduce voice acting or a voice-over production pipeline through this decision record.** The previous brainstorming suggestion of selective voice acting is not adopted because the existing audio workflow and dialogue production direction specify text-only dialogue. Non-verbal UI/dialogue ticks may be used sparingly and must never pretend to be spoken character voices.

### 3.6 Technical and quality direction

- Use Blazium's native audio capabilities initially; prefer free/open tools and properly licensed/original assets.
- No paid middleware, paid APIs or licence-restricted dependencies without explicit approval.
- Mix phone-first, including the POCO X6 Pro speaker; headphones are an additional check, not the only pass condition.
- Check mono compatibility, intelligibility, loudness, clipping, latency, polyphony, loop seams, thermal/performance cost and audio streaming.
- Provide separate volume controls for music, SFX, ambience and UI; preserve clear telegraph audibility.
- Makers cannot approve their own listening quality. Record technical checks separately from the user's subjective listening verdict.

The existing owner reference is `workflows/14-audio-music.md`; it remains the detailed design/implementation authority.

## 4. Narrative and worldbuilding mandate

### 4.1 Objective

Develop Eclipsia's narrative, lore, characters, world history, factions, kingdoms, quests and storytelling to professional RPG quality. Improve the existing work; do not restart it or create duplicate lore bibles.

### 4.2 Research standard

For substantial narrative or world-design work, Muse must:
- Research comparable RPGs and relevant narrative craft.
- Study character development, emotional attachment, pacing, mystery, foreshadowing, reveal timing, environmental storytelling, faction conflict, religion, quest writing and boss narratives.
- Use credible sources and maintain a research reference library.
- Extract applicable lessons and explain how they apply to Eclipsia.
- Turn research into a concrete proposal, beat sheet, prototype or production plan; avoid endless research without a deliverable.

### 4.3 Required audit and development areas

**Main story**
- Audit overall structure, chapter progression, arc transitions, pacing, emotional highs/lows and the finale.
- Test whether mysteries are seeded fairly and revealed at the intended time.
- Ensure gameplay events and world changes carry narrative meaning.

**Characters**
- Audit Elyra's development, agency, relationships and evolving understanding of identity and purpose.
- Develop established characters' motivations, flaws, relationships, dialogue voices and consequences.
- Ensure supporting characters have clear narrative functions and are not added merely to inflate the cast.

**World and history**
- Deepen the Divine War's consequences, the Exodus, Threnos, the five regions, the eight gods, religions, political conflicts and cultural differences.
- Develop the world's current tensions and how history is remembered, distorted, disputed or used.
- Keep cultures and species nuanced; no kingdom or culture is biologically/culturally homogeneous.
- Treat places as lived-in societies, not encyclopaedia entries.

**Quests and delivery**
- Improve main quests, side quests, NPC reactions, environmental storytelling, journals, codex entries and discoverable lore.
- Make optional discoveries rewarding without hiding main-plot-critical information in missable content.
- Integrate narrative with combat, exploration, puzzles, sanctuaries and regional changes.
- Keep exposition natural, concise and grounded in visible places and player curiosity.

### 4.4 Canon locks

The authoritative canon is the latest explicit Neonyne decisions and `story/gdd-canon.md`, with the documented source-of-truth hierarchy. Preserve at least these foundations:

- The protagonist is Elyra; her original name is Aurelith.
- Elyra was created by Aevon, the Supreme God, to protect the world from the outside entity, free Aevon and absorb corruption. The creator reveal is reserved for the finale.
- Elyra awakens on an ancient battlefield without memories.
- The Divine War, Aevon's sacrifice, the trapped consciousness and the outside entity are central mysteries. Reveal them at the authored pace; do not disclose the true answers early.
- The outside entity is deliberately unnamed; its nature and origin remain protected mysteries.
- Corruption originated outside the world, is not an element and is distinct from Void. Full corruption is irreversible; early-stage corruption can only be slowed or stabilised under established rules.
- The Exodus began with the mortal races living together in the Center around Threnos. The later regional settlement pattern is not an exclusive racial homeland system.
- The eight lesser gods are individuals, not unified Protector/Purist teams or regional owners. Their philosophies are morally complex.
- Nia's death at the end of Chapter 3 is established canon and a major emotional turning point.
- Elyra's halo arc (Neonyne, 2026-12-28, LEDGER D17): FULL halo at the start, increasingly damaged/cracked as she becomes more human, breaks completely at the end. Halo damage reads as humanity progress — story-permanent, never repaired by healing/rest, and not the D16 HP-based chassis reveal. H0–H4 stage plan; chapter mapping proposal until confirmed (evidence state table). Armoured legs/thigh boots kept, soft cloth-leg variant not chosen (D18).
- The main story is authored and does not branch into player-choice storylines or alternate endings.
- The 12-chapter / three-arc outline is a working structure, not an immutable chapter-count limit.
- Preserve all other detailed canon, character knowledge tiers, reveal caps, event order, death rules, colour laws and shard identity laws in the source documents.

This list is a short reminder, not a replacement for reading the complete canon. The full canon files win over summaries.

### 4.5 Creative authority and unresolved details

Muse may independently improve ordinary narrative details and develop minor unresolved material within established constraints. It may recommend major changes, but must present evidence, alternatives, consequences and a recommendation before changing confirmed canon, character identity, central mysteries, endings or other major creative direction.

Label all material accurately:
- **Confirmed** — explicit canon or latest user decision.
- **Working** — authorised proposal, revisable.
- **Unresolved** — do not silently fill.
- **Non-canon** — unapproved idea.

Never turn an agent assumption or research finding into canon automatically.

### 4.6 Independent narrative QA

Important narrative work must receive independent review. Reviewers assess:
- Canon continuity and contradictions.
- Character motivation and voice.
- Emotional effectiveness and earned consequences.
- Pacing, exposition and scene purpose.
- Mystery, foreshadowing and reveal timing.
- Quest quality and optional-content safety.
- Environmental storytelling and gameplay integration.

The writer/implementer cannot be the sole approver. Failed material is revised or rejected, not waved through.

### 4.7 Narrative deliverables

Use and update the existing authoritative documents. Produce:
1. Complete narrative/lore audit.
2. Research report with source references and applied lessons.
3. Canon conflict and unresolved-decision register.
4. Regional/world-history and faction development proposals.
5. Character arc and relationship analysis.
6. Story-structure and chapter-outline review, with changes justified.
7. Quest and environmental-storytelling improvements.
8. Knowledge-tier and reveal-timing audit.
9. Independent narrative QA report.
10. Updated roadmap, tickets and next-cycle plan.

Existing owner references:
- `story/gdd-canon.md`
- `docs/docs/00_MASTER_GDD.md`
- `docs/docs/01_LORE_WORLD_BIBLE.md`
- `docs/docs/02_STORY_BIBLE.md`
- `docs/docs/07_DECISIONS_NEEDED.md`
- `workflows/13-game-writing-story-dialogue-lore-quests.md`
- `workflows/59-lore-worldbuilding-canon-continuity.md`
- `workflows/62-chapter-arc-structure-pacing.md`
- `workflows/63-character-arcs-antagonist-design.md`
- `workflows/64-scene-writing-craft-dialogue.md`
- `workflows/66-narrative-systems-integration.md`

## 5. Muse execution contract

- Muse is Studio Director; Neonyne remains Game Director and final authority on major creative direction and canon.
- Start with an audit of existing material and current production reality.
- Deep-research substantial work, then convert findings into actionable tickets and deliverables.
- Use maximum safe parallelism with disjoint ownership and isolated worktrees.
- Independent QA reviews important work; makers do not self-approve.
- Integrate continuously, validate claims, and report PASS / FAIL / NOT RUN / BLOCKED honestly.
- Protect existing work and source-of-truth hierarchy; no duplicate bibles.
- Prefer free/open-source tools and original/licensed assets.
- Keep the first-area/Chapter 1 production priority intact. Full-game creative direction does not authorise building later chapters ahead of the current production gates.
- Maintain local-first development. No remote push, PR, merge, release, APK upload or distribution without Neonyne's explicit approval for that action. This PR itself is separately authorised by Neonyne's request on 2026-12-28; it does not grant standing future permission.
- No publishing, spending or irreversible/destructive changes without the required approval.

## 6. First execution cycle

1. Read the complete canonical sources and relevant owner Playbooks.
2. Audit current narrative, art and audio documents for contradictions against this direction.
3. Report conflicts, stale assumptions, unresolved decisions and implementation gates before editing established canon.
4. Research the highest-impact narrative gaps and provide an evidence-backed improvement plan.
5. Create scoped tickets for visual/audio prototypes and narrative deliverables.
6. Run independent QA on the resulting documents/prototypes and update the roadmap.
7. Present a concise director's digest: what changed, why, evidence, validation state, blockers and next cycle.

**Success condition:** Eclipsia's visuals, audio and narrative feel like one coherent, distinctive game; the world is beautiful and legible, sound is memorable and informative, and the story is emotionally compelling without breaking canon or overstating production readiness.
