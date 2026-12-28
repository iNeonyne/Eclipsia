#!/usr/bin/env bash
# Cycle7 ground apply-all sequence — coordinator/integrator only.
# Default: DRY-RUN (read-only). Live apply requires FREEZE_DECLARED=1 and --apply.
# No Unity compile anywhere in this script (licence exit 198); compile is a
# separate batched step after licence re-activation. NOT RUN != PASS.
set -euo pipefail
cd ~/workspace/Eclipsia
PACK=~/workspace/your_files/cycle7-ground
CLIFF=Docs/prep-cycle1-ground/q2-cliff-mesh/q2-cliff-mesh.patch
Q8=Docs/prep-cycle1-ground/q8-geometry/q8-geometry.patch
C5=~/workspace/your_files/cycle5-ground/cycle5-ground.patch
# 0. Freeze gate: scope manifest must hold exactly, else STOP (drift = rebase cycle).
sha256sum -c "$PACK/evidence/freeze-scope-sha256.txt"
python3 "$PACK/validate_cycle7_ground.py"
python3 ~/workspace/your_files/cycle5-ground/validate_cycle5_ground.py  # expect 61/0 pre-integration
for p in "$CLIFF" "$Q8" "$C5"; do patch -p1 --dry-run --batch -i "$p" >/dev/null; echo "dry-run OK $p"; done
if [[ "${1:-}" != "--apply" ]]; then echo "DRY-RUN ONLY — nothing applied. Re-run with FREEZE_DECLARED=1 ... --apply in declared freeze."; exit 0; fi
[[ "${FREEZE_DECLARED:-}" == "1" ]] || { echo "STOP: FREEZE_DECLARED!=1"; exit 1; }
snap() { sha256sum Assets/Data/GroundField.cs Assets/Data/GroundFieldSelfTests.cs Assets/Data/TiledWestMap.cs Assets/Data/VisualKeyMap.cs Assets/Data/VisualKeySelfTests.cs Assets/Data/WestMapLevel.cs Assets/Data/WestMapSelfTests.cs Assets/Gameplay/Combat/SaveLosSelfTests.cs Assets/Gameplay/Enemies/EnemySelfTests.cs Assets/Gameplay/Enemies/WestEncounterPlacement.cs Assets/Gameplay/GreyboxLevelBuilder.cs Assets/Gameplay/ProductionArt.cs Tools/validate_west_map.py > "$PACK/evidence/snapshot-$1.txt"; }
snap 0-pre
# 1-3. Apply-all, one window. --no-backup-if-mismatch is REQUIRED: plain patch
# leaves GroundField.cs.orig + GreyboxLevelBuilder.cs.orig on offset hunks.
patch -p1 --batch --no-backup-if-mismatch -i "$CLIFF"; snap 1-cliff
patch -p1 --batch --no-backup-if-mismatch -i "$Q8";    snap 2-q8
python3 Tools/validate_west_map.py
patch -p1 --batch --no-backup-if-mismatch -i "$C5";    snap 3-cycle5
# Post-apply python-only checks (no Unity):
test -z "$(find Assets Tools -name '*.rej' -o -name '*.orig' | head -1)" || { echo "STOP: rej/orig present"; exit 1; }
grep -rq "UseCliffMeshForCorrupted" Assets/Data Assets/Gameplay
grep -rq "IsMarshPool" Assets/Data Assets/Gameplay
grep -q "crossing_s1_flood" Assets/Data/WestMapLevel.cs
echo "APPLIED (candidate only). Next: delta-9 manifest annotation (cliff INTEGRATION step 5),"
echo "tiled round-trip per Q8 INTEGRATION, validator pin rebase to integrated hashes + fresh"
echo "independent QC, then ONE batched Unity compile after licence re-activation."
echo "Gate 1A still 0/2, Q-1 RED, final=10 until compile+walk+phone/grayscale+device proof."
