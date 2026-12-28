# Exact command sequence — ONLY after Q-0 stamp + tree free

All paths literal. Candidate only throughout; 0 final until independent
QC. Internal captures only (screenshots to Neonyne OFF). No APK/publish.

## 0. Preconditions (fail closed)

```bash
# stamp exists, captures/atlas state known, no recent writers (STAMP-CHECK.md)
ls -la ~/workspace/your_files/ground-fix2-integration/
find ~/workspace/Eclipsia -type f -mmin -10 -not -path '*/Library/*' -not -path '*/Temp/*'
python3 ~/workspace/your_files/q2-ground-lead-20261227/integrate_q2_ground.py --check
# expect sources_bad=0; record dest_match/diff/missing in the run log
```

## 1. Reconcile art (226 manifest; .meta untouched = GUID/256PPU/pivot kept)

```bash
python3 ~/workspace/your_files/q2-ground-lead-20261227/integrate_q2_ground.py \
  --apply --stamp-file <Q0_STAMP_FILE> --tree-free-confirmed
# default: writes only missing/differing non-delta files (expect 0 today),
# skips the 9 delta files, backs up first to q2-ground-lead-20261227/backup-<ts>/
# ONLY after independent-QC/coordinator decision on the 9:
#   add --adopt-q2-repaired
python3 ~/workspace/your_files/q2-ground-lead-20261227/integrate_q2_ground.py --check
# expect dest_match=226 (adopted) or 217 + 9 documented skips
```

Destinations: 201 → `Assets/Resources/Production256/Ground` (centre
pivot), 22 slopes → `Assets/Resources/Production256/Pieces`
(bottom-centre), 3 pool decals → `Assets/Resources/Production/`
(builder quad, 1280×1024). 129 superseded: label only, never delete.

## 2. Code hooks + transitions (integrator, disjoint ownership)

Order per spec §3 / TRANSITIONS-REGEN-PLAN.md: pool quad + wash-diamond
removal, AO suppression + self-test, frame/repetition transforms ported
into `Tools/ground_overhaul_integrate.py` (regen = winners), transitions
regen, composition warp/recipes + metrics re-dump + gate-revision
decision recorded, water anim hook or explicit static fallback, piece
placement + slopes sorting/collision, shrine append decision,
TuftHabitat deny-list. Each hook lands with its self-test.

## 3. Atlas + compile + validators (frozen tree)

```bash
cd ~/workspace/Eclipsia
# atlas repack via Unity batchmode (needs display/xvfb; 03:13Z attempt
# failed 'cannot open display' — fix harness, record pages/sizes;
# Docs manifest baseline: 921 packable contract sprites)
bash Tools/run_self_tests.sh            # Roslyn compile-all + Mono suites
python3 Tools/run_validators.py --all   # 5 core + 19 extra
python3 Tools/run_gate.py --json        # stamped; exit 0/2/1/3 per header
# UNFROZEN (3) or RED (1) = verdict cannot pass; rerun on frozen tree
```

## 4. Proof captures (internal only) + independent QC

Per WALK-TELEGRAPH-PROOF-PLAN.md (W1–W10, T1–T10, 23 recaptures,
2400×1080 ortho 6.0, colour+grayscale+50%+sidecar). Harness:
`Assets/Editor/GroundOverhaulScreenshot.cs` (batchmode executeMethod;
see its header). Then hand frozen pack + scoring sheet
(`ground-fix2-proof/05-reviewer-scoring-sheet.md`) to a reviewer who
made none of fix2/Q-2/Q-0 ground work. Maker never self-QCs.
Device proof (POCO) is scene/Gate-level, not per-tile, and needs its
own go for any APK.
