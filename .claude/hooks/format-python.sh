#!/bin/bash
# PostToolUse hook: formats a Python file with black after Claude edits or writes it.
# Does nothing for non-Python files, or if black is not installed.

file=$(jq -r '.tool_input.file_path // empty')

# Only format .py files that exist
[[ "$file" == *.py && -f "$file" ]] || exit 0

# Use black from the project venv if it is there, otherwise from PATH
black="$CLAUDE_PROJECT_DIR/venv/bin/black"
[[ -x "$black" ]] || black=$(command -v black) || exit 0

"$black" --quiet "$file"
exit 0
