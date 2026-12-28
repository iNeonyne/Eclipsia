#!/usr/bin/env bash
# Independent QC cycle2 — frozen-tree proof harness (Eclipsia Ch1, 2h loop).
# PREP ONLY until coordinator declares freeze. Default = dry-run plan, runs nothing heavy.
# Usage:
#   run_cycle2_qc.sh                 # print plan + light static preflight (no Blazium)
#   run_cycle2_qc.sh --execute       # frozen-tree run: import, Autowork, route walk,
#                                    # draws (Xvfb), captures. Refuses if a Blazium
#                                    # process is already running (lane collision).
#   run_cycle2_qc.sh --execute --collect-anyway
#                                    # run even if ortho9/dialogue-portrait-v3/HD2D locks not landed;
#                                    # verdict stays FAIL(B1/B2), numbers = diagnostic only.
# Writes only under cycle2/logs/<timestamp>/ + cycle2/captures/<timestamp>/.
# Never edits game code, never publishes/sends. Device/listening/playtest = NOT RUN.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT="${PROJECT:-$HOME/workspace/Eclipsia-Godot}"
B="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
EXECUTE=0; COLLECT=0
for a in "$@"; do case "$a" in
  --execute) EXECUTE=1;; --collect-anyway) COLLECT=1;;
  *) echo "usage: $0 [--execute [--collect-anyway]]" >&2; exit 2;; esac; done
TS="$(date +%Y%m%d-%H%M%S)"; OUT="$HERE/logs/$TS"; CAP="$HERE/captures/$TS"
mkdir -p "$OUT" "$CAP"
declare -A R; FAIL=0
note() { echo "$*" | tee -a "$OUT/summary.txt"; }
verdict() { R[$1]="$2"; [ "$2" = FAIL ] && FAIL=1; note "$1: $2 ${3:-}"; }

# ---------- 0. Idle + freeze guard ----------
if pgrep -f 'BlaziumEditor|blazium.*--path' >/dev/null; then
  note "IDLE-CHECK: Blazium already running (lane active):"
  pgrep -af 'BlaziumEditor' | tee -a "$OUT/summary.txt" || true
  [ "$EXECUTE" = 1 ] && { note "REFUSING duplicate heavy run. Re-run at freeze when idle."; exit 3; }
else note "IDLE-CHECK: no Blazium running."; fi
# Freeze manifest: hash of wiring + all GDScript/scene/project files (no .git in tree).
( cd "$PROJECT" && find scripts scenes tests data -type f \( -name '*.gd' -o -name '*.tscn' -o -name '*.json' \) -print0 \
    | sort -z | xargs -0 sha256sum; sha256sum project.godot ) > "$OUT/freeze-manifest.sha256" 2>/dev/null
note "FREEZE-MANIFEST: $(wc -l < "$OUT/freeze-manifest.sha256") files -> $OUT/freeze-manifest.sha256"
note "Re-hash after run; any diff = tree moved, all numbers void."

# ---------- 1. Lock preflight (static, light) ----------
ORTHO="$(grep -oE 'CAMERA_ORTHO_SIZE := [0-9.]+' "$PROJECT/scripts/main_3d.gd" | grep -oE '[0-9.]+$')"
VW="$(grep -oE 'viewport_width=[0-9]+'  "$PROJECT/project.godot" | grep -oE '[0-9]+$')"
VH="$(grep -oE 'viewport_height=[0-9]+' "$PROJECT/project.godot" | grep -oE '[0-9]+$')"
HD2D="$(grep -ciE 'elyra_hd2d|ElyraHd2d|crystal_field_2d' "$PROJECT/scripts/main_3d.gd" "$PROJECT/scenes/main.tscn" 2>/dev/null | awk -F: '{s+=$2} END {print s+0}')"
# Ruling 2026-12-28: "portrait v3" = Elyra dialogue portrait ART, not a portrait
# viewport. Gameplay viewport stays project phone landscape unless Neonyne says
# otherwise; viewport size is reported only and never blocks (no H>W check).
PORTRAIT_FILES=""
for p in assets/ui/ui_portrait_elyra.png assets/ui/portraits/portrait_elyra.png; do
  [ -f "$PROJECT/$p" ] && PORTRAIT_FILES="$PORTRAIT_FILES $p"
done
PORTRAIT_REFS="$(grep -cE 'ui_portrait_%s|portraits/portrait_%s|portraits/portrait_elyra' \
  "$PROJECT/scripts/dialogue.gd" "$PROJECT/scripts/hud.gd" "$PROJECT/scripts/ui/compact_hud.gd" \
  "$PROJECT/scripts/ui/cast_catalog.gd" 2>/dev/null | awk -F: '{s+=$2} END {print s+0}')"
