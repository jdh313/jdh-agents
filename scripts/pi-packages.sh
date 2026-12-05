#!/usr/bin/env bash
# Standalone Pi outputs are committed under packages/pi/<plugin>/.
# Each package directory is a complete AgentForge-owned snapshot; never put
# settings, node_modules, or other consumer data inside those directories.
# Runs the same pinned, hash-verified compiler as the marketplace
# (scripts/agentforge.sh); AGENTFORGE_BIN / AGENTFORGE_PROJECT work as there
# and are never the merge gate.
set -euo pipefail

REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
ACTION="${1:-check}"

if [ "$#" -gt 1 ] || { [ "$ACTION" != compile ] && [ "$ACTION" != check ]; }; then
  echo "Usage: scripts/pi-packages.sh [compile|check] (default: check)" >&2
  exit 2
fi

shopt -s nullglob
DEFINITIONS=("${REPO_ROOT}"/plugins/*/PACKAGE.pi.yaml)
[ "${#DEFINITIONS[@]}" -gt 0 ] || { echo "error: no standalone Pi definitions found" >&2; exit 1; }
for definition in "${DEFINITIONS[@]}"; do
  plugin="$(basename -- "$(dirname -- "$definition")")"
  "${REPO_ROOT}/scripts/agentforge.sh" package "$ACTION" "$definition" \
    --target pi --out "${REPO_ROOT}/packages/pi/${plugin}"
done
