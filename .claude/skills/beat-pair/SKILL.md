---
name: beat-pair
description: Run beat alignment analysis on a winner/loser script pair. Extracts Q1s, scaffolds 3-column beat tables, identifies listener state at merge, and appends findings to beat_evaluator/model/beat_learnings.md.
---

> **TOOL BOUNDARY — DO NOT CROSS**
> This skill operates entirely within `beat_evaluator/`. Do NOT read from `diagnostic/` or `data/status.csv` for any reason during this task. Permitted sources: `beat_evaluator/model/`, `beat_evaluator/tools/`, the `TAB Final Script Data` CSV, and Google Drive (via MCP). Concept family and base must come from the fetched script text and `detect_bases` — never from q1_family, base_id, or any 12-lens field in the Diagnostic Tool.

# beat-pair — Beat Alignment Analysis

Triggered when the user types `/beat-pair` or asks to analyze a winner/loser pair.

**Usage:** `/beat-pair WINNER_CODE LOSER_CODE`

Scripts are fetched directly from Google Drive — no cache required.
If `/check-merges` was already run this session, the script content is already in context — reuse it. Do not re-fetch.
If running beat-pair standalone (without check-merges), fetch now using Step 0 below.

---

## Step 0 — Fetch scripts + merge sanity check (auto-proceeds unless anomaly detected)

**Sub-step 0a — Fetch both scripts from Drive (skip if already in context from check-merges)**

```python
import csv, re, sys
from pathlib import Path
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base_layered, SCOPE_BASES

csv_path = next(Path('beat_evaluator/data').glob('TAB Final Script Data*.csv'))
meta = {}
with open(csv_path, encoding='utf-8') as f:
    for row in csv.DictReader(f):
        code = row.get('Script Codes', '').strip()
        if code in [WINNER_CODE, LOSER_CODE] and code not in meta:
            meta[code] = {
                'link': row.get('Script Links', '').strip(),
                'cpi': row.get('Cost per Install', '').strip(),
                'length': row.get('Length', '').strip(),
            }

def extract_file_id(link):
    m = re.search(r'/d/([a-zA-Z0-9_-]+)', link)
    if m: return m.group(1)
    m = re.search(r'[?&]id=([a-zA-Z0-9_-]+)', link)
    if m: return m.group(1)
    return None

# For each code: extract file ID, fetch via mcp__claude_ai_Google_Drive__read_file_content
# Store result as: scripts = {code: raw_content_string}
```

Fetch each code:
- `file_id = extract_file_id(meta[code]['link'])`
- Call `mcp__claude_ai_Google_Drive__read_file_content` with `file_id`
- Store raw content in `scripts[code]`
- Report: `Fetched {code} ({len(raw):,} chars)`

**Sub-step 0b — Run layered base detection on both scripts**

```python
def strip_sluglines(text):
    return re.sub(r'\[(?:Exterior|Interior|EXT|INT)[^\]]*\]', '', text, flags=re.IGNORECASE)

def strip_ps_sections(text):
    match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', text, re.IGNORECASE)
    return text[match.end():] if match else text

def extract_ps_blocks(raw):
    script_match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', raw, re.IGNORECASE)
    pre_script = raw[:script_match.start()] if script_match else raw[:4000]
    blocks = re.split(r'\n\s*\*{0,2}PS\s*[0-9]+[:.]\*{0,2}', pre_script, flags=re.IGNORECASE)
    results = []
    for b in blocks[1:]:
        cleaned = re.sub(r'[\s\*]+', ' ', b.strip()).strip()
        if len(cleaned) > 50:
            results.append(cleaned[:500])
    return results

detection = {}
anomalies = []

for code, role in [(WINNER_CODE, 'Winner'), (LOSER_CODE, 'Loser')]:
    raw = scripts[code]
    ps_blocks = extract_ps_blocks(raw)
    body = strip_sluglines(strip_ps_sections(raw))
    base_id, merge_pos, match_counts, flags, tier = detect_base_layered(body)
    total = len(body)
    q1_pct = round(100 * merge_pos / total, 1) if merge_pos is not None else None
    merge_scene = body[merge_pos:merge_pos+200].strip().split('\n')[0] if merge_pos is not None else 'NOT DETECTED'
    conflicts = [b for b in match_counts if b != base_id]
    in_scope = base_id in SCOPE_BASES

    detection[code] = {
        'base': base_id, 'merge_pos': merge_pos, 'q1_pct': q1_pct,
        'merge_scene': merge_scene, 'ps_blocks': ps_blocks, 'body': body,
        'in_scope': in_scope, 'tier': tier,
    }

    is_anomaly = (not in_scope) or (q1_pct is not None and q1_pct > 40) or \
                 (q1_pct is not None and q1_pct < 5) or bool(conflicts) or merge_pos is None
    if is_anomaly:
        anomalies.append(code)
    flag = '⚠️' if is_anomaly else '✓'
    tier_label = f"T{tier}" if isinstance(tier, int) else str(tier)
    print(f"{flag} {code} ({role}) | {base_id.upper()} ({tier_label}) | Q1={q1_pct}% | PS={len(ps_blocks)} | conflicts={conflicts}")
    print(f'   Merge: "{merge_scene[:110]}"')

print(f"\nAnomalies: {anomalies if anomalies else 'none — proceeding automatically'}")
```

