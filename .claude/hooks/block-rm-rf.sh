#!/bin/bash
# PreToolUse hook: blocks "rm -rf" (and variants like -fr, -r -f, --recursive --force).
# Exit code 2 tells Claude Code to block the command and show the message to Claude.

cmd=$(jq -r '.tool_input.command // empty')

if echo "$cmd" | grep -Eq '(^|[;&|[:space:]])rm[[:space:]]+(.*[[:space:]])?(-[a-zA-Z]*[rR][a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*[rR])' \
  || { echo "$cmd" | grep -Eq '(^|[;&|[:space:]])rm[[:space:]]' \
       && echo "$cmd" | grep -Eq '(^|[[:space:]])(-[a-zA-Z]*[rR]|--recursive)([[:space:]]|$)' \
       && echo "$cmd" | grep -Eq '(^|[[:space:]])(-[a-zA-Z]*f|--force)([[:space:]]|$)'; }; then
  echo "Blocked: 'rm -rf' is not allowed in this project." >&2
  exit 2
fi

exit 0
