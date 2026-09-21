---
name: session-state-2026-07-23b
description: Webapp complete (corpus tab + new script tab); tool validated on RCPI5125; next step is test more verdict types
metadata: 
  node_type: memory
  type: project
  originSessionId: d1587074-b389-4bb2-b761-b7c62b92c61c
  modified: 2026-07-23T14:33:45.825Z
---

## What exists now

**`tools/rework_diagnostic.py`** — fully built and working (commits dc3bf57 → 3571efc).
- Three-phase pipeline: 9 parallel Haiku agents → Python discriminant gate → Sonnet synthesis + brief
- `--script_code` (corpus) and `--script_file` (new script) modes
- `--dry_run` mode (gate-only, no API calls)
- First live test confirmed: RCPI5125 → VERDICT: REWORK

**`tools/webapp.py`** — fully built and working (commits 3518492, dc28088).
- Port 8080 (not 5000 — AirPlay conflict)
- Corpus tab: searchable/filterable script list, SSE streaming, agent pills, verdict banner, finding cards
- New Script tab: base selector, q1_family input, textarea, file upload, SSE streaming via POST /run-new → /stream/<job_id>

## API / network

- Madeye proxy (OpenAI-compatible), NOT direct Anthropic SDK
- Base URL: `https://madeye.internal.pocketfm.org/v1`
- Key: stored in `~/.zshrc` as `MADEYE_API_KEY`
- Models: `claude-haiku-4-5` (Phase 1), `claude-sonnet-5` (Phase 2+3)
- Requires PocketFM VPN (OpenVPN Connect)

## Start webapp next session

```
cd /Users/abhiwadhwa/Documents/TAB-Project && python3 tools/webapp.py
```
Open: http://localhost:8080

## What's still pending

- Validate tool on WINNER and SCALE-WATCH scripts (only REWORK tested so far)
- Mode B (full rewrite brief) — explicitly deferred; guardrails PENDING
- synthesis.md is stale: reflects 34 scripts, actual count is 74