Display results as a table:

| Script | Role | Base | Tier | Q1% | PS blocks | Merge scene | Status |
|--------|------|------|------|-----|-----------|-------------|--------|
| WINNER | Winner | ... | T1 | ...% | N | "..." | ✓ / ⚠️ |
| LOSER | Loser | ... | T1 | ...% | N | "..." | ✓ / ⚠️ |

**If no anomalies:** print "Merge points look clean — proceeding with beat analysis." and continue to Step 1 immediately. No user confirmation needed.

**If any anomaly** (out of scope, Q1 > 40%, Q1 < 5%, base conflict, NOT DETECTED): stop and write:
> "⚠️ Anomaly detected on [CODE]: [reason]. Please confirm the correct merge point before I proceed."
Wait for user input before continuing.

---

## Step 1 — Extract Q1 for both scripts

Using `detection` dict built in Step 0 (already in context — do NOT re-fetch):

```python
for code in [WINNER_CODE, LOSER_CODE]:
    d = detection[code]
    body = d['body']
    merge_pos = d['merge_pos']
    ps_blocks = d['ps_blocks']
    base_id = d['base']
    q1_pct = d['q1_pct']

    q1 = body[:merge_pos].strip() if merge_pos is not None else body
    merge_scene = body[merge_pos:merge_pos+200].strip() if merge_pos is not None else 'NOT DETECTED'

    print(f"\n{'='*60}")
    print(f"SCRIPT: {code} | BASE: {base_id.upper()} | Q1={q1_pct}%")
    print(f"Merge: {merge_scene[:120].replace(chr(10),' ')}")
    print(f"Q1 ({len(q1):,} chars):\n{q1}")
    for i, ps in enumerate(ps_blocks, 1):
        print(f"\nPS {i}: {ps[:400]}")
```

## Step 2 — Look up and analyze the winning PS for both scripts

Look up the winning PS number from column "PS Number" in the CSV for each script.
Read the full PS text verbatim. **Never use column "Winning PS Primary Text" — confirmed
wrong on multiple scripts.** Always read the PS text from the script document itself.

```python
import csv
from pathlib import Path

def get_winning_ps_number(code):
    csv_path = Path('beat_evaluator/data/TAB Final Script Data with PS  Automation - Sheet1.csv')
    with open(csv_path, encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            for col in ['Script Code', 'RCPI Code', 'Code']:
                if code in str(row.get(col, '')):
                    return row.get('PS Number', '').strip()
    return None

for code, role in [(WINNER_CODE, 'Winner'), (LOSER_CODE, 'Loser')]:
    ps_num = get_winning_ps_number(code)
    print(f"{code} ({role}): Winning PS = {ps_num if ps_num else 'NOT FOUND IN CSV'}")
```

Then read the full PS text from the extracted blocks printed in Step 1:
- If ps_num = "Base" or blank: script ran without a PS — note it, skip PS analysis for this script
- If ps_num = "1", "2", etc.: find that numbered block in the Step 1 output and read its full text

For each script, write:
- **Winning PS:** [number, or Base/none]
- **Full PS text:** [verbatim — no truncation, no paraphrase. A PS may open with one frame
  and close with another — the full arc is what matters. This is permanent rule from CLAUDE.md.]
- **Emotional frame:** what this PS establishes before the Q1 starts
  - *Mechanism frame* — centers Damon's inability to control his response (compulsion, involuntary pull)
  - *Outcome frame* — centers what destiny decrees or what Talia will become
  - *Irony frame* — juxtaposes who Talia is vs. how she's treated (or vs. what Damon did)
  - *Suffering frame* — centers Talia's current pain or status; no hidden promise
  - *Power frame* — announces Talia's hidden power directly before Q1 begins
  - *Other* — describe
- **Listener entry state:** the emotional posture the listener carries INTO beat 1 of the Q1.
  Concretely: what is the listener primed to notice or look for because of this PS?

**If PS-only script (Q1% < 10%):** the PS is the full creative differentiation.
Analyze it with the same beat-reading depth as a Q1 arc — not as a header, as the main event.

