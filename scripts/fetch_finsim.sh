#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="$ROOT_DIR/external/finsim"

if [ -d "$TARGET_DIR/.git" ]; then
  echo "FinSim already cloned at $TARGET_DIR"
  exit 0
fi

rm -rf "$TARGET_DIR"
git clone https://github.com/cmu-sei/finsim "$TARGET_DIR"
echo "FinSim cloned into $TARGET_DIR"

