# /fetch-script — Fetch script from Google Drive and detect base

Invoke the `fetch-script` skill (`.claude/skills/fetch-script/SKILL.md`).

Arguments: `$ARGUMENTS` — expected format: `RCPI_CODE DRIVE_LINK`

Parse the arguments to extract the script code (first token) and the Drive link (second token).
Then follow the skill exactly.