**PS comparison (write after analyzing both):**
- Does the winner PS frame something the loser PS doesn't?
- Does winner PS prime the listener to notice a specific beat in the Q1 that the loser PS would cause them to miss?
- Does the PS difference compound the Q1 arc difference, or are they independent?

---

## Step 3 — Read beat_learnings.md to find the next pair number

Check `beat_evaluator/model/beat_learnings.md` for the last pair number analyzed. New pair = last + 1.
Also read the existing pairs to understand what patterns and failure modes have been identified.

## Step 4 — Read both Q1s deeply before building beat tables

Read each Q1 as a sequence of emotional beats — not plot events. 

**Beat reading standard (mandatory):**
- "What happens" = surface action (brief)
- "Underlying emotion" = what the beat IS emotionally — the feeling, not the plot.
  E.g. "Sets up Marcy's chambers" → "Pours herself into helping her torturer because
  it's her only way out." Capture the emotional truth, not the action.
- "Listener state" = the cumulative emotional posture the listener carries INTO the
  next beat (anticipation / grief / hope / resignation / forward-lean / dread / etc.)

Do NOT collapse to action descriptions. The emotion column enforces the beat reading standard.

## Step 5 — Build 3-column beat tables

One table per script. Format (mandatory — never collapse):

```
| # | What happens | Underlying emotion | Listener state |
|---|---|---|---|
| 1 | ... | ... | ... |
| 2 | ... | ... | ... |
```

Group beats at whatever granularity captures the emotional arc. Typically 6–12 beats
per Q1. Add columns if they add value (e.g. "Power signal" for tracking hidden power
establishment, "Base readiness" at merge beat).

## Step 6 — Identify listener state at merge

For each script, state explicitly:
- What listener state does the Q1 deliver at the merge point?
- Is the listener in forward-lean urgency, or in grief/confusion/resignation?
- What is the single unresolved thread the listener is leaning into (if any)?

Compare winner vs loser on this dimension.

## Step 7 — Classify pattern / failure mode

**Winning patterns (from existing pairs):**
- Pattern A: Damon's dream → silver wolf → seer → search → hall recognition. Two open questions.
- Pattern B: Dramatic injustice → one stolen cosmic choice → listener demands restoration.
- Pattern C: Celestial prophecy carved in stars → bond proven by suppression force → villain's containment exposed → Damon sensing → destiny approach.

**Failure modes:**
- Type A: No hidden power established — pure victimhood. Listener in resigned empathy.
- Type B: Hidden power established but destroyed on screen — anticipation flips to grief.
- Type C: Multiple open threads + thematic discontinuity at merge — listener mid-processing.

Classify winner and loser, or note if a new pattern/failure mode is emerging.

## Step 8 — Extract learnings

Write 3–5 learnings for the pair. Format:
- **Learning [letter]:** [what this pair teaches, stated as a generalizable rule]

Reference specific beats as evidence. Note if a learning confirms or refines an existing
pattern, or introduces something new.

## Step 9 — Append to beat_learnings.md

Append the full pair analysis to `beat_evaluator/model/beat_learnings.md` using this structure:

```markdown
---

## Pair N — [BASE] Base: [WINNER_CODE] (winner, $X.XX) vs [LOSER_CODE] (loser, $X.XX)

### PS Analysis

**[WINNER_CODE] — Winning PS (PS [N] / Base):**
[Full PS text verbatim]
**Frame:** [mechanism / outcome / irony / suffering / power / other]
**Listener entry state:** [emotional posture listener carries into beat 1 of Q1]

**[LOSER_CODE] — Winning PS (PS [N] / Base):**
[Full PS text verbatim — or "No PS — base script" if AN = Base]
**Frame:** [frame type]
**Listener entry state:** [emotional posture]

**PS comparison:** [does winner PS prime the listener differently? does the PS difference
compound or counteract the Q1 arc difference?]

---

**[WINNER_CODE]** — Winner, $X.XX, Q1=X% — "[Q1 concept name]"
[Beat table]

**Merge scene:** "[first line of base at merge point]"
**Listener state at merge:** [description]

---

**[LOSER_CODE]** — Loser, $X.XX, Q1=X% — "[Q1 concept name]"
[Beat table]

**Merge scene:** "[first line of base at merge point]"
**Listener state at merge:** [description]

---

### Winner vs Loser at Merge

| Moment | [LOSER_CODE] (loser) | [WINNER_CODE] (winner) |
|---|---|---|
| ... | ... | ... |

### Pair N Learnings

[Learning letters — Q1 learnings first, PS learnings labeled separately if any]
```

Also update the "Pairs Still to Analyze" table at the bottom of beat_learnings.md —
mark this pair as Done, remove it from the queue.

## Step 10 — Section 5A check + PS Learnings check (mandatory — do before committing)