note "LOCKS: ortho=$ORTHO (want 9) viewport=${VW}x${VH} (project phone landscape, report-only) hd2d_refs_in_main=$HD2D (want >0)"
note "DIALOGUE-PORTRAIT-V3: files=${PORTRAIT_FILES:-NONE} ui_refs=$PORTRAIT_REFS (want files present + refs>0; v3 identity judged visually in capture C5)"
for p in $PORTRAIT_FILES; do
  note "  $p sha256=$(sha256sum "$PROJECT/$p" | cut -c1-16) bytes=$(stat -c%s "$PROJECT/$p")"
done
LOCKFAIL=0
[ "$ORTHO" = "9" ] || [ "$ORTHO" = "9.0" ] || LOCKFAIL=1
[ -n "$PORTRAIT_FILES" ] && [ "$PORTRAIT_REFS" -gt 0 ] || LOCKFAIL=1
[ "$HD2D" -gt 0 ] || LOCKFAIL=1
if [ "$LOCKFAIL" = 1 ]; then verdict PREFLIGHT_LOCKS FAIL "(B1/B2 not landed; draws/captures at wrong framing/body)"
else verdict PREFLIGHT_LOCKS PASS; fi
RES="${VW}x${VH}"   # draws/captures use the tree's own viewport, never an assumed one

# ---------- 2. Placeholder scan (static, light; see CHECKLIST.md §6) ----------
{
  echo "-- capsule/3D-MC/greybox markers --"
  grep -rnE 'Capsule protos|Combat3DRemnantDummy|DEFAULT_VISUAL_PATH|elyra_hq\.glb|GREYBOX_PATH|Label3D' \
    "$PROJECT/scripts/main_3d.gd" "$PROJECT/scripts/combat3d/player_proto.gd" \
    "$PROJECT/scripts/world/npc_staging.gd" 2>/dev/null
  echo "-- 3D shard rig still referenced --"
  grep -rn 'shard_rig' "$PROJECT/scripts/main_3d.gd" 2>/dev/null
  echo "-- Elyra cell sizes (want 256x384 in the wired set) --"
  python3 - "$PROJECT" <<'PY'
import os,struct,sys
for d in ("assets/characters/elyra_lane3_256","assets/characters/elyra_hd2d_8dir","assets/characters/elyra_ch1"):
    p=os.path.join(sys.argv[1],d)
    if not os.path.isdir(p): print(d,"ABSENT"); continue
    sizes={}
    for f in sorted(os.listdir(p)):
        if f.endswith(".png"):
            with open(os.path.join(p,f),"rb") as fh: fh.seek(16); w,h=struct.unpack(">II",fh.read(8))
            sizes.setdefault((w,h),[]).append(f)
    print(d,{f"{w}x{h}":len(v) for (w,h),v in sizes.items()})
PY
} > "$OUT/placeholder-scan.txt" 2>&1
note "PLACEHOLDER-SCAN: $OUT/placeholder-scan.txt (judge per CHECKLIST §6; presence of a marker != auto-FAIL if hidden/unwired — capture sweep decides)"

if [ "$EXECUTE" = 0 ]; then
  cat <<EOF
DRY-RUN (no Blazium launched). At freeze, idle, run:  $0 --execute
Planned sequence (sequential, one Blazium at a time, timeouts in script):
  3 IMPORT    $B --headless --path $PROJECT --import
  4 AUTOWORK  $B --headless --path $PROJECT --aw-dir=res://tests/gdscript
              PASS = Failing Asserts: 0 (record Tests Run; explain drift vs baseline 356)
              covers save/load/respawn (test_save01_slots, test_save02_main_death,
              test_save_game, test_narrative_objectives_save_slots) + 3 forms
              (test_shard_forms: pool=12, 3 forms x 3 skills, ult floor, 200ms buffer)
  5 ROUTE     $B --headless --path $PROJECT -s tools/playthrough_ch1_3d.gd
              PASS = 'PLAYTHROUGH PASS' + no_teleport_max_step_lt_0.5m PASS
              (persist OFF, boss death dealt directly: route proof, NOT combat/human proof)
  6 DRAWS     xvfb-run -a -s '-screen 0 1920x1920x24' $B --path $PROJECT --resolution $RES -s tools/perf_worst_view.gd
              PASS = renderer worst <=150 at ortho 9, project viewport $RES (design <=120; 121-150 OVER-DESIGN)
              headless draws=0 => NOT RUN, never PASS. llvmpipe != device FPS.
  7 CAPTURES  capture_town / capture_hd2d_ch1 / capture_ui_phone / capture_main under Xvfb
              at --resolution $RES -> $CAP (inspect per CHECKLIST §7; internal only,
              send to Neonyne only on ask)
  8 RE-HASH   freeze manifest diff must be empty, else VOID.
EOF
  exit 0
