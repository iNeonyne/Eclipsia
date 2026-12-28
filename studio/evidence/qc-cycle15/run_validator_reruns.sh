#!/usr/bin/env bash
# Independent QC cycle15 validator reruns. Writes only stdout (caller redirects).
cd ~/workspace/Eclipsia || exit 2
B=studio/evidence/elyra-final-cycle15
PAL=$B/validator/elyra-shared-128.json
run() { echo "\$ $*"; "$@"; echo "exit=$?"; echo; }

echo "== weapon composites (maker claim: PASS master+cell, WARNs) =="
run python3 tools/studio/sprite_validator.py --tier elyra --master --no-directions $B/weapon-dual/attack/master512
run python3 tools/studio/sprite_validator.py --tier elyra --no-directions $B/weapon-dual/attack/cell256
run python3 game/tools/sprite_validator.py --tier elyra --master --no-directions $B/weapon-dual/attack/master512

echo "== idle claimed single cell + all cells + all masters (studio, --no-directions) =="
run python3 tools/studio/sprite_validator.py --tier elyra --no-directions $B/idle8/cell256/A/s/elyra_idleA_s_f0_256x384.png
# shellcheck disable=SC2046
run python3 tools/studio/sprite_validator.py --tier elyra --no-directions $(find $B/idle8/cell256 -name '*.png' | sort)
# shellcheck disable=SC2046
run python3 tools/studio/sprite_validator.py --tier elyra --master --no-directions $(find $B/idle8/master512 -name '*.png' ! -path '*/layers/*' | sort)

echo "== walk all masters + all runtime (maker NOT RUN; QC extension) =="
# shellcheck disable=SC2046
run python3 tools/studio/sprite_validator.py --tier elyra --master --no-directions $(find $B/walk/frames -name '*_512x768.png' | sort)
# shellcheck disable=SC2046
run python3 tools/studio/sprite_validator.py --tier elyra --no-directions $(find $B/walk/frames -name '*_256x384.png' | sort)

echo "== validator lane evidence: sources/remapped --elyra-final (expect FAIL no alpha) =="
run python3 tools/studio/sprite_validator.py --tier elyra --elyra-final --no-directions --palette $PAL ~/workspace/elyra-res/front-fixed-512x768-128c.png ~/workspace/elyra-res/back-fixed-512x768-128c.png ~/workspace/elyra-res/side-nocore-512x768-128c.png
run python3 tools/studio/sprite_validator.py --tier elyra --elyra-final --no-directions --palette $PAL $B/validator/front-shared128.png $B/validator/back-shared128.png $B/validator/side-shared128.png
run python3 game/tools/sprite_validator.py --tier elyra --elyra-final --no-directions --palette $PAL $B/validator/front-shared128.png $B/validator/back-shared128.png $B/validator/side-shared128.png

echo "== cross-lane --elyra-final conformance (shared palette; candidates expected FAIL off-palette) =="
run python3 tools/studio/sprite_validator.py --tier elyra --elyra-final --no-directions --palette $PAL $B/idle8/master512/A/s/elyra_idleA_s_f0_512x768.png $B/idle8/master512/A/n/elyra_idleA_n_f0_512x768.png $B/idle8/master512/A/w/elyra_idleA_w_f0_512x768.png $B/idle8/master512/A/s/elyra_idleA_s_f1_512x768.png
run python3 tools/studio/sprite_validator.py --tier elyra --elyra-final --no-directions --palette $PAL $B/walk/frames/S/elyra_walk_S_f0_512x768.png $B/walk/frames/N/elyra_walk_N_f0_512x768.png $B/walk/frames/W/elyra_walk_W_f0_512x768.png
run python3 tools/studio/sprite_validator.py --tier elyra --elyra-final --no-directions --palette $PAL $B/weapon-dual/attack/master512/elyra_dual_f00_ready_512x768.png

echo "== CLI usage probes (expect exit 2) =="
run python3 tools/studio/sprite_validator.py --tier npc --elyra-final --palette $PAL $B/idle8/master512/A/s/elyra_idleA_s_f0_512x768.png
run python3 tools/studio/sprite_validator.py --tier elyra --elyra-final $B/idle8/master512/A/s/elyra_idleA_s_f0_512x768.png
run python3 game/tools/sprite_validator.py --tier elyra --elyra-final --palette $PAL $B/idle8/cell256/A/s/elyra_idleA_s_f0_256x384.png
