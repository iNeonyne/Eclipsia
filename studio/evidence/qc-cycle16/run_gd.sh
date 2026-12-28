#!/usr/bin/env bash
cd ~/workspace/Eclipsia || exit 2
B=~/workspace/tools/blazium/blazium
run() { echo "\$ blazium --headless --path game --aw-file=res://tests/gdscript/$1"; timeout 300 "$B" --headless --path game --aw-file="res://tests/gdscript/$1"; echo "exit=$?"; echo; }
run test_ui_cycle16_20261228.gd
run test_gate1a_cycle16.gd
run test_audio05_cycle16.gd
