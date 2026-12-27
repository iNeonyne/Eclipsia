# Editing, continuity, and narrative production detail

Detail for `lore-writing.md`. Canon guardrails and the main document
govern; this file adds depth, never new canon.

## Continuity knowledge sweep (per chapter, before locking)

- Keep a knowledge ledger per guarded fact: fact, who knows /
  suspects / believes a false version / must not know, chapter and
  scene each state changed, and the in-world source (told, saw, read,
  deduced — deduction needs its evidence on screen). Track player
  knowledge as its own row: player-ahead, character-ahead, and
  both-blind are different scene tools; journal/UI text follows
  Elyra's row, never the player's.
- Sweep each scene against the ledger: a character acting on
  unlearned information, using a name/term before its introduction,
  or forgetting a wound/object/promise state is a finding. Also sweep
  object and body state (who holds it, what broke, Maren's
  arm/healing loss), travel time between settlements, and address
  forms (a changed form is a beat).
- Cite both sides of every collision (where established, where
  violated) with a confidence mark. Deliberate devices — withheld
  reveals, blame myths, entity mimicry, a character lying — go on an
  exemptions list with their intended payoff, so the sweep stops
  re-flagging them; an exemption without a payoff is a contradiction
  wearing a costume.
- Judge reveals in two modes: what the reader could know before the
  reveal versus after. A fair reveal re-reads clean; a leak is a line
  that only makes sense with post-reveal knowledge. Creator/Aevon
  truth stays finale-only under this sweep: hints and suspicion pass,
  confirmation before Ch.12 fails.

## Minimum effective edit

- Two modes, never blurred: **edit** (revise the draft asked for) vs
  **detect** (flag observable problems with excerpt, effect, and a
  concrete improvement; source unchanged, no score, no authorship
  guessing). Do not stack multiple prose editors over the same
  passage by default; one pass, one focus.
- Keep voice traits — vocabulary, cadence, bluntness, deliberate
  roughness, a character's odd rhythm — unless a tone change is the
  brief. A distinctive sentence does not need changing merely for
  consistency with its neighbours.
- Pattern checks are candidates, not quotas: throat-clearing,
  inflated claims, abstract praise, unsupported authority, repeated
  contrast frames, synonym cycling (repeat the correct canon term
  instead), fragment stacks, recap endings. Flag the effect in this
  passage; counting matches is not proof of a defect, and no
  sentence-length/punctuation/list-size quota overrides a voice card.
- Finish with a fidelity check: re-read the whole edited target,
  correct any regression the edit introduced, stop when no justified
  change remains. Over-editing sands off voice and life; diminishing
  returns are a stop signal, not a challenge.

## Draft and edit are separate jobs, largest scale first

- Pass order, biggest problems first, one focus per pass: structure
  (does the chapter/scene earn its place, order, promise/arc
  movement) → scene (goal, conflict, cost, unsaid sentence) →
  character (voice card, knowledge state, arc beat) → line (clarity,
  rhythm, subtext) → copy/proof (spelling, names, IDs, formatting)
  last. Polishing prose in a scene that may be cut is wasted work; a
  structure fault sends the work back to rethinking, not to sentence
  repair.
- Editing cannot save a scene with nothing at stake or the wrong
  shape — name that as a structure finding instead of polishing.
  Separate must-change (canon leak, knowledge violation, broken
  promise, unreadable) from nice-to-change (preference) in every
  review; fix problems, not preferences, and preserve intent.
- Fresh-reader question is specific: where did you get lost, bored,
  or stop believing — not "did you like it". Blind attribution and
  the continuity sweep are Eclipsia's forms of this; their findings
  outrank the drafter's memory of intent.

## Narrative production packet

Staging discipline adapted in own wording from revfactory
`game-narrative` (Apache-2.0, revfactory/harness-100 via SkillMD;
see `THIRD_PARTY.md`). Only the staging is taken — no agent-team
harness, no branching.

- **Input packet first:** before a chapter/region narrative ticket,
  freeze one packet: scope (chapter/region/quest), locked canon
  inputs with stable IDs, tone contract, cast present, knowledge
  tiers, open decisions, and what is explicitly out of scope.
  Existing canon/docs are inputs, never re-derived or overwritten by
  a later stage; a stage with a locked input is skipped, not redone
  in parallel.
- **Dependency order, parallel only where independent:**
  world/faction facts → quest/beat structure → environmental
  storytelling/barks/codex (and dialogue, when authorised) →
  independent narrative review. Quest structure may not invent
  factions to suit itself; dialogue/barks may not invent quest facts.
  Two stages run in parallel only if neither consumes the other's
  output (e.g. environmental beats and side-quest hooks from the
  same frozen packet).
- **Handoffs name what the next stage needs:** factions/characters/
  locations with IDs, per-quest beat list, who knows what, and
  flagged contradictions — not a prose dump. File-based deliverables
  in the working docs; chat is for verdicts, not the record.
- **Consistency matrix at review:** rows = characters, factions,
  places, items, promises/foreshadowing; columns = where each is
  introduced, changed, paid off, and who knows it when. Empty payoff
  cells and knowledge-tier violations are findings, not flavour.
  Reviewer is not the author of the stage reviewed.
- **Severity loop with a cap:** blocker (canon/knowledge/soft-lock
  contradiction) must be fixed and re-reviewed; at most two
  fix/re-verify rounds per ticket, then escalate to
  coordinator/Neonyne with the exact conflict instead of looping.
  Minor notes may ship recorded. A failed/omitted stage is declared
  in the report with what it blocks — never silently dropped or
  implied done.
- **Scale modes:** full chapter packet only for chapter/region
  debuts; single-quest or single-character tickets reuse the frozen
  packet and run only their stage + review. Do not spin up the full
  pipeline for a bark, item text, or one-scene local.
