# Frame-count + death-direction remap (QC follow-up, cycle21)

Integrator must **remap**, not drop candidate pages in and hope.
Three frame-count authorities disagree; death directionality
disagrees outright. This file is the remap contract for apply time.
No `game/` or `workflows/` edits in this prep lane.

## 1. Frame counts: runtime vs candidate vs workflow 121 §3

| action | runtime ACTION_SPEC | candidate cycle20/21 | workflow 121 §3 [Proposal] |
|---|---|---|---|
| idle | 4 @6fps loop | 4 | 4 (×3 poses A/B/C) |
| walk | 4 @8fps loop | **8** | 6 |
| hurt | 3 @10fps | **4** | 2 |
| attack_dual | 4 @14fps | **6** | attack-light 5 / heavy 6 |
| death | **4 × 8 dirs** @6fps | — (no candidate) | **4, `s` only + fade** |
| run/dash/talk/kneel/ult | 4/3/4/3/6 | — | run 6, cast 6, interact 3 (s/se/sw) |

121 §3 counts are labelled `[Proposal frame counts]`; runtime counts
are what shipped pages/tests/planner encode today; candidate counts
are what the artist built. None silently wins — integrator records
which remap was chosen (below) in the apply commit/evidence.

### Remap options (choose ONE per action, record it)

**A. Adopt candidate counts as new runtime spec (recommended).**
No frames dropped; motion the artist made is what plays.
- `ACTION_SPEC`: walk 4→8, hurt 3→4, attack_dual 4→6 (sword/scythe
  alias tres regenerated at 6, speeds 11/9 kept).
- Planner `ELYRA_ACTION_RGBA_MIB`: walk 12→24, hurt 9→12,
  attack 12→18; cap decision (loco+ult 66 vs cap 54).
- Shard metadata: extend walk 4→8, hurt 3→4, attack_* 4→6 pose
  entries per dir (376 → 376 + 8×(4+1+2×3) = 464 entries if all
  three attack forms extended; dual-only = 448). Until extended,
  controller clamps crystal pose idx to spec — new body frames
  would reuse early crystal poses (silent, visible).
- Timing remap (fps is a decision, not a default): keeping fps
  stretches duration walk 0.50→1.00 s, hurt 0.30→0.40 s,
  attack 0.286→0.429 s. Duration-preserving fps would be walk
  16, hurt 13.3, attack 21 — attack 21fps is not credible against
  the 0.92 s/4-hit dual chain; artist+integrator pick per action
  (e.g. walk 12fps=0.667 s stride, attack 14fps kept, hurt 10 kept)
  and capture-verify. Script reports both numbers; it does not pick.
- Tests re-pinned to measured values (resident 75→90 MiB body,
  all-loaded 117→138, baked resident 138→153, 376-entry pins).

**B. Downsample candidate to runtime counts (no spec/planner change).**
Frame-index remap, evenly spaced, endpoints kept where one-shot:
- walk 8→4: f0,f2,f4,f6 (loop; f7 dropped, check foot-contact phase)
- hurt 4→3: f0,f2,f3 (recoil, stagger, recover endpoint kept)
- attack 6→4: f0,f2,f4,f5 (ready, slash-R, cross, recover;
  windup f1 + slash-L f3 dropped — hit-readability loss, artist
  must approve which slash survives)
- idle 4→4 identity. Death unchanged (see §2).
Cost: half the walk motion and one slash direction discarded;
planner/tests/shard metadata untouched. Only choose if residency
cap decision in A is refused.

**C. Remap to workflow 121 counts (walk 6, hurt 2, attack 5/6).**
- walk 8→6: f0,f1,f3,f4,f6,f7 · hurt 4→2: f0,f3 ·
  attack 6→5 (light): f0,f1,f2,f4,f5 / 6→6 (heavy): identity.
- Still requires ACTION_SPEC/planner/shard/test changes like A,
  plus discards frames to match a `[Proposal]` table. Not
  recommended unless 121 counts are promoted from proposal to lock
  by the playbook owner; integrator does not promote them.

Whichever option: `.tres` regions, split halves, whole pages,
manifest counts, and shard poses are regenerated from the remapped
frame list — never hand-edited region-by-region. The staging packer
currently packs option A (all candidate frames); B/C need a
`--remap walk=0,2,4,6 ...` frame-list argument added at apply time
if chosen (listed as owed code, independent QC).

## 2. Death: runtime 8dir×4 vs workflow s-only — CONFLICT, unresolved

- **Workflow** `121 §3`: Elyra death/down = 4 frames, **`s` only +
  fade**, named subset exception (complete as listed, not missing
  dirs); `120 §6.2` repeats it. Priced as 4 body frames in the
  293-frame total. Enemy/boss death is explicitly full-set.
- **Runtime today**: `ACTION_SPEC death [4, 6fps]`, streamed group,
  `_refresh_anim` resolves `death_<dir8>` for whichever sector she
  faces, holds last frame; split pages 2×(1024×1536) = 12 MiB,
  whole page 1024×3072, shard metadata 32 death entries (8×4).
  `game/tools/sprite_validator.py` (cycle19) explicitly removed the
  death exception: "runtime plays death_<dir> for all 8 sectors
  (enemy + Elyra), so death needs the full set."
- **Candidate cycle21**: no death state at all. Nothing to integrate;
  current 8dir death art stays under every option below.

### Integrator remap for death (decision owed, not integrator's)

1. **Keep runtime 8dir×4 (recommended for cycle21 apply).**
   Zero code/art change; record deviation from 121 §3 as a waiver /
   workflow-sync item for the playbook owner (this lane does not
   edit `workflows/`). Validator stays as cycle19 wrote it.
2. **Adopt s-only + fade (workflow-conformant, code change).**
   Requires ALL of: controller remap `death` → force dir `s`
   in `_refresh_anim` (and per-crystal `set_pose("death","s",idx)`,
   or crystals keep facing-dir poses over an s body — pick one);
   fade implementation (modulate alpha over death duration; today
   death holds last frame, no fade); split pages collapse to
   s-row only (planner death 12→1.5 MiB if one 1024×384 page, or
   6 MiB if both halves duplicate the s row — aliasing regions in
   the `.tres` can point all 8 `death_<dir>` anims at the same
   4 cells with NO controller change, at duplicate-page cost);
   shard metadata 32→4 entries; validator death exception restored;
   tests re-pinned. Facing snap to `s` on death is a look decision
   (Neonyne), not a refactor detail.
3. **Author/derive 8dir death from an s-only candidate** (mirror/
   remap diagonals): artist decision + asymmetry log (120 §6.2);
   integrator never fabricates directions.

Until decided: **death is excluded from the cycle21 replace list**,
and any future s-only death candidate FAILS the integrated gate if
dropped in without remap option 2's code+validator+planner changes
(it would resolve only `death_s`; other sectors keep stale anim /
missing-page fallback — exactly the silent failure this plan exists
to prevent).

## 3. Gate additions (see CRITERIA.md)

- Validator: frame counts per state match the **chosen remap**,
  not just candidate counts; death directionality matches the
  chosen death option (8dir full set today).
- Artist: remap option + fps choices + death option approved;
  dropped frames in B/C explicitly approved.
- Integrated: capture death from ≥4 facing sectors; walk/attack/
  hurt duration measured in-engine vs chosen fps; crystal poses
  track remapped frame indices.
