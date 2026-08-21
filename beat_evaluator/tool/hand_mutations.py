#!/usr/bin/env python3
"""
Hand-authored mutation tests for guards that `mutation_test.py` cannot derive.

`mutation_test.py` derives mutations from literal prompt strings. A guard that checks a REGEX,
a per-file property, or a section-anchored property is correctly reported there as un-derivable —
which means it is unverified until it is mutated HERE. Added 2026-08-21 for the four Step 1 guards.

Each mutation edits a real file, runs verify.py, reads the ONE guard it targets, then restores the
file and asserts it is byte-identical. Mutations replace ALL occurrences of the needle on purpose:
a single-occurrence mutation cannot tell a weak guard from a bad mutation, and that ambiguity hid
a real blind spot for one round on 2026-08-21.

    python3 beat_evaluator/tool/hand_mutations.py

Every line must read KILLED. A SURVIVED line is a guard with no teeth — fix the guard, not this file.
"""
import io, os, re, shutil, subprocess, sys, tempfile
ROOT = '/Users/abhiwadhwa/Documents/TAB-Project'
PROMPT = os.path.join(ROOT, 'beat_evaluator/tool/system_prompt.md')
SPEC   = os.path.join(ROOT, 'beat_evaluator/model/knowledge_base/tool_spec.md')
VER    = os.path.join(ROOT, 'beat_evaluator/tool/verify.py')

def status_of(name):
    out = subprocess.run([sys.executable, VER], capture_output=True, text=True, cwd=ROOT).stdout
    for line in out.split('\n'):
        if name in line:
            return 'FAIL' if line.strip().startswith('FAIL') else 'PASS'
    return 'MISSING'

# (label, file, kind, needle, replacement, guard, expect)
MUTS = [
  ('insert retired rule into prompt', PROMPT, 'insert_after',
   '### R3 — Establish required states',
   '### R3 — Establish required states\n\nIn outline: listener exit states are base-level.',
   'no base-level exit state is asserted on either channel', 'FAIL'),

  ('insert retired rule into spec', SPEC, 'insert_after',
   '# TAB Beat Evaluator — TOOL SPECIFICATION',
   '# TAB Beat Evaluator — TOOL SPECIFICATION\n\nCHARACTER exit states are base-level.',
   'no base-level exit state is asserted on either channel', 'FAIL'),

  ('delete branch clause from prompt', PROMPT, 'sub',
   'not the first branch on the page', 'from wherever it appears',
   'merge listener branch rule survives, with its trap named', 'FAIL'),

  ('delete branch clause from spec', SPEC, 'sub',
   'never the first branch on the page', 'from wherever it appears',
   'merge listener branch rule survives, with its trap named', 'FAIL'),

  ('drop LISTENER channel from prompt routing', PROMPT, 'sub',
   '`LISTENER ARC` Exit', 'the listener requirement',
   'both intermediate gates route to the identified template', 'FAIL'),

  ('drop "both channels per-template" from spec', SPEC, 'sub',
   'BOTH channels PER-TEMPLATE', 'the character channel per-template',
   'both intermediate gates route to the identified template', 'FAIL'),

  ('scope NOT ASSESSABLE back to two gates (prompt)', PROMPT, 'sub',
   'four *intermediate*', 'two *intermediate*',
   'NOT ASSESSABLE covers both channels at the two intermediate boundaries', 'FAIL'),

  # ---- Step 2, 2026-08-21: the upstream gates ----
  ('reinstate a grid destination in prompt', PROMPT, 'sub',
   'Opening / Midpoint blocks — quoted requirement, character channel', '§2A grid',
   'no boundary verdict is routed to a grid', 'FAIL'),

  ('reinstate a grid destination in spec', SPEC, 'sub',
   'the quoted requirement on the listener channel', '§2A grid',
   'no boundary verdict is routed to a grid', 'FAIL'),

  ('drop the four-part gate form from spec', SPEC, 'sub',
   'requirement (quoted, field named) · delivered · verdict · deciding beat',
   'a pass/fail per channel',
   'all three boundaries share one gate shape', 'FAIL'),

  ('drop the four-part gate form from prompt', PROMPT, 'sub',
   'requirement (quoted, field named) · delivered · verdict · deciding beat',
   'a pass/fail per channel',
   'all three boundaries share one gate shape', 'FAIL'),

  ('unroute the template exit cells in spec', SPEC, 'sub',
   'Opening Exit / Midpoint Exit blocks', 'the diagnosis',
   'template exit cells route to a boundary block on each channel', 'FAIL'),

  ('unroute the template exit cells in prompt', PROMPT, 'sub',
   'Opening / Midpoint blocks', 'the diagnosis',
   'template exit cells route to a boundary block on each channel', 'FAIL'),

  ('remove deciding beat from prompt', PROMPT, 'sub',
   'deciding beat', 'a verdict',
   'a boundary verdict is invalid without its deciding beat', 'FAIL'),

  ('remove the not-a-verdict rule from spec', SPEC, 'sub',
   'not a verdict', 'still usable',
   'a boundary verdict is invalid without its deciding beat', 'FAIL'),

  ('revert the gate count in prompt', PROMPT, 'sub',
   'Fourteen gates, not eight.', 'Eight gates.',
   'the gate count is stated, not implied', 'FAIL'),

  ('revert the gate count in spec', SPEC, 'sub',
   '**Fourteen gates, not eight.**', '**Eight gates.**',
   'the gate count is stated, not implied', 'FAIL'),
]

base = {f: io.open(f, encoding='utf-8').read() for f in (PROMPT, SPEC)}
print('baseline:')
for g in dict.fromkeys(m[5] for m in MUTS):
    print(f'  {status_of(g):8s} {g}')
print()
fails = 0
for label, f, kind, needle, repl, guard, expect in MUTS:
    orig = base[f]
    if needle not in orig:
        print(f'  SKIP  {label} — needle absent'); fails += 1; continue
    mutated = orig.replace(needle, repl)  # ALL occurrences — a single-occurrence mutation cannot tell a weak guard from a bad mutation
    io.open(f, 'w', encoding='utf-8').write(mutated)
    got = status_of(guard)
    io.open(f, 'w', encoding='utf-8').write(orig)
    ok = (got == expect)
    fails += 0 if ok else 1
    print(f'  {"KILLED " if ok else "SURVIVED"}  {label:48s} -> guard {got} (want {expect})')
print()
# restore-integrity check
for f in (PROMPT, SPEC):
    assert io.open(f, encoding='utf-8').read() == base[f], f'RESTORE FAILED: {f}'
print('all files restored byte-identical')
print('RESULT:', 'all mutations killed' if fails == 0 else f'{fails} problem(s)')
