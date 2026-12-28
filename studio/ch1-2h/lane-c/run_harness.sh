#!/usr/bin/env bash
# Lane C Ch1 finish proof harness — read-only vs game files (Blazium writes .godot cache only).
set -uo pipefail
LANE="$HOME/workspace/studio/ch1-2h/lane-c"; PROJ="$HOME/workspace/Eclipsia-Godot"
B="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
mkdir -p "$LANE/logs"; cd "$PROJ"
step(){ local name="$1"; shift; echo "== $name $(date -Is)"; timeout 900 "$@" >"$LANE/logs/$name.log" 2>&1; echo "$name exit=$?"; tail -n 5 "$LANE/logs/$name.log"; }
python3 "$LANE/snapshot.py" "$LANE/logs/snapshot_before.json" | tee "$LANE/logs/snapshot_before.txt"
"$B" --headless --version >"$LANE/logs/version.log" 2>&1; echo "version exit=$? $(cat $LANE/logs/version.log)"
step 01_import "$B" --headless --path "$PROJ" --import
step 02_autowork "$B" --headless --path "$PROJ" --aw-dir=res://tests/gdscript
step 03_playthrough_walked "$B" --headless --path "$PROJ" -s tools/playthrough_ch1_3d.gd
step 04_perf_headless "$B" --headless --path "$PROJ" -s tools/perf_worst_view.gd
step 05_perf_xvfb xvfb-run -a -s "-screen 0 1280x720x24" "$B" --path "$PROJ" --resolution 1280x720 -s tools/perf_worst_view.gd
step 06_residency python3 tools/residency_audit.py
step 07_runtime_quit "$B" --headless --path "$PROJ" --quit-after 180
python3 "$LANE/snapshot.py" "$LANE/logs/snapshot_after.json" | tee "$LANE/logs/snapshot_after.txt"
python3 "$LANE/snapshot.py" diff "$LANE/logs/snapshot_before.json" "$LANE/logs/snapshot_after.json" | tee "$LANE/logs/snapshot_diff.txt"
echo "HARNESS DONE $(date -Is)"