fi
[ "$LOCKFAIL" = 1 ] && [ "$COLLECT" = 0 ] && { note "ABORT heavy steps: locks not landed (use --collect-anyway for diagnostics)."; exit 4; }

run() { local name="$1" tmo="$2"; shift 2; note "== $name: $*"
  timeout "$tmo" "$@" > "$OUT/$name.log" 2>&1; local rc=$?
  note "$name exit=$rc log=$OUT/$name.log"; return $rc; }

# ---------- 3-7. Heavy steps, sequential ----------
run 03_import 300 "$B" --headless --path "$PROJECT" --import \
  && verdict IMPORT PASS || verdict IMPORT FAIL "(see log tail; parse errors = FAIL)"
run 04_autowork 600 "$B" --headless --path "$PROJECT" --aw-dir=res://tests/gdscript
grep -E 'Tests Run|Passing Asserts|Failing Asserts' "$OUT/04_autowork.log" | tee -a "$OUT/summary.txt"
if grep -qE 'Failing Asserts: 0$' "$OUT/04_autowork.log" && ! grep -q 'SCRIPT ERROR: Parse Error' "$OUT/04_autowork.log"; then
  verdict AUTOWORK PASS; verdict SAVE_LOAD_RESPAWN PASS "(in-suite only; human fresh-save NOT RUN)"
  verdict THREE_FORMS PASS "(in-suite only; phone readability NOT RUN)"
else verdict AUTOWORK FAIL; verdict SAVE_LOAD_RESPAWN FAIL "(suite red)"; verdict THREE_FORMS FAIL "(suite red)"
  grep -E '\[FAIL\]|Parse Error' "$OUT/04_autowork.log" | head -n 40 >> "$OUT/summary.txt"; fi
run 05_route_walk 300 "$B" --headless --path "$PROJECT" -s tools/playthrough_ch1_3d.gd
grep -E '^PLAYTHROUGH (PASS|FAIL|max_step)' "$OUT/05_route_walk.log" | tee -a "$OUT/summary.txt"
grep -q '^PLAYTHROUGH PASS$' "$OUT/05_route_walk.log" && verdict ROUTE_WALK PASS \
  || verdict ROUTE_WALK FAIL
run 06_draws 300 xvfb-run -a -s '-screen 0 1920x1920x24' "$B" --path "$PROJECT" \
  --resolution "$RES" -s tools/perf_worst_view.gd
grep -E '^PERF (renderer|decompose|verdict|static_worst)' "$OUT/06_draws.log" | tee -a "$OUT/summary.txt"
WORST="$(grep -oE 'verdict worst=[0-9]+' "$OUT/06_draws.log" | grep -oE '[0-9]+$' | tail -1)"
if [ -z "${WORST:-}" ] || [ "$WORST" = 0 ]; then verdict DRAWS NOT_RUN "(no renderer number)"
elif [ "$WORST" -le 150 ]; then verdict DRAWS PASS "(worst=$WORST <=150 at ortho $ORTHO $RES; design<=120)"
else verdict DRAWS FAIL "(worst=$WORST >150)"; fi
for cap in "capture_town:$CAP/town" "capture_hd2d_ch1:$CAP/hd2d" \
           "capture_ui_phone:$CAP/ui" "capture_main:$CAP/main"; do
  run "07_${cap%%:*}" 240 xvfb-run -a -s '-screen 0 1920x1920x24' "$B" --path "$PROJECT" \
    --resolution "$RES" -s "tools/${cap%%:*}.gd" -- "${cap##*:}" || true
done
note "CAPTURES in $CAP — QC must open/inspect each per CHECKLIST §7 before any visual PASS."

# ---------- 8. Freeze re-hash ----------
( cd "$PROJECT" && find scripts scenes tests data -type f \( -name '*.gd' -o -name '*.tscn' -o -name '*.json' \) -print0 \
    | sort -z | xargs -0 sha256sum; sha256sum project.godot ) > "$OUT/freeze-manifest-after.sha256" 2>/dev/null
if diff -q "$OUT/freeze-manifest.sha256" "$OUT/freeze-manifest-after.sha256" >/dev/null; then
  verdict FREEZE PASS "(tree unchanged during run)"
else verdict FREEZE FAIL "(tree moved; all numbers VOID)"; diff "$OUT/freeze-manifest.sha256" "$OUT/freeze-manifest-after.sha256" | head >> "$OUT/summary.txt"; fi
note "DEVICE/TOUCH/FPS/LISTENING/FRESH-PLAYER/NEONYNE VERDICT: NOT RUN. Gate 1A unchanged by this harness alone."
note "OVERALL: $([ "$FAIL" = 0 ] && echo PASS || echo FAIL) — summary $OUT/summary.txt"
exit "$FAIL"
