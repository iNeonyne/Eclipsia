#!/usr/bin/env bash
# Independent QC cycle19 targeted reruns. Logs only into qc-cycle19/logs.
# No git, no workflows/, no import step. Engine --aw-file per test.
set -u
cd "$HOME/workspace/Eclipsia" || exit 2
L=studio/evidence/qc-cycle19/logs
mkdir -p "$L"
B="$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64"
V="python3 tools/studio/sprite_validator.py"

run() { # name logfile cmd...
  local name="$1" log="$2"; shift 2
  echo "RUN $name: $*"
  timeout 300 "$@" > "$L/$log" 2>&1; local rc=$?
  echo "EXIT $name rc=$rc" | tee -a "$L/$log"
  echo "$name rc=$rc" >> "$L/00-rerun-index.txt"
}

: > "$L/00-rerun-index.txt"

# residency audit (read-only script)
run residency_audit 02-residency-audit.txt python3 game/tools/residency_audit.py

# engine targeted: residency + softgate + regressions named in maker READMEs
for t in test_residency_adopt_cycle18 test_gate_softgate_cycle18 \
         test_gate1a_cycle18_border_prep test_gate1a_cycle16 \
         test_cast_residency_cycle11 test_cast_residency_cycle12 \
         test_cast_residency_cycle14 test_elyra_residency_cycle3 \
         test_npc_lazybind_cycle4 test_cast8_01_enemy_sprite \
         test_cast8_02_named_npc test_cast8_03_damage_variant \
         test_cast8_05_per_crystal_shards test_cast8_06_sorting \
         test_main_integration; do
  ECLIPSIA_SAVE_SLOT_PREFIX="qc19_$$_$RANDOM" \
  run "$t" "03-$t.log" "$B" --headless --path game --aw-file="res://tests/gdscript/$t.gd"
done

# cast-fix validator partitions (maker: attack+hurt PASS, death-s PASS, full batch FAIL subset-only)
for id in pool_acolyte standard_remnant battlefield_brute corrupted_remnant_boss; do
  d="studio/evidence/cast-fix-cycle18/candidate/frames/$id"
  run "castfix_${id}_attack_hurt" "04-castfix-$id-attack-hurt.log" \
    $V "$d/attack8" "$d/hurt8" --tier enemy
  # death s subset only
  run "castfix_${id}_death_s" "04-castfix-$id-death-s.log" \
    $V "$d/death8/${id}_death_s_0.png" "$d/death8/${id}_death_s_1.png" \
       "$d/death8/${id}_death_s_2.png" "$d/death8/${id}_death_s_3.png" \
       "$d/death8/${id}_death_s_4.png" --tier enemy
  run "castfix_${id}_full112" "04-castfix-$id-full112.log" \
    $V "$d/attack8" "$d/hurt8" "$d/death8" --tier enemy
done

# Millow/Ford validator (maker: FAIL both, inherited semi + talk subset)
for id in millow_repairer ford_trader; do
  d="studio/evidence/cast-millow-ford-cycle18/candidate/frames/$id"
  run "millowford_$id" "05-millowford-$id.log" $V "$d/idle8" "$d/talk8" --tier npc
done

# Elyra merge validator (maker: 4x PASS)
em=studio/evidence/elyra-merge-cycle18
run elyra_static_masters 06-elyra-static-masters.log \
  $V --tier elyra --master --no-directions --elyra-final --palette "$em/palette_cycle18.json" \
  "$em/static/elyra_front_master_512x768.png" "$em/static/elyra_back_master_512x768.png" \
  "$em/static/elyra_side_master_512x768.png"
run elyra_static_cells 06-elyra-static-cells.log \
  $V --tier elyra --no-directions --palette "$em/palette_cycle18.json" \
  "$em/static/elyra_front_cell_256x384.png" "$em/static/elyra_back_cell_256x384.png" \
  "$em/static/elyra_side_cell_256x384.png"
run elyra_idleA_f0_8dir 06-elyra-idleA-f0-8dir.log \
  $V --tier elyra --palette "$em/palette_cycle18.json" \
  "$em/candidates/idle/cardinal/A/s/elyra_idleA_s_f0_256x384.png" \
  "$em/candidates/idle/cardinal/A/n/elyra_idleA_n_f0_256x384.png" \
  "$em/candidates/idle/cardinal/A/w/elyra_idleA_w_f0_256x384.png" \
  "$em/candidates/idle/8dir/A/e/elyra_idleA_e_f0_256x384.png" \
  "$em/candidates/idle/8dir/A/ne/elyra_idleA_ne_f0_256x384.png" \
  "$em/candidates/idle/8dir/A/nw/elyra_idleA_nw_f0_256x384.png" \
  "$em/candidates/idle/8dir/A/se/elyra_idleA_se_f0_256x384.png" \
  "$em/candidates/idle/8dir/A/sw/elyra_idleA_sw_f0_256x384.png"
run elyra_walk_f0_8dir 06-elyra-walk-f0-8dir.log \
  $V --tier elyra --palette "$em/palette_cycle18.json" \
  "$em/candidates/walk/cardinal/S/elyra_walk_S_f0_256x384.png" \
  "$em/candidates/walk/cardinal/N/elyra_walk_N_f0_256x384.png" \
  "$em/candidates/walk/cardinal/W/elyra_walk_W_f0_256x384.png" \
  "$em/candidates/walk/cardinal/E/elyra_walk_E_f0_256x384.png" \
  "$em/candidates/walk/8dir/NE/elyra_walk_NE_f0_256x384.png" \
  "$em/candidates/walk/8dir/NW/elyra_walk_NW_f0_256x384.png" \
  "$em/candidates/walk/8dir/SE/elyra_walk_SE_f0_256x384.png" \
  "$em/candidates/walk/8dir/SW/elyra_walk_SW_f0_256x384.png"

echo "DONE"; cat "$L/00-rerun-index.txt"
