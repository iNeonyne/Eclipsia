#!/usr/bin/env bash
# Copy the staged Dialogue Manager 4.3.0 addon into the scratch project.
# Addon stays OUT of git (see .gitignore); source of truth is the staged copy.
set -euo pipefail
SRC="${DIALOGUE_MANAGER_SRC:-$HOME/workspace/tools/godot-addons/dialogue_manager}"
DST="$(cd "$(dirname "$0")" && pwd)/project/addons/dialogue_manager"
[ -f "$SRC/plugin.cfg" ] || { echo "FAIL addon not found at $SRC"; exit 1; }
mkdir -p "$(dirname "$DST")"
rm -rf "$DST"
cp -r "$SRC" "$DST"
echo "PASS addon copied: $SRC -> $DST"
grep -m1 '^version' "$DST/plugin.cfg"
