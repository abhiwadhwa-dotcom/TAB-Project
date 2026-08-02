#!/usr/bin/env python3
"""
Run layered base detection on a single script body passed via stdin.
Usage: echo "<content>" | python3 detect_script.py

Tier 1+2: Python phrase probes (fast, no API cost).
Tier 3:   Claude API call — fires automatically when base='unknown' OR q1_pct > 50%.
          Requires ANTHROPIC_API_KEY set in the shell environment.
          NOTE: Does NOT work inside workflow agents — Claude Code does not expose
          ANTHROPIC_API_KEY to subprocesses. Tier 3 will silently fall back to
          Tier 1/2 result when called from a Bash tool inside an agent.

          IN WORKFLOW AGENTS — do Tier 3 natively instead:
            1. Read the script file (Read tool or Bash cat)
            2. Strip PS block (everything up to and including "Script:" line)
               and sluglines ([Interior...] / [Exterior...] / [EXT/INT...])
            3. Measure total character length of stripped body
            4. Load BEAT_SEQUENCES from detect_bases.py (or embed in agent prompt)
               and scan the body for the EARLIEST occurrence of any base beat
            5. Record the character position of that match
            6. q1_pct = round(100 * position / total_length, 1)
            7. Return base, q1_pct, tier_used=3

Returns JSON: {"base": "rof", "q1_pct": 22.5, "tier_used": 1, "needs_tier3": false}
"""
import sys, re, json, os
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base_layered, BEAT_SEQUENCES

raw = sys.stdin.read()


def strip_sluglines(text):
    return re.sub(r'\[(?:Exterior|Interior|EXT|INT)[^\]]*\]', '', text, flags=re.IGNORECASE)


def strip_ps(text):
    m = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', text, re.IGNORECASE)
    return text[m.end():] if m else text


def run_tier3(body, tentative_base, total):
    """Call Claude API to find the true merge point via beat-sequence comparison."""
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])

        # Build beat descriptions — include tentative base first, then others as fallback
        bases_to_show = ([tentative_base] if tentative_base in BEAT_SEQUENCES else []) + \
                        [b for b in BEAT_SEQUENCES if b != tentative_base]
        beat_desc = ""
        for b in bases_to_show:
            beat_desc += f"\n\n{b.upper()} base — opening beats (in order):\n"
            for beat in BEAT_SEQUENCES[b]:
                beat_desc += f"  - {beat[0]}: {beat[1]}\n"

        # Pass first 8000 chars — enough to cover any realistic Q1+merge boundary
        script_excerpt = body[:8000]

        prompt = f"""You are finding the merge point in a TAB werewolf romance promotional script.

The merge point is where the original Q1 content ends and the standard base narrative begins.
Tentative base from phrase detection: {tentative_base}

Known base narratives and their opening beats:{beat_desc}

SCRIPT (PS and sluglines already stripped — first 8000 chars):
{script_excerpt}

Find the EARLIEST point where any of the above base narratives begins. Return JSON only:
{{"base": "<base_id>", "merge_text": "<verbatim first 20-25 words of base content at merge point>", "confidence": "high|medium|low"}}

Rules:
- merge_text must be copied verbatim from the script above
- If the tentative base is wrong, correct it
- If no recognisable base narrative is found, return {{"base": "unknown", "merge_text": null, "confidence": "low"}}"""

        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}]
        )

        result = json.loads(response.content[0].text.strip())
        merge_text = result.get('merge_text')
        t3_base = result.get('base', tentative_base)

        if merge_text:
            # Locate merge_text in body (case-insensitive, first 40 chars as anchor)
            anchor = merge_text[:40].lower()
            pos = body.lower().find(anchor)
            if pos >= 0:
                q1_pct = round(100 * pos / total, 1)
                return t3_base, pos, q1_pct, 3

        # Claude found nothing
        return t3_base if t3_base != 'unknown' else tentative_base, None, None, 3

    except Exception:
        # Tier 3 failed — caller keeps Tier 1/2 result as-is
        return tentative_base, None, None, 3


# ── Main ──────────────────────────────────────────────────────────────────────

body = strip_sluglines(strip_ps(raw))
total = len(body)

if total < 100:
    print(json.dumps({'base': 'unknown', 'q1_pct': None, 'tier_used': 0,
                      'needs_tier3': False, 'error': 'content_too_short'}))
    sys.exit(0)

# Tier 1 + Tier 2 (Python phrase probes)
base_id, merge_pos, match_counts, flags, tier_used = detect_base_layered(body)
q1_pct = round(100 * merge_pos / total, 1) if merge_pos is not None else None

needs_tier3 = (base_id == 'unknown') or (q1_pct is not None and q1_pct > 50)

# Tier 3 — fires automatically, no workflow changes needed
if needs_tier3:
    t3_base, t3_pos, t3_q1, t3_tier = run_tier3(body, base_id, total)
    if t3_pos is not None:
        base_id = t3_base
        merge_pos = t3_pos
        q1_pct = t3_q1
        tier_used = t3_tier

print(json.dumps({
    'base': base_id,
    'q1_pct': q1_pct,
    'tier_used': tier_used,
    'needs_tier3': needs_tier3,
}))
