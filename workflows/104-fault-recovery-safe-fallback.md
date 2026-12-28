# 104 — Fault Recovery & Safe Fallback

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

> Owner (BOUNDARIES): runtime fault containment + safe fallback.
> 20 save/streaming, 27 QA, 83 front-end, 84 dev tools, 38
> security/privacy. Scout gap 2026-12-28: "error recovery" in
> 0 files, crash handling scattered. [Proposal]. No new feature.

## 0. Verdict
[Proposal] A fault must cost the player seconds, never progress:
detect, contain, fall back to a safe state, log locally, keep
playing. Silent corruption is the only unforgivable failure.

## 1. Rules
- Save integrity (20): checksum + backup slot; corrupt slot
  quarantined with a plain message, never silently defaulted
  over a real save; autosave never overwrites the last good.
- Missing/failed asset or chunk: placeholder-free fallback =
  safe empty chunk + blocked entry + log, never a crash or a
  hole the player falls through (60/43).
- Stuck detection: player out-of-bounds/no-progress watchdog
  offers return-to-sanctuary (92/95), no progress/currency loss.
- Dialogue/quest state faults (66): unknown flag/objective
  fails validation in dev, in release routes to journal-safe
  state and logs; story can never soft-lock on bad data.
- Logs local only (38): ring buffer, no personal data, export
  only by explicit player action; no telemetry by default (23).
- Every fallback is tested by fault injection (27/84 gyms):
  corrupt save, missing chunk, bad flag, killed mid-save.

## 2. Chapter 1 slice
Checksum+backup saves, chunk fallback, stuck return, fault-
injection gym scene; plain-language messages (83).

## 3. Ticket checklist
Save checksum/backup · chunk fallback · watchdog · bad-data
routing · local log ring · fault-injection tests.

## 4. Gates (NOT RUN)
FR1 corrupt save quarantined, good save kept · FR2 missing
chunk no crash/hole · FR3 stuck return no loss · FR4 bad flag
no soft-lock · FR5 logs local/private · FR6 kill-mid-save safe.