Both checks must be completed in writing before proceeding. Neither can be skipped or deferred.

### 10A — Section 5A check (Q1 arc learnings)

Read `beat_evaluator/model/architecture.md` Section 5A. Answer these three questions explicitly.

**Q1 — New failure instance?**
Does the loser in this pair exhibit a failure behavior not already listed in Section 5A?
- If YES: add it to Section 5A now under "Failure instances observed" with the script code
  and a concrete description. Same format as existing entries.
- If NO: write "Section 5A failure instances — no new instance. [LOSER_CODE] maps to
  existing: [which instance]."

**Q2 — New winning template?**
Does the winner use a Q1 structure not already listed in Section 5A?
- If YES: add it to Section 5A under "Winning templates observed" with the script code,
  CPI, and a description of the structural arc.
- If NO: write "Section 5A templates — no new template. [WINNER_CODE] matches existing:
  [which template]."

**Q3 — Existing entry materially wrong or incomplete?**
Does this pair show that an existing Section 5A entry is mis-described or missing
a key dimension?
- If YES: update the entry now and note what changed.
- If NO: write "Section 5A existing entries — no revision needed."

### 10B — PS Learnings check (PS frame learnings)

Read the `## PS Learnings` section in `beat_evaluator/model/beat_learnings.md`.
Answer these two questions explicitly.

**Q4 — New PS learning?**
Does this pair surface a PS insight that is testable before reading the Q1 and is NOT
already covered by PS-1 through PS-N?
- If YES: add it to the PS Learnings section now as the next PS-N entry, same format
  as existing entries. Must be a standalone PS rule — not a PS×Q1 interaction rule.
  Test: *can this rule be applied to the PS alone, before reading the Q1?* If no → leave
  in per-pair comparison prose, not a PS Learning.
- If NO: write "PS Learnings — no new rule. [WINNER/LOSER] PS maps to existing: [which rule]."

**Q5 — Existing PS Learning update needed?**
Does this pair show that an existing PS-N entry is mis-described, missing a sub-variant,
or needs a concrete example added?
- If YES: update the entry now and note what changed.
- If NO: write "PS Learnings existing entries — no revision needed."

Only proceed to Step 11 after all five questions (Q1–Q5) are answered in writing.

## Step 11 — Update pair count + commit

**First: update all pair count phrases in architecture.md (automated)**

```python
import re
from pathlib import Path

arch_path = Path('beat_evaluator/model/architecture.md')
content = arch_path.read_text(encoding='utf-8')

def inc_match(m):
    return m.group(0).replace(m.group(1), str(int(m.group(1)) + 1))

# Covers: "N pairs analyzed", "N pairs done", "all N pairs"
for pat in [r'(\d+) pairs analyzed', r'(\d+) pairs done', r'all (\d+) pairs']:
    content = re.sub(pat, inc_match, content)

arch_path.write_text(content, encoding='utf-8')
print("Pair counts updated in architecture.md.")
```

**Then commit — include architecture.md if Section 5A or pair count changed:**

```
git add beat_evaluator/model/beat_learnings.md beat_evaluator/model/architecture.md \
  && git commit -m "analysis: beat-pair N — [WINNER_CODE] vs [LOSER_CODE]"
```

**Then log to Google Sheet (mandatory — runs after every pair):**

```bash
python3 beat_evaluator/tools/track_pair.py \
  --pair N \
  --winner WINNER_CODE \
  --loser LOSER_CODE \
  --base BASE_ID \
  --pattern "Pattern name (e.g. Pattern A / new)" \
  --failure_mode "Failure mode (e.g. Type B / new)" \
  --notes "One-line summary of the key learning"
```

Expected output: `✓ Pair N logged to Beat Pair Tracker sheet`
If it fails (network error), note it but do not block the session.

**CHANGELOG reminder (session-end — not per pair):**
If any pairs were run this session, `data/CHANGELOG.md` must be updated before
the session closes. This is part of the SESSION END PROTOCOL in CLAUDE.md.
Do not defer it to the next session.

## Rules

- Always show merge scene text (not just %). This is how the user confirms the detection is correct.
- Always use 3-column beat tables. Never collapse to single column even for speed.
- Always check listener state at merge — this is the core evaluator question.
- **PS analysis is mandatory in every pair (Step 2).** Always read the full PS text before
  forming any frame judgment — a PS may open with one frame and close with another.
  Never use column "Winning PS Primary Text" (AO) — confirmed wrong. Always use column
  "PS Number" (AN) to identify the PS, then read it from the script document.
- **PS-only scripts (Q1% < 10%):** treat the PS as the Q1 arc, not as a header. Analyze
  its beats with the same depth as a standard Q1.
- If bases differ between winner and loser, flag it — cross-base pairs are less controlled.
