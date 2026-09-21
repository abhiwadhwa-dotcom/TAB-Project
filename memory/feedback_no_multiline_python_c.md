---
name: feedback-no-multiline-python-c
description: Never write multi-line python3 -c commands — they always prompt regardless of permissions
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 2035bdb3-7bfd-495c-b930-1efe0084cf47
  modified: 2026-07-26T08:33:37.143Z
---

Never write `python3 -c "` with newlines inside the string. The `*` wildcard in Bash permission patterns does not match newlines, so multi-line `-c` commands always trigger a permission prompt even with `Bash(python3 *)` in the allow list.

**Why:** User kept getting approval prompts during sessions even after permissions were set up. Root cause traced to multi-line python3 -c strings bypassing wildcard matching.

**How to apply:** When writing a python3 -c command, always use one of these two approaches instead:
1. **Single-line with semicolons:** `python3 -c "import csv; reader = csv.DictReader(open('f.csv')); ..."`
2. **Temp script file:** Write code to `/tmp/tab_SOMETHING.py` using the Write tool, then run `python3 /tmp/tab_SOMETHING.py` — covered by `Bash(python3 /tmp/*)` in the allow list.

**CRITICAL — temp file location:** Always write temp scripts to `/tmp/filename.py` (flat, one level). NEVER write to the scratchpad (`/private/tmp/claude-502/.../scratchpad/`) — that path has a session-specific UUID that changes every session and can never be statically allowed. The `/tmp/` flat path IS permanently allowed.

Never use multi-line `python3 -c "...\n..."` — not even for readability. The prompt cost is not worth it.
