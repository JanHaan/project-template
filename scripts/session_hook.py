#!/usr/bin/env python3
"""Tell a starting session where it stands.  Run by the agent harness.

Claude Code runs it from the checked-in .claude/settings.json at every
session start: a new session, a resumed one, and one whose context was
just cleared or compacted.  What it prints becomes the session's context.

- In an item's worktree it prints `item.py resume`: the state, the gate
  runs, the journal's last lines and the next step.
- Otherwise, in a session whose environment has ROADMAP_MANAGER=1, while a roadmap
  manager is running in this clone, it prints `manager.py brief`: the
  last handoff, the ledger, what is running, the unread reports and the
  open questions.  That is what makes clearing the context a handoff
  rather than a loss.

It never fails a session: any error is one line on standard error, exit 0.
Another harness gets the same text by running the two commands itself.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def tool(script: str, *args: str, cwd: Path) -> str:
    result = subprocess.run([sys.executable, str(HERE / script), *args], cwd=cwd, text=True,
                            capture_output=True, timeout=60)
    return result.stdout.strip() if result.returncode == 0 else ""


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except ValueError:
        event = {}
    cwd = Path(event.get("cwd") or os.getcwd())
    source = event.get("source", "startup")
    # An item's worktree decides first: an agent started from the manager's
    # shell inherits its variable and is still that item's agent.
    text = tool("item.py", "resume", cwd=cwd)
    if text:
        print(f"[session {source}: this directory is an item's worktree; background commands and subagents of "
              f"an earlier session have ended]\n")
        print(text)
        return
    if os.environ.get("ROADMAP_MANAGER") == "1":
        text = tool("manager.py", "brief", cwd=cwd)
        if text:
            print(f"[session {source}: you are this clone's roadmap manager; this is your whole starting context]\n")
            print(text)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # a hook must not stop a session from starting
        print(f"session_hook.py: {error}", file=sys.stderr)
    sys.exit(0)
