---
name: beat-pair
description: Run beat alignment analysis on a winner/loser script pair. Extracts Q1s, scaffolds 3-column beat tables, identifies listener state at merge, and appends findings to beat_evaluator/model/beat_learnings.md.
---

# beat-pair — Beat Alignment Analysis

Triggered when the user types `/beat-pair` or asks to analyze a winner/loser pair.

**Usage:** `/beat-pair WINNER_CODE LOSER_CODE`

Both scripts must already be in `beat_evaluator/data/script_cache/`. If not, run `/fetch-script` first.
If analyzing multiple pairs this session, run `/check-merges` first to confirm all merge points in one go.

---

## Step 0 — Quick merge sanity check (auto-proceeds unless anomaly detected)

Run base detection on both scripts and display a reference table. **Auto-proceed** to Step 1
unless an anomaly is flagged — do not ask for confirmation if everything looks normal.

```python
import re, sys
from pathlib import Path
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base

def strip_sluglines(text):
    # Strips [Exterior ...] / [Interior ...] production sluglines
    return re.sub(r'\[(?:Exterior|Interior|EXT|INT)[^\]]*\]', '', text, flags=re.IGNORECASE)

def strip_ps_sections(text):
    # Returns script body only — everything after the "Script:" header
    match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', text, re.IGNORECASE)
    return text[match.end():] if match else text

def extract_ps_blocks(raw):
    # Extracts PS 1 / PS 2 / etc. from the pre-Script section
    script_match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', raw, re.IGNORECASE)
    pre_script = raw[:script_match.start()] if script_match else raw[:4000]
    blocks = re.split(r'\n\s*\*{0,2}PS\s*[0-9]+[:.]\*{0,2}', pre_script, flags=re.IGNORECASE)
    results = []
    for b in blocks[1:]:
        cleaned = re.sub(r'[\s\*]+', ' ', b.strip()).strip()
        if len(cleaned) > 50:
            results.append(cleaned[:500])
    return results

anomalies = []
for code, role in [(WINNER_CODE, 'Winner'), (LOSER_CODE, 'Loser')]:
    raw = Path(f'beat_evaluator/data/script_cache/{code}.txt').read_text(encoding='utf-8')
    ps_blocks = extract_ps_blocks(raw)
    body = strip_sluglines(strip_ps_sections(raw))
    base_id, merge_pos, match_counts, flags = detect_base(body)
    total = len(body)
    q1_pct = round(100 * merge_pos / total, 1) if merge_pos else None
    merge_scene = body[merge_pos:merge_pos+200].strip().split('\n')[0] if merge_pos else 'NOT DETECTED'
    conflicts = [b for b in match_counts if b != base_id]
    is_anomaly = (q1_pct is not None and q1_pct > 40) or (q1_pct is not None and q1_pct < 5) or bool(conflicts) or merge_pos is None
    if is_anomaly:
        anomalies.append(code)
    flag = '⚠️' if is_anomaly else '✓'
    print(f"{flag} {code} ({role}) | {base_id.upper()} | Q1={q1_pct}% | PS={len(ps_blocks)} | conflicts={conflicts}")
    print(f'   Merge: "{merge_scene[:110]}"')
    print(f'   Auto: sluglines stripped ✓ | PS extracted ({len(ps_blocks)}) ✓ | base detected ✓')
    print()
print(f"Anomalies requiring confirmation: {anomalies if anomalies else 'none — proceeding automatically'}")
```

Display results as a table:

| Script | Role | Base | Q1% | PS blocks | Merge scene | Status |
|--------|------|------|-----|-----------|-------------|--------|
| WINNER | Winner | ... | ...% | N | "..." | ✓ / ⚠️ |
| LOSER | Loser | ... | ...% | N | "..." | ✓ / ⚠️ |

**If no anomalies:** print "Merge points look clean — proceeding with beat analysis." and continue to Step 1 immediately. No user confirmation needed.

**If any anomaly** (Q1 > 40%, Q1 < 5%, base conflict, NOT DETECTED): stop and write:
> "⚠️ Anomaly detected on [CODE]: [reason]. Please confirm the correct merge point before I proceed."
Wait for user input before continuing.

---

## Step 1 — Extract Q1 for both scripts

Run this Python block for each code (winner, then loser):

