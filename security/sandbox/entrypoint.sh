#!/usr/bin/env bash
# Restricted entrypoint. Runs the given script in /home/sandbox only.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: entrypoint.sh <script> [args...]" >&2
  exit 2
fi

SCRIPT="$1"
shift

# No network, restricted fs, hard timeouts enforced by docker --cpus/--memory
exec timeout "${VIBE_TIMEOUT:-60}" python3 "$SCRIPT" "$@"
