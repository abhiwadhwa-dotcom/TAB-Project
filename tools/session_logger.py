"""
Appends a lightweight breadcrumb to data/session_notes.md after every Claude response.
Called by the Stop hook in .claude/settings.json.
Records: timestamp, git HEAD, modified/untracked files, last 3 commits.
Does NOT record what was discussed — that is Claude's job via memory files.
"""

import subprocess
import sys
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
NOTES_FILE = PROJECT_ROOT / "data" / "session_notes.md"


def run(cmd):
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=PROJECT_ROOT)
        return result.stdout.strip()
    except Exception:
        return ""


def main():
    ts = datetime.now().strftime("%Y-%m-%d %H:%M")
    git_head = run(["git", "log", "--oneline", "-1"])
    git_status = run(["git", "status", "--short"])
    recent_commits = run(["git", "log", "--oneline", "-3"])

    entry = f"\n---\n**{ts}**\n"
    entry += f"HEAD: `{git_head}`\n"

    if git_status:
        entry += f"Modified/untracked:\n```\n{git_status}\n```\n"

    if recent_commits:
        entry += f"Recent commits:\n```\n{recent_commits}\n```\n"

    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
