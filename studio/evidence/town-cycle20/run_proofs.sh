#!/usr/bin/env bash
# Town/EF9 cycle20 maker proofs. No git, no workflows/. Headless tests only.
set -u
cd "$HOME/workspace/Eclipsia" || exit 2
L=studio/evidence/town-cycle20/logs
mkdir -p "$L"
B="$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64"
: > "$L/00-index.txt"
for t in test_gate_softgate_cycle18 test_gate1a_cycle18_border_prep test_gate1a_cycle16 test_hd2d_envfit_lane test_town_cycle2_lane test_hd2d_character_cycle2; do
  echo "RUN $t"
  ECLIPSIA_SAVE_SLOT_PREFIX="town20_$$_$RANDOM" timeout 600 "$B" --headless --path game --aw-file="res://tests/gdscript/$t.gd" > "$L/$t.log" 2>&1
  rc=$?; echo "EXIT $t rc=$rc" | tee -a "$L/$t.log"; echo "$t rc=$rc" >> "$L/00-index.txt"
done
# EF9 headless metrics report
timeout 300 "$B" --headless --path game -s scripts/hd2d/ef9_report_main.gd > "$L/ef9_report.log" 2>&1
rc=$?; echo "EXIT ef9_report rc=$rc" | tee -a "$L/ef9_report.log"; echo "ef9_report rc=$rc" >> "$L/00-index.txt"
cat "$L/00-index.txt"
