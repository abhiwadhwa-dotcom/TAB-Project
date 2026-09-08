"""
DOES THE FINISHED BRIEF CONTRADICT ITSELF? — read the output, not the intentions.

The cause was removed (checks.py settles every requirement before a word is written, and the
sections quote rather than judge). Removing a cause is not the same as proving the effect is
gone, and this project has been wrong about exactly that before. So the finished brief is read
back and asked one question.

WHAT COUNTS — Abhi's definition, 2026-09-07. A contradiction is TWO DIFFERENT ANSWERS TO THE
SAME QUESTION about the same beat. Two different answers to DIFFERENT questions about the same
beat is not a contradiction and must not be reported as one: beat 1 can fail to catch what the
PS promised and still do the opening's job, and the writer needs both.

TWO CONTROLS RUN FIRST, both from the real brief that failed:
  * the two sentences that actually contradicted each other (beats 4-5, seeded compulsion versus
    no compulsion signal at all) MUST be caught.
  * the two sentences about beat 1 that answered DIFFERENT questions MUST NOT be caught.
If either control fails, the instrument is wrong and its verdict on a real brief means nothing.

    python3 contradict.py CODE
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import llm

SYSTEM = (
 "You read a brief written for the writer of an audio drama and look for ONE fault: the brief "
 "contradicting itself.\n\n"
 "A CONTRADICTION is two statements that give DIFFERENT ANSWERS TO THE SAME QUESTION about the "
 "same beat. For example: one place says beats 4-5 establish the compulsion, another says beats "
 "4-5 carry no compulsion signal at all. Same question, opposite answers.\n\n"
 "NOT A CONTRADICTION — do not report these:\n"
 "- Two statements about the same beat answering DIFFERENT questions. 'Beat 1 does not pick up "
 "what the PS promised' and 'beat 1 puts Talia in the right opening state' are both true at "
 "once. A beat has several jobs.\n"
 "- Praise and criticism that sit at different levels of detail but do not conflict.\n"
 "- A verdict and a caveat on that verdict.\n\n"
 "RANGES STILL COUNT. If one statement covers beats 4-7 and another covers beats 4-5, they "
 "overlap on beats 4 and 5, and if they answer the same question differently about those beats "
 "it IS a contradiction. Do not excuse a conflict because the two statements used different "
 "spans.\n\n"
 "A brief that says complementary things about a beat is doing its job. Report only a pair a "
 "writer could not act on because it cannot be true both ways.\n\n"
 "For each contradiction, reply with exactly:\n"
 "CONTRADICTION\n"
 "BEAT: <number or range>\n"
 "QUESTION: <the one question both statements answer, under 15 words>\n"
 "A: <the first statement, quoted>\n"
 "B: <the second statement, quoted>\n\n"
 "If there are none, reply with the single word NONE and nothing else.")

# The two statements that actually reached a writer, from Shlok's Catalyst brief, 2026-09-07.
CONTROL_BAD = """# What is working
Beats 4–7 hand the middle stretch a fully seeded, unlocated compulsion in Damon and a plausible
mechanism (the towel errand) already primed to deliver Talia into his space.

# What is going wrong
Beats 4–5 spend two full beats establishing Damon's reputation, rumor, and arrival through
collective/unreadable interiority, with no compulsion signal at all before beat 7 introduces it
fresh."""

# Two statements about beat 1 answering DIFFERENT questions. Both true. Not a contradiction.
CONTROL_OK = """# Your hook
Your beat 1 does not receive the state the PS sets up. The PS pointed at the towel errand; beat 1
opens instead on Anna's fist and the courtyard beating.

