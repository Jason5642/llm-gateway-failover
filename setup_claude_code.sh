#!/usr/bin/env bash
# Session-scoped Claude Code CLI & OpenAI-compatible gateway helper.
# Avoids global ANTHROPIC_API_KEY overrides when switching between subscription and API routing.

set -euo pipefail

if [ -z "${APIVEL_API_KEY:-}" ]; then
  echo "Error: export APIVEL_API_KEY first."
  exit 1
fi

export ANTHROPIC_BASE_URL="https://apivel.com/anthropic"
export ANTHROPIC_API_KEY="$APIVEL_API_KEY"
export OPENAI_BASE_URL="https://apivel.com/v1"
export OPENAI_API_KEY="$APIVEL_API_KEY"

echo "Session configured for APIVEL (OpenAI + Anthropic endpoints)."
echo "Run: claude  (or launch Cursor / DeepSeek Harness from this shell)"
