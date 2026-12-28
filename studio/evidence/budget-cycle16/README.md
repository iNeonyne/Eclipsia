# Budget guide update — cycle16 — 2026-12-28 (LEDGER D27)

Lane scope: record + apply Neonyne's budget decision. No git
add/commit/push, `workflows/` untouched (**sync owed to Playbook
loop**), no asset/`.import`/export-preset change, nothing
integrated/final. Maker only; **independent QC owed; device
NOT RUN.**

## Decision (Neonyne, cycle16) — explicit

- **NO hard RAM cap.** Optimize/stream; **target the 12 GB RAM
  phone class first, do not use it all, leave headroom.**
- Resident sprites **~512 MiB guide**, full game **~1.5–2 GB
  guide** — **guides, not hard gates.**
- Residency over guide is **WARN / optimization debt, never a
  FAIL gate solely on budget.** Streaming/optimization still
  required.
- Supersedes D23 budget (256 MiB max-safe, cycle13) only.
  **Master sprites 512×768 authored in a 256×384 runtime cell
  stand (D23); masters never ship resident.**

Recorded as LEDGER **D27**; D8 reframed, D9/D13 defaults
updated, D23 budget marked superseded; roadmap
(`03-ROADMAP-P0-P1.md` locks, Phase A/C exits, decision table,
R1, cycle update), `CURRENT.md`, `STATUS.md`, `GATE-MAP.md`
(Phase A, G6, blockers), `04-GATES-AND-QC.md` Phase A exit
updated. Historical cycle sections keep as-measured 80/64/256
numbers; D27 sections supersede them.

## Verdict: over guide (WARN), G6 NOT PASS — not on budget alone

Audit rerun on the moving tree (log 01 before / 04 after):
static worst resident **914.23 MiB** (always 907.60 + Briarford
registry 4.19 + west_ch1 2.44; shipped 570 tex / 934.78 MiB)
is **over the ~512 guide** (+402.23, 1.79× guide) → **WARN**.
Audit now reports **12/15 hard PASS + guide 3/5 within**
(before: 15/20 FAIL vs 256, log 01; the 5 budget comparisons
moved to guide WARN/PASS, the other 15 stay hard checks).
Remaining 3 hard FAILs: `shipped_page_le_2048` (36 pages),
`duplicate_shipped_waste_le_2mib` (48.54 MiB RGBA / 8.70 MiB
bytes), `runtime_credit_active` (flag default-off, split pages
not shipped, tree not frozen). **G6 stays NOT PASS** on frozen
Q-1 + FPS-equivalence NOT RUN and credit inactive — no longer
FAIL solely on residency budget. **Gate 1A 0/2, Chapter 1
NOT READY** (unchanged; this passes no gate by itself).

## Scenario table vs ~512 guide (model log 03, 18/18 PASS)

RGBA MiB, overhead 37.47 incl. **Arithmetic bounds, not
residency proof** (S1 = code-reading bound, S2 = planner caps;
loader-cache/VRAM return NOT RUN). Before (log 02, vs 256):
S1 town/combat FAIL, S2 PASS.

| Scenario | Lossless | ASTC4 ÷4 | vs ~512 guide |
|---|---:|---:|---|
| S0 audit static | 914.23 OVER-GUIDE | 228.56 PASS | WARN debt |
| S1 current code, town | 274.47 PASS | 68.62 PASS | within guide |
| S1 current code, combat 4 arch. | 358.47 PASS | 89.62 PASS | within guide |
| S1 current code, boss only | 184.47 PASS | 46.12 PASS | within guide |
| **S2 per-state caps 54+72+37.47** | **163.47 PASS** (348.53 headroom) | 40.87 PASS | **within guide** |
| S2 mixed ASTC4 (UI lossless) | — | 56.59 PASS | within guide |
| S2 cast-only ASTC4 | — | 68.97 PASS | within guide |
| S2 if 512 masters resident | 541.47 OVER-GUIDE | — | guard stands |

