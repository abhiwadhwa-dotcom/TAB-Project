# /save — Save current session state to memory

Triggered when the user types `/save` or asks "save this session."

Do the following immediately, in order:

1. **Write or update the current session memory file** in
   `/Users/abhiwadhwa/.claude/projects/-Users-abhiwadhwa-Documents-TAB-Project/memory/`
   with a filename like `session_state_YYYY-MM-DD.md`.
   Cover: strategic direction, what was built/discovered this session,
   what's pending (numbered list), any API/network details needed to resume,
   related memory links.

2. **Update `MEMORY.md` index** — make the new session state the first entry,
   mark prior session states as "(superseded)".

3. **Append to `data/CHANGELOG.md`** — a dated entry covering any new
   infrastructure, findings, or decisions made this session. Follow the
   format of existing entries. Only write it if there is something worth
   recording (skip if nothing significant happened since the last entry).

4. **Commit CHANGELOG** if updated:
   `git add data/CHANGELOG.md && git commit -m "docs: CHANGELOG — [date] [brief]"`

5. Confirm to the user: "Saved. Memory file: [filename]. CHANGELOG: [updated/skipped]."
