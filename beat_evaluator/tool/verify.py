#!/usr/bin/env python3
"""
Beat Evaluator — verification harness.

Run this INSTEAD of trusting any claim about the tool's completeness.
Every check reads the source files directly. Nothing is hard-coded from memory.

    python3 beat_evaluator/tool/verify.py

Exit 0 = all checks pass. Exit 1 = at least one failed.
"""
import os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KB   = os.path.join(ROOT, 'beat_evaluator', 'model', 'knowledge_base')
PROMPT_PATH = os.path.join(ROOT, 'beat_evaluator', 'tool', 'system_prompt.md')

results = []
def check(name, ok, detail=''):
    results.append((name, ok, detail))

P = open(PROMPT_PATH).read()
kb_files = sorted(f for f in os.listdir(KB) if f.endswith('.md'))

# ---------------------------------------------------------------- 1. FILE SET
EXPECTED = 15
check('KB file count', len(kb_files) == EXPECTED,
      f'{len(kb_files)} files (expected {EXPECTED})')

for required in ['base_verbatim_extracts.md', 'ps_q1_mapping.md']:
    check(f'critical file present: {required}', required in kb_files,
          'MISSING — was outside the upload set historically')

# prompt must declare the right count and list every file
m = re.search(r'You have (\d+) files in your knowledge base', P)
check('prompt declares correct file count', bool(m) and int(m.group(1)) == len(kb_files),
      f'prompt says {m.group(1) if m else "?"}, folder has {len(kb_files)}')

unlisted = [f for f in kb_files if f not in P]
check('every KB file named in prompt', not unlisted, f'unlisted: {unlisted}')

# ------------------------------------------------------- 2. FIELD COVERAGE
# Fields are enumerated FROM THE FILES, never from a hand-written list.
fields = collections.Counter()
for fn in kb_files:
    for line in open(os.path.join(KB, fn)):
        m = (re.match(r'^\*\*([A-Z][A-Z0-9 &/\'\-\+]{5,45})[:\*]', line) or
             re.match(r'^#{3,5} (?:[0-9]+\. )?([A-Z][A-Z0-9 &/\'\-\+]{5,45})\s*$', line))
        if m:
            f = m.group(1).strip().rstrip('*').strip()
            fields[f] += 1

significant = [(f, c) for f, c in fields.items() if c >= 3]
unbound = [(f, c) for f, c in significant if f not in P]
check('every significant KB field named in prompt', not unbound,
      f'{len(significant)-len(unbound)}/{len(significant)} bound' +
      (f' — UNBOUND: {[f for f,_ in unbound]}' if unbound else ''))

# ------------------------------------------------- 3. STRUCTURAL INVARIANTS
invariants = {
    'THE TWO ORDERS':                     'internal vs published order separation',
    'STATE-ONCE RULE':                    'no finding restated across sections',
    'Fix scope counts the beats the writer must CHANGE': 'fix scope definition',
    'EXEMPLAR RULE':                      'exemplar shape rule',
    'Hard gate. Stop.':                   'R1 merge confirmation gate',
    'REVISED SKELETON':                   'rebuilt-arc block',
    'CONFIDENCE RULE':                    'one confidence label per pattern',
    'THE EXTRACTION WORKSHEET':           'accountable slot list',
    'THE SIX PRECEDENCE RULES':           'contradiction resolution',
}
for k, why in invariants.items():
    check(f'invariant: {why}', k in P, f'missing marker: {k!r}')

n_rules = len(re.findall(r'^\*\*Rule [1-6] —', P, re.M))
check('all six precedence rules present', n_rules >= 6, f'found {n_rules}')

slots = len(re.findall(r'^\| \d+ \| ', P, re.M))
check('worksheet has slots', slots >= 20, f'{slots} slots')

# single merge detection only
check('exactly one merge detection point',
      P.count('Detected merge point') == 1,
      f'{P.count("Detected merge point")} occurrences (duplicate = non-reproducible)')

# ------------------------------------------------- 4. KNOWN-DEFECT REGRESSIONS
# Each was a real fabrication. Patterns are DELIBERATELY NARROW: a check that
# cries wolf gets ignored, which is as bad as no check. Calibration notes below
# record why each pattern is scoped the way it is.

def scan(pattern, files, skip_flagged=True):
    """Return hits, skipping lines that are dated corrections or sit under a
    flagged warning block (a flagged fabrication is handled, not a regression)."""
    hits = []
    for fn in files:
        path = os.path.join(KB, fn)
        lines = open(path).read().split('\n')
        flagged_until = -1
        for i, line in enumerate(lines):
            if 'TEXT VERIFICATION FAILURE' in line or 'Do not quote' in line:
                flagged_until = i + 25          # warning block covers what follows
            if re.search(pattern, line):
                if skip_flagged and (i <= flagged_until or
                        re.search(r'previously|[Cc]orrected 20|Re-grounded|does not appear', line)):
                    continue
                hits.append(f'{fn}:{i+1}')
    return hits

fitp_files = [f for f in kb_files if f.startswith('fitp_')]
rof_files  = [f for f in kb_files if f.startswith('rof_')]

# S1-J: Damon claimed present at the FITP merge entry. Scoped to FITP files AND
# to the entry scene, because "in Damon's presence" is legitimate prose elsewhere
# (e.g. a ROF template describing the suite encounter, which he is in).
hits = scan(r"(Edward|cruelty|beating)[^.]{0,80}(in Damon's presence|Damon's witness)"
            r"|(in Damon's presence|Damon's witness)[^.]{0,80}(Edward|cruelty|beating)", fitp_files)
check('no regression: Damon present at FITP merge entry (S1-J)', not hits, f'at {hits}')

# S1-A: ROF-E recognition. The ROF base says 'Mate.'; the FITP-G base says "Mine,"
# — so this check MUST be scoped to ROF files, or it flags correct FITP quotes.
hits = scan(r'"Mine"|\bMine\b(?=[^\n]{0,60}(ROF-E|suite encounter|recognition))', rof_files)
check('no regression: ROF-E misquoted as "Mine" (base says "Mate")', not hits, f'at {hits}')

# S1-B: fabricated FITP hospital opening. Accepted only while under its warning block.
hits = scan(r'next conscious memory|After four endless days', kb_files)
check('no regression: fabricated FITP hospital text unflagged', not hits, f'unflagged at {hits}')

# comfort_irony is disproven on ROF and must carry the banner wherever it appears there.
for fn in rof_files:
    txt = open(os.path.join(KB, fn)).read()
    if 'comfort_irony' in txt:
        check(f'comfort_irony disproven-banner in {fn}', 'DISPROVEN' in txt,
              'appears without DISPROVEN banner — could produce a ROF verdict')

# Base quotes must be sourced from the ground-truth file.
check('prompt names base_verbatim_extracts as sole base-quote source',
      'base_verbatim_extracts.md' in P and 'only permitted source' in P.lower(),
      'Rule 1 missing or unenforced')

# ------------------------------------------------------------------ REPORT
w = max(len(n) for n, _, _ in results)
passed = sum(1 for _, ok, _ in results if ok)
print('\n' + '=' * 78)
print('BEAT EVALUATOR — VERIFICATION'.center(78))
print('=' * 78)
for name, ok, detail in results:
    shown = detail if not ok else (detail if detail and not detail.startswith(('MISSING','appears','at [','unflagged at [','missing')) else '')
    print(f'  {"PASS" if ok else "FAIL"}  {name:<{w}}  {shown}')
print('-' * 78)
print(f'  {passed}/{len(results)} checks passed')
print('=' * 78 + '\n')
sys.exit(0 if passed == len(results) else 1)
