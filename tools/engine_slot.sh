#!/usr/bin/env bash
# Eclipsia engine process cap: limit parallel Unity/Blazium processes
# across agent lanes on one machine (editor imports/exports are heavy;
# uncapped parallel lanes thrash CPU/RAM and corrupt import caches).
# Original Eclipsia tool, idea adapted from Danm72/ai-gamedev-kit
# (MIT, https://github.com/Danm72/ai-gamedev-kit); no code copied.
#
# Usage: engine_slot.sh run <lane> -- <command...>
#   ENGINE_SLOT_MAX   max concurrent slots (default 3)
#   ENGINE_SLOT_WAIT  seconds to wait for a slot (default 600)
#   ENGINE_SLOT_DIR   slot dir (default /tmp/eclipsia-engine-slots)
set -u
MAX="${ENGINE_SLOT_MAX:-3}"
WAIT="${ENGINE_SLOT_WAIT:-600}"
DIR="${ENGINE_SLOT_DIR:-/tmp/eclipsia-engine-slots}"
mkdir -p "$DIR"

if [ "${1:-}" != "run" ] || [ $# -lt 4 ]; then
  echo "usage: engine_slot.sh run <lane> -- <command...>" >&2
  exit 2
fi
lane="$2"; shift 2
[ "${1:-}" = "--" ] && shift

slot=""
deadline=$(( $(date +%s) + WAIT ))
while [ -z "$slot" ]; do
  for i in $(seq 1 "$MAX"); do
    if mkdir "$DIR/slot-$i" 2>/dev/null; then
      slot="$DIR/slot-$i"
      echo "$lane pid=$$ $(date -Is)" > "$slot/owner"
      break
    fi
  done
  [ -n "$slot" ] && break
  if [ "$(date +%s)" -ge "$deadline" ]; then
    echo "engine_slot: no slot for lane '$lane' after ${WAIT}s (max $MAX)" >&2
    exit 75
  fi
  sleep 2
done

cleanup() { rm -rf "$slot"; }
trap cleanup EXIT INT TERM
"$@"
exit $?
