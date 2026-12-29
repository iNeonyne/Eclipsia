---
name: story-structure-game
description: >-
  Structures a game's story: act framework, branching and endings, and story beats. Use when planning how a game's plot is delivered and how player choices change it, or when a branching story grows too big to write or test.
---

# Story Structure for Games

## Pick a method first

Choose one before you draw any beats.

- String of pearls: fixed story scenes alternate with free-play stretches. You control the plot and the player stays on the story path. Pick this when the story is the main draw.
- Story machine: you write no plot ahead. The rules and systems produce events players want to retell. Pick this when the systems are the main draw.

Ask of either method: which conflicts and choices let different stories arise, how can players make the story theirs, and does play produce a good interest curve.

For modular narrative built from small recombinable pieces, see Ken Levine's GDC 2014 talk "Narrative Legos" in `references/sources.md`.

## Frame the arc

An act frame gives a story shape. Use it as a skeleton, not a formula.

- Setup: hook, world, inciting incident, first real player choice.
- Confrontation: rising challenges, major choices, consequences that compound, a midpoint turn.
- Resolution: climax, final choice, outcome shaped by earlier choices, denouement.

Give the protagonist goals, obstacles and conflicts that match what the player does in play. Space tense beats with quiet ones. Keep world logic consistent; see `quest-narrative-coherence` and `worldbuilding`.

## Plan branching

Choice trees grow fast: ten levels of three choices give a tree of 88,573 nodes (Schell's figure). You cannot write or test the full tree. Decide how you will cut it before you write branches.

1. List the choices the player must feel. Mark the rest as flags that change later text, not new scenes.
2. Converge branches where you must. Convergence cheapens the early choices, so carry their effects forward: the world, the dialogue and the available options change after the merge, even if the next scene does not.
3. Plan the endings. Equal endings rarely work: players ask which one is the real one and dislike replaying to see the rest. Prefer one ending shaped by tracked choices. If you want two endings, make each a full, different story, such as a light path and a dark path.
4. Limit story verbs. Games offer few ways to speak or act in story terms, so each choice must map to something the game can show.
5. Decide whether the player can undo. Undo removes tragedy from a loss.
6. Test every path that remains after the cuts, from start to finish.

Use `templates/branching-diagram.md` to draw the graph and `templates/story-beat-template.md` to list beats, prerequisites and consequences.

## Show consequences

A choice with no visible effect reads as no choice. Show the effect soon after the choice and again later. Do not invalidate a decision the player made on purpose.

## Pitfalls

- Choices that all lead to the same result. Players notice and feel cheated.
- Gameplay that contradicts the story, such as a hero who mourns one death after killing hundreds in play.
- Long non-interactive sequences that take control away.
- Characters who explain the plot instead of the player seeing it.
- Side stories with no link to the main arc.

## Files

- `templates/branching-diagram.md`: copy when you document branches, merges and endings, in Mermaid or as an indented list.
- `templates/story-beat-template.md`: copy when you plan beats by act, with choices and consequences.
- `references/sources.md`: read when you need the source behind a claim here.

## Eclipsia override (authority — wins over everything above)

- Canon locks: Elyra is a created guardian made by Aevon, protecting the world from an outside entity; she learns the creator truth. Her arc: protect → free → absorb/destroy corruption → lose powers → live quietly, help people, learn food/rest/care. Do not contradict or retcon these without the user's explicit decision.
- Chapter 1 first: crater → sanctuary/Dawnbrand → resonance gate → Remnant → Briarford meal/close. Chapter 2: Briarford → Village Road → Abandoned Village → Marble Road → Gate Shrine → Gate-Widow/Cinder Halo, protect Nia → Outer Aldenmere. Later chapters are parked, not deleted.
- Shape: story-driven dark-fantasy mobile action RPG, wide-linear chapters, soft story gates, free town exploration, no hard borders. Prefer string-of-pearls with free-play stretches; branching must be affordable to write/test on mobile scope — flags and carried-forward effects over huge trees.
- Tone: dark fantasy with warmth (food, rest, care, Briarford meal). Emotional beats must be playable/visible, not exposition dumps; keep cutscenes short and skippable on mobile.
- Current canon only: ignore archived Playbooks and stale docs. Where locks conflict, newest user decision wins; flag conflicts instead of silently picking.
- Companions: `dialogue-systems` (implementation), `quest-mission-design` (quests), `consistency-check` (contradictions), `content-audit` (planned vs built), `character-design-narrative` (cast/arcs/voices).
- Candidate story ≠ final: independent QC required, makers never self-QC, user's verdict final. Report PASS/FAIL/NOT RUN honestly.

<!-- eclipsia-2026-12-30-video-lessons -->
## Eclipsia video-lessons addendum (2026-12-30, authoritative)

**Scope + hook (locked):** Chapter 1 playable slice only until Gate 1A
re-proof + POCO device proof; park (never delete) non-serving work.
Hook = first 5 minutes on phone: fluid Elyra, one crystal blade from
shards on attack (A-114), RED telegraph dodge, one personhood/
ordinary-life beat, clear objective. No scale-up/"playable" claim
before device proof; headless PASS = logic only.
**Weapons later, data-driven:** Ch.1 one crystal blade only, shards
attack-only, no idle crystals, no form-switching/UI. Later chapters
Elyra makes different weapons (Dual/Sword/Scythe parked, list open);
build then as data (assembly/animation, combo, hitbox, skills/ult,
cost/cooldown/tags, unlock beat), never Ch.1 scope creep.
**Tool record:** yt-dlp in venv `~/workspace/tools/yt-dlp-venv`
(binary `~/workspace/tools/yt-dlp-venv/bin/yt-dlp`, verified
2026.12.12 on 2026-12-30) for user-sent video research
(metadata/transcripts/frames); Muse handles it, user does not.

**Story gameplay-first + consequences:** every beat must change
play — a verb, space, enemy, resource, or relationship state the
player can see — not exposition alone; gameplay must never
contradict story. Consequences show soon after the choice/beat and
again later via carried flags/effects; fake choices (same result,
no visible effect) are FAILs. Fixed authored story, no branching
storylines; convergence carries effects forward.
**Core vs peripheral:** core = mandatory spine beats/quests every
player gets and understands unaided; peripheral = optional
branches/lore/side quests that enrich character/world but never
gate core comprehension, core rewards, or power. Peripheral work
never starves the Ch.1 core slice.
**Authored quests:** hand-authored objective trees only — no
procedural filler, no fetch/kill quest without a story reason,
discoverable prerequisites, objective readable in-world + HUD,
reward priced to economy, completion changes something visible.