```python
import re, sys
from pathlib import Path
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base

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
            results.append(cleaned[:700])
    return results

for code in [WINNER_CODE, LOSER_CODE]:
    raw = Path(f'beat_evaluator/data/script_cache/{code}.txt').read_text(encoding='utf-8')
    ps_blocks = extract_ps_blocks(raw)
    body = strip_sluglines(strip_ps_sections(raw))
    base_id, merge_pos, match_counts, flags = detect_base(body)
    total = len(body)
    q1 = body[:merge_pos].strip() if merge_pos else body
    q1_pct = round(100 * merge_pos / total, 1) if merge_pos else None
    merge_scene = body[merge_pos:merge_pos+200].strip() if merge_pos else 'NOT DETECTED'
    
    print(f"\n{'='*60}")
    print(f"SCRIPT: {code} | BASE: {base_id.upper()} | Q1={q1_pct}%")
    print(f"Merge: {merge_scene[:120].replace(chr(10),' ')}")
    print(f"Q1 ({len(q1):,} chars):\n{q1}")
    for i, ps in enumerate(ps_blocks, 1):
        print(f"\nPS {i}: {ps[:400]}")
```

## Step 2 — Read beat_learnings.md to find the next pair number

Check `beat_evaluator/model/beat_learnings.md` for the last pair number analyzed. New pair = last + 1.
Also read the existing pairs to understand what patterns and failure modes have been identified.

## Step 3 — Read both Q1s deeply before building beat tables

Read each Q1 as a sequence of emotional beats — not plot events. 

**Beat reading standard (mandatory):**
- "What happens" = surface action (brief)
- "Underlying emotion" = what the beat IS emotionally — the feeling, not the plot.
  E.g. "Sets up Marcy's chambers" → "Pours herself into helping her torturer because
  it's her only way out." Capture the emotional truth, not the action.
- "Listener state" = the cumulative emotional posture the listener carries INTO the
  next beat (anticipation / grief / hope / resignation / forward-lean / dread / etc.)

Do NOT collapse to action descriptions. The emotion column enforces the beat reading standard.

## Step 4 — Build 3-column beat tables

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

## Step 5 — Identify listener state at merge

For each script, state explicitly:
- What listener state does the Q1 deliver at the merge point?
- Is the listener in forward-lean urgency, or in grief/confusion/resignation?
- What is the single unresolved thread the listener is leaning into (if any)?

Compare winner vs loser on this dimension.

## Step 6 — Classify pattern / failure mode

**Winning patterns (from existing pairs):**
- Pattern A: Damon's dream → silver wolf → seer → search → hall recognition. Two open questions.
- Pattern B: Dramatic injustice → one stolen cosmic choice → listener demands restoration.
- Pattern C: Celestial prophecy carved in stars → bond proven by suppression force → villain's containment exposed → Damon sensing → destiny approach.

**Failure modes:**
- Type A: No hidden power established — pure victimhood. Listener in resigned empathy.
- Type B: Hidden power established but destroyed on screen — anticipation flips to grief.
- Type C: Multiple open threads + thematic discontinuity at merge — listener mid-processing.

Classify winner and loser, or note if a new pattern/failure mode is emerging.

## Step 7 — Extract learnings

Write 3–5 learnings for the pair. Format:
- **Learning [letter]:** [what this pair teaches, stated as a generalizable rule]

Reference specific beats as evidence. Note if a learning confirms or refines an existing
pattern, or introduces something new.

## Step 8 — Append to beat_learnings.md

Append the full pair analysis to `beat_evaluator/model/beat_learnings.md` using this structure:

```markdown
---

## Pair N — [BASE] Base: [WINNER_CODE] (winner, $X.XX) vs [LOSER_CODE] (loser, $X.XX)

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

[Learning A through E]
```

Also update the "Pairs Still to Analyze" table at the bottom of beat_learnings.md —
mark this pair as Done, remove it from the queue.

## Step 9 — Commit

```
git add beat_evaluator/model/beat_learnings.md && git commit -m "analysis: beat-pair N — [WINNER_CODE] vs [LOSER_CODE]"
```

## Rules

- Always show merge scene text (not just %). This is how the user confirms the detection is correct.
- Always use 3-column beat tables. Never collapse to single column even for speed.
- Always check listener state at merge — this is the core evaluator question.
- PS analysis: note what the PS frames (Damon's compulsion vs Talia's power). 
  Winning PS frames Damon's compulsion. Losing PS frames Talia's suffering or raw power.
- If bases differ between winner and loser, flag it — cross-base pairs are less controlled.
