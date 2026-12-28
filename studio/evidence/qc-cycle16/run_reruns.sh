#!/usr/bin/env bash
# QC cycle16 targeted reruns. Stdout only; no production writes intended.
cd ~/workspace/Eclipsia || exit 2
run() { echo "\$ $*"; timeout 600 "$@"; echo "exit=$?"; echo; }
C=studio/evidence/elyra-final-cycle16/colour
L=studio/evidence/elyra-final-cycle16/layers
I=studio/evidence/elyra-idlefix-cycle16
echo "== colour validator (claim PASS masters+cells, WARNs) =="
run python3 tools/studio/sprite_validator.py --tier elyra --master --no-directions $C/elyra_front_master_512x768.png $C/elyra_back_master_512x768.png $C/elyra_side_master_512x768.png
run python3 tools/studio/sprite_validator.py --tier elyra --no-directions $C/elyra_front_cell_256x384.png $C/elyra_back_cell_256x384.png $C/elyra_side_cell_256x384.png
echo "== layers validator (claim PASS no WARN) =="
run python3 tools/studio/sprite_validator.py --tier elyra --master --no-directions --elyra-final --palette $L/palette_shared_128.json $L/elyra_front_master_512x768.png $L/elyra_back_master_512x768.png $L/elyra_side_master_512x768.png
run python3 tools/studio/sprite_validator.py --tier elyra --no-directions --palette $L/palette_shared_128.json $L/elyra_front_cell_256x384.png $L/elyra_back_cell_256x384.png $L/elyra_side_cell_256x384.png
echo "== idlefix plain all72 (claim PASS) + elyra-final all36 (claim FAIL off-palette only) =="
# shellcheck disable=SC2046
run python3 tools/studio/sprite_validator.py --tier elyra --master --no-directions $(find $I/master512 -name '*.png' ! -path '*/layers/*' | sort)
# shellcheck disable=SC2046
run python3 tools/studio/sprite_validator.py --tier elyra --no-directions $(find $I/cell256 -name '*.png' | sort)
# shellcheck disable=SC2046
run python3 tools/studio/sprite_validator.py --tier elyra --master --no-directions --elyra-final --palette studio/evidence/elyra-final-cycle15/validator/elyra-shared-128.json $(find $I/master512 -name '*.png' ! -path '*/layers/*' | sort)
echo "== budget model + audit (claim model 18/18 exit0; audit 12/15 hard + guide 3/5 exit1) =="
run python3 game/tools/cast_residency_model.py
run python3 game/tools/residency_audit.py
