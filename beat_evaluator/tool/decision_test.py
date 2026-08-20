#!/usr/bin/env python3
"""
Beat Evaluator — decision guard mutation test.

verify.py carries one guard per decision Abhi approved on 2026-08-20. THIS proves each
guard bites: it reverts each decision in a throwaway copy and confirms that decision's
check flips to FAIL.

Why it exists: an audit before close found only 4 of the 12 decisions were guarded at all
— the other 8 could have been reverted and the suite would still have reported green.
A guard that cannot fail is worse than no guard, because the green reads as proof.

    python3 beat_evaluator/tool/decision_test.py

Exit 0 = every guard bites. Exit 1 = at least one guards nothing.
SAFE: the live files are never written to; mutations happen in a temp tree.
"""
import os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KB   = os.path.join(ROOT, 'beat_evaluator/model/knowledge_base')
PR   = os.path.join(ROOT, 'beat_evaluator/tool/system_prompt.md')
VF   = os.path.join(ROOT, 'beat_evaluator/tool/verify.py')

# (decision, which file, the reconciled text, what reverting it would look like)
REVERTS = [
 (1,  'spec',   'SIX PARTS, in this order',               'The four parts (replacing the previous six):'),
 (2,  'spec',   'PUBLISHED in §2A',                      'INTERNAL, derived not published'),
 (3,  'spec',   'the fix number only, never a sentence', 'Column 4 (Problem) = a short label only'),
 (4,  'spec',   'own **Open questions** column',         'annotation\ninside the Listener state column'),
 (5,  'prompt', 'never printed to the writer',           'printed last, the writer may ignore it'),
 (6,  'prompt', 'decided by registers 1 and 2 only',     'requires all three registers clean'),
 (7,  'spec',   'never blocks a Q1 `PASS`',              'and both are reported together'),
 (8,  'spec',   'never an assembled range',              'cite count and CPI band'),
 (9,  'spec',   'never a length test',                   'at most one short quoted fragment'),
 (10, 'spec',   'name one on every failing arc',         'always name one (resolves R4).'),
 (11, 'spec',   'Read the irony frame',                  '- **Dread irony:** listener knows something threatening'),
 (12, 'spec',   'Merge point detection — NONE HERE',     'The tool auto-detects which one the writer is building toward'),
 (13, 'spec',   'stored `FIX SCOPE` is authoritative',   'Fix scope counts **the beats the writer must CHANGE**'),
 (14, 'spec',   'THE PS HAS A NAMED HOME',               'The PS needs no section of its own'),
 (15, 'spec',   'Removal and relocation are changes',    'Only rewritten beats count'),
 (16, 'spec',   'THE UNIT TEST',                         'The fix targets 1–3 specific beats.'),
 (17, 'spec',   '4F. Corpus field routing',              'Deleted on purpose: the stage grid'),
 (18, 'spec',   'The open question',                     'Rows are **Talia** and **The reader**.'),
]

tmp = tempfile.mkdtemp(prefix='be_decision_')
try:
    os.makedirs(os.path.join(tmp, 'beat_evaluator/model'))
    os.makedirs(os.path.join(tmp, 'beat_evaluator/tool'))
    shutil.copytree(KB, os.path.join(tmp, 'beat_evaluator/model/knowledge_base'))
    shutil.copy(VF, os.path.join(tmp, 'beat_evaluator/tool/verify.py'))
    tv = os.path.join(tmp, 'beat_evaluator/tool/verify.py')
    tp = os.path.join(tmp, 'beat_evaluator/tool/system_prompt.md')
    ts = os.path.join(tmp, 'beat_evaluator/model/knowledge_base/tool_spec.md')
    P0, S0 = open(PR).read(), open(ts).read()

    print('\n' + '=' * 78)
    print('DECISION GUARD TEST — revert each decision, its guard must FAIL'.center(78))
    print('=' * 78 + '\n')
    toothless = []
    for n, where, new, old in REVERTS:
        base = P0 if where == 'prompt' else S0
        if new not in base:
            print(f'  n/a    decision {n:>2}  anchor absent from {where} — guard already failing')
            toothless.append(n); continue
        open(tp, 'w').write(P0.replace(new, old) if where == 'prompt' else P0)
        open(ts, 'w').write(S0.replace(new, old) if where == 'spec' else S0)
        out = subprocess.run([sys.executable, tv], capture_output=True, text=True,
                             cwd=os.path.join(tmp, 'beat_evaluator/tool')).stdout
        fired = any(l.strip().startswith('FAIL') and f'decision {n:>2}:' in l for l in out.split('\n'))
        print(f'  {"bites " if fired else "NONE  "}decision {n:>2}  ({where})'
              f'{"" if fired else "  <-- guards nothing"}')
        if not fired:
            toothless.append(n)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print('-' * 78)
print(f'  {len(REVERTS) - len(toothless)}/{len(REVERTS)} decision guards bite'
      + (f' — TOOTHLESS: {toothless}' if toothless else ''))
print('=' * 78 + '\n')
sys.exit(1 if toothless else 0)
