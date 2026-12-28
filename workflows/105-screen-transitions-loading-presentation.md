# 105 — Screen Transitions & Loading Presentation

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.

> Owner (BOUNDARIES): transition presentation between states
> (fades, chapter cards, sanctuary travel, death return, loading
> state/tips). 83 front-end screens, 20 streaming/load mechanics,
> 55 staging, 92 death loop, 95 sanctuary. Scout gap
> 2026-12-28: "transition screen" in 0 files. [Canon] [Proposal].

## 0. Verdict
[Proposal] A transition is a promise about state: what ended,
where Elyra is going, and that input will return. Short, honest,
never a hiding place for a stall or a story beat.

## 1. Rules
- Closed set: fade-to-black (scene/chapter), sanctuary-light
  dissolve (fast travel/respawn [Canon] white = sanctuary only),
  chapter card (chapter open only), loading screen (only when a
  real load exceeds ~1 s; never fake-wait a fast load).
- Input locks exactly for the visual lock, no longer; buffered
  input (200 ms law, 25) never leaks across a transition.
- State transaction first, presentation second: save/flags/ledger
  commit before the fade lifts (20/66); skip ≡ watched end-state
  (55). A failed load falls to 104, never a black screen.
- Chapter cards: number + title + one line, no spoilers, no
  lore dump; death return shows cause hint only (92), no
  "you died" spectacle. Tips rotate authored help (33), never
  marketing, never a mechanic not yet taught.
- Budget: fade ≤0.4 s each way [Proposal]; loading screen shows
  progress only if real; audio ducks under, never hard-cuts (14).

## 2. Chapter 1 slice
Wake fade-in, Second Bowl sanctuary dissolve, death return,
one chapter card. No loading screen expected in Briarford.

## 3. Ticket checklist
Transition table (from→to, type, lock, commit point) · input-
leak test · skip-equivalence test · slow-load drill (104) ·
card/tip text review (13).

## 4. Gates (NOT RUN)
TN1 no input leak · TN2 commit-before-lift · TN3 skip≡watched ·
TN4 no fake loading · TN5 colour law on dissolves · TN6
capture review at phone size.
