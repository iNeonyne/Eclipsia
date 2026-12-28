# 106 — Floating Combat Feedback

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only); animation craft/feel → 05/25 + roles/08 (HD-2D direction sets: 8 guaranteed / 16 stretch).

> Owner (BOUNDARIES): in-world floating combat text (damage,
> status, heal, combo readout) and its readability caps.
> 07 combat numbers, 15 VFX, 16 HUD, 25 feel, 76 status.
> Scout gap 2026-12-28: "floating text" in 0 files.
> [Canon] [Proposal].

## 0. Verdict
[Proposal] Floating text confirms what the animation already
said. If a number is the only place a mechanic is readable,
the mechanic is broken (07/25 fix first).

## 1. Rules
- Closed set: damage dealt, damage taken (Elyra, red [Canon]
  danger), heal, status applied/expired (76 icon + word),
  weakness/resist tag (48 multipliers), ultimate self-damage
  (distinct red pulse, 70). No XP/coin popups in combat (101).
- Caps [Proposal]: ≤8 concurrent, merge same-target hits
  within 0.3 s, lifetime ≤0.9 s, rise + fade, never cover a
  telegraph (≥0.45 s law) or Elyra's silhouette; priority
  Elyra-taken > status > weakness > damage > heal.
- Numbers are truthful: shown = applied after mitigation;
  rounding rule one place (48); immune shows "immune", never 0.
- Combo readout is feedback only — no combo economy, rank, or
  reward unless design adds one (09 gate); resets visibly.
- Readable at phone size in daylight scene (16 type floor);
  colour never the only channel (icon/word/position differ).

## 2. Chapter 1 slice
Damage/heal/status/weakness on remnant fights; combo counter
optional-off until playtest asks for it.

## 3. Ticket checklist
Event→text table · merge/cap pool (15) · telegraph-overlap
audit · truthfulness test vs applied damage · phone capture.

## 4. Gates (NOT RUN)
CF1 shown=applied · CF2 caps/merge hold at 6 enemies · CF3 no
telegraph cover · CF4 colour-not-only-channel · CF5 ultimate
self-damage distinct · CF6 phone readability review.