ASTC6/8 model columns also read PASS and remain **rejected
for cast quality** (cycle11) — not usable passes.

What still must happen, in order:

1. **Streaming / per-state split + credit** — S1/S2 bounds are
   within guide arithmetic, but split pages do not ship, the
   adapter flag is default-off, and credit is inactive until
   flag flip + split adoption + integrator adoption + frozen
   rerun. Static set stays over guide until then.
2. **Dedupe / page split** — 36 shipped pages >2048 and
   48.54 MiB duplicate waste fail independently of budget.
3. **ASTC (D8) still pending** — not arithmetic-required for
   S1/S2 within guide; headroom/device/look legs unproven.
   No `.import` flipped; allowlist empty.
4. **Resident-master guard + headroom** — author 512×768,
   ship 256×384 cells (resident masters 541.47 over guide).
   Planner caps 54/72/37.47 and world-streaming 64 MiB
   sub-budget unchanged; planner clamp at the guide is
   streaming working-set enforcement (pinned still load,
   flagged), not a device RAM hard cap. Full-game ~1.5–2 GB
   guide leaves the rest of the 12 GB class as headroom.

## Code applied (maker only, independent QC owed)

- `game/tools/residency_audit.py`: `GUIDE_MIB=512`, compat
  `MAX_SAFE/TARGET/HARD` aliases; 5 budget comparisons are
  `guide_check` (PASS/WARN, excluded from hard tally/exit),
  JSON `guide_mib/guide_within/guide_total`.
- `game/tools/cast_residency_model.py`: verdicts vs guide
  (`OVER-GUIDE`), resident-master guard line, JSON guide fields.
- `game/scripts/world/cast_residency.gd`: `GUIDE_MIB=512` +
  compat aliases, clamp note; caps unchanged.
- `game/tools/page_split.py`, `game/tools/residency_adopt_dryrun.py`:
  guide threshold/wording (`s2_headroom_vs_512_mib=348.53`,
  check renamed `projection_s2_bound_passes_512_lossless`).
  Note: adopt dry-run is a parallel cycle16 lane's file —
  threshold-only edit here; integrator/QC to confirm no
  collision with that lane's final version.
- Tests: GD bound tests renamed to D27 guide
  (`test_cast_residency_cycle{11,12,14}.gd`, assert 512);
  `test_page_split.py` fixture 512; adopt test headroom 348.53.

## PASS / FAIL / NOT RUN

- Model **PASS 18/18** arithmetic (log 03). Audit **12/15 hard
  PASS + guide 3/5 WARN-over** (log 04, exit 1 on hard FAILs).
  Python page-split + adopt tests **PASS** (log 05; pytest not
  installed, run as plain scripts). Residency GDScript targeted
  **PASS 6/29 + 9/51 + 4/68**, exit 0 (logs 06-*). Full
  Autowork suite: **NOT RUN** by this lane. Audit `--mutations`:
  **NOT RUN** this lane (budget mutation now WARNs by design).
- **G6: NOT PASS. Gate 1A: 0/2. Chapter 1: NOT READY.**
- Device VRAM/FPS/thermal/touch on 12 GB class, ASTC A/B,
  flag-on shipped behaviour, APK, playthrough, listening,
  Neonyne look verdict: **NOT RUN**. Independent code QC:
  **owed** (maker lane; makers never self-QC).

## Logs

`logs/01-audit-before.txt` (15/20, vs 256),
`logs/02-model-before.txt` (S1 FAIL vs 256),
`logs/03-model-after.txt` (18/18, S1/S2 within guide),
`logs/04-audit-after.txt` (12/15 hard + guide 3/5),
`logs/05-python-tests.txt`, `logs/06-gd-cycle{11,12,14}.txt`,
`logs/07-validate-studio.txt` (FAIL 116 pre-existing
counts/`workflows/` sync debt, none D27/budget; sync owed).
Nothing staged/committed/pushed by this lane.