# What is working
Beats 1 and 2 do the job the Opening stage needs from Talia's side — they put her in mechanical
endurance under routine injustice, the state the corpus calls for at entry."""


def find(text):
    txt, _ = llm.ask(SYSTEM, text, max_tokens=12000, retries=4, timeout=600)
    txt = (txt or '').strip()
    if txt.upper().startswith('NONE'):
        return []
    out = []
    for block in re.split(r'\nCONTRADICTION\b', '\n' + txt):
        if not block.strip():
            continue
        g = lambda k: (re.search(rf'{k}:\s*(.+)', block) or [None, ''])[1].strip()
        if g('QUESTION') or g('A'):
            out.append(dict(beat=g('BEAT'), question=g('QUESTION'), a=g('A'), b=g('B')))
    return out


def find_stable(text, runs=3):
    """Run the reader several times and keep the UNION — it samples, it does not decide.

    Measured 2026-09-07: the same brief, read six times, returned 0, 0, 0, 0, 1 and 1. And the
    two it did find were DIFFERENT contradictions, so the runs are not disagreeing about one
    borderline case — each pass sees part of the brief. A single run is therefore evidence of
    what is there, never evidence of what is not, and "no contradictions" from one run means
    almost nothing. This is the same discipline the failure step uses: repeat, then count.
    """
    from concurrent.futures import ThreadPoolExecutor
    seen = {}
    def go(_):
        try:
            return find(text)
        except Exception:
            return []
    with ThreadPoolExecutor(max_workers=min(runs, 4)) as ex:
        for got in ex.map(go, range(max(1, runs))):
            for c in got:
                k = (c.get('beat', '')[:12], (c.get('a') or '')[:60])
                if k in seen:
                    seen[k]['runs'] += 1
                else:
                    seen[k] = dict(c, runs=1)
    return list(seen.values())


def locate(statement, sections):
    """Which sections carry this statement. Matched on WORD RUNS, not on an exact substring.

    The reader quotes a brief in its own hand — it levels quote marks, inserts a bracketed
    gloss, trims a clause. Measured 2026-09-07: of two statements in one reported conflict, an
    exact-substring match found one and missed the other, so the repair loop rewrote half of
    what it needed to and reported "repairing" while repairing nothing. The count never fell.
    """
    import re as _re
    def norm(t):
        t = (t.replace('\u2019', "'").replace('\u2018', "'")
              .replace('\u201c', '"').replace('\u201d', '"')
              .replace('\u2014', '-').replace('\u2013', '-'))
        return _re.findall(r"[a-z0-9']+", t.lower())
    words = norm(statement)
    if len(words) < 5:
        return []
    normed = [' '.join(norm(sec)) for sec in sections]
    for size in (10, 7, 5):
        if len(words) < size:
            continue
        runs = [' '.join(words[i:i + size]) for i in range(0, len(words) - size + 1)]
        hits = [i for i, n in enumerate(normed) if any(r in n for r in runs)]
        if hits:
            return hits
    return []


def controls():
    bad = find(CONTROL_BAD)
    ok = find(CONTROL_OK)
    print(f'CONTROL 1  the pair that really contradicted -> {len(bad)} found   (must be 1 or more)')
    if bad:
        print(f'           it names the question as: {bad[0]["question"][:80]}')
    print(f'CONTROL 2  two answers to DIFFERENT questions -> {len(ok)} found   (must be 0)')
    return bool(bad) and not ok


def main():
    if not controls():
        sys.exit('\nCONTROLS FAILED — the instrument is wrong; its verdict would mean nothing.')
    code = sys.argv[1]
    brief = open(os.path.join(HERE, f'brief_{code}.md'), encoding='utf-8').read()
    found = find_stable(brief, runs=int(sys.argv[2]) if len(sys.argv) > 2 else 3)
    print(f'\n  {code}: {len(found)} contradiction(s) across repeated reads of the finished brief')
    for f in found:
        print(f'\n    beat {f["beat"]} — {f["question"]}   (seen in {f.get("runs", 1)} read(s))')
        print(f'      A: {f["a"][:180]}')
        print(f'      B: {f["b"][:180]}')
    sys.exit(1 if found else 0)


if __name__ == '__main__':
    main()
