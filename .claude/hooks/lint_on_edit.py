"""PostToolUse hook: format and lint any Python file the agent edits.

Claude Code sends the tool event as JSON on stdin. Exiting with code 2
sends stderr back to the agent so it can fix the problem itself.
"""

import json
import subprocess
import sys

event = json.load(sys.stdin)
path: str = event.get("tool_input", {}).get("file_path", "")

if not path.endswith(".py"):
    sys.exit(0)

subprocess.run(["uv", "run", "ruff", "format", path], capture_output=True, check=False)
result = subprocess.run(
    ["uv", "run", "ruff", "check", "--fix", path],
    capture_output=True,
    text=True,
    check=False,
)
if result.returncode != 0:
    print(f"ruff found problems in {path}:\n{result.stdout}{result.stderr}", file=sys.stderr)
    sys.exit(2)
