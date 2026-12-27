#!/usr/bin/env bash
# Install locked dependencies and Git hooks. Safe to run again.
set -euo pipefail

cd "$(dirname "$0")/.."

uv sync --locked

if git rev-parse --git-dir >/dev/null 2>&1; then
  uv run --locked pre-commit install
fi
