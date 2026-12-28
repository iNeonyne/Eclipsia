# Rollback (candidate ground; no deletes without coordinator decision)

## Route A — this pack's apply backup (preferred, exact)

`integrate_q2_ground.py --apply` backs up every destination it will
overwrite (PNG + .meta) to `q2-ground-lead-20261227/backup-<ts>/` with
`backup-manifest.json` (destination, backup_rel, sha256) BEFORE writing.

```bash
python3 ~/workspace/your_files/q2-ground-lead-20261227/integrate_q2_ground.py \
  --rollback ~/workspace/your_files/q2-ground-lead-20261227/backup-<ts>
python3 ~/workspace/your_files/q2-ground-lead-20261227/integrate_q2_ground.py --check
cd ~/workspace/Eclipsia && python3 Tools/run_validators.py --all
```
Files that did not exist before apply are reported, not deleted —
removal is a coordinator/delete-gate decision. .meta files are restored
with PNGs so GUIDs never churn.

## Route B — pre-fix2 state (Q-0 snapshot)

`ground-fix2-integration/snapshot-before.json`: dest_before hashes for
220 destinations (163 were missing/null before, 57 existed),
ground_before_count 686, atlas_packables_before 1138,
manifest_sha256 ab81f4f658ef0935aee4acb8e687baeaddb751e0f3e74382bc245fae58787244.
Hashes alone cannot restore bytes — Route B needs the pre-fix2 files
themselves (integrator backup / pack sources). If those bytes are gone,
say so; do not fabricate a rollback. Restoring 163 previously-missing
files to absence is again a delete decision, not a script default.

## Route C — partial (delta-9 only)

If only the 9 adopted repaired files regress: rollback Route A backup
covers exactly them; or re-copy Q-0 versions from the Route A backup
(frame-breakers ad3e6e3c…/cad522c9…/89279edf…, skirt/trim hashes in
README/STAMP evidence) and re-check. Cliff-mesh fallback remains the
art fallback if corrupted skirt/trim is rejected by QC.

## After any rollback

Re-run atlas repack + compile + validators + stamped gate; captures
taken on the rolled-back revision are invalid — re-freeze, recapture.
Record rollback in Docs manifest status (candidate, 0 final) and tell
coordinator; never silently present rolled-back tree as fix2.
