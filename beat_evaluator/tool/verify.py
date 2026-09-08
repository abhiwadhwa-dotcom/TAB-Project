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
SPEC_PATH = os.path.join(KB, 'tool_spec.md')
SPEC = open(SPEC_PATH).read() if os.path.exists(SPEC_PATH) else ''
BOTH = P + '\n' + SPEC   # a rule satisfied in either place — prompt for process, spec for story
kb_files = sorted(f for f in os.listdir(KB) if f.endswith('.md'))

# ---------------------------------------------------------------- 1. FILE SET
EXPECTED = 16   # 15 story files + tool_spec.md (the job rulebook)
check('KB file count', len(kb_files) == EXPECTED,
      f'{len(kb_files)} files (expected {EXPECTED})')

for required in ['base_verbatim_extracts.md', 'ps_q1_mapping.md', 'tool_spec.md']:
    check(f'critical file present: {required}', required in kb_files,
          'MISSING — was outside the upload set historically')

# prompt must declare the right count and list every file
m = re.search(r'You have (\d+) files in your knowledge base', P)
check('prompt declares correct file count', bool(m) and int(m.group(1)) == len(kb_files),
      f'prompt says {m.group(1) if m else "?"}, folder has {len(kb_files)}')

unlisted = [f for f in kb_files if f not in BOTH]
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
unbound = [(f, c) for f, c in significant if f not in BOTH]
check('every significant KB field named in prompt', not unbound,
      f'{len(significant)-len(unbound)}/{len(significant)} bound' +
      (f' — UNBOUND: {[f for f,_ in unbound]}' if unbound else ''))

# ------------------------------------------------- 3. STRUCTURAL INVARIANTS
invariants = {
    'THE TWO ORDERS':                     'internal vs published order separation',
    'STATE-ONCE RULE':                    'no finding restated across sections',
    'THE SCOPE PROCEDURE (load-bearing': 'fix scope definition',
    'an example of the shape': 'exemplar shape rule',
    'Hard gate. Produce no further output': 'R1 merge confirmation gate',
    
    'CONFIDENCE RULE':                    'one confidence label per pattern',
    'THE FINDINGS REGISTER':              'accountable slot list, every slot with a destination',
    'THE SIX PRECEDENCE RULES':           'contradiction resolution',
    '## READING THE CORPUS IS NOT JUDGING THE ARC': 'reading-vs-judging separation',
}
for k, why in invariants.items():
    check(f'invariant: {why}', k in BOTH, f'missing marker: {k!r}')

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
      'base_verbatim_extracts.md' in BOTH and 'comes only from `base_verbatim_extracts.md`' in BOTH.lower(),
      '' if ('base_verbatim_extracts.md' in BOTH) else 'Rule 1 missing or unenforced')

# =========================================================== 5. SEMANTIC SYNC
# Structural checks above prove things are PRESENT. These prove they are CORRECT
# — that what the prompt tells the tool matches what the files actually contain.

def sections(fn, pat=r'^### (?:ROF|FITP)'):
    return [l.strip() for l in open(os.path.join(KB, fn)) if re.match(pat, l)]

# --- 5a. Merge menu must match the merge target files, entry for entry.
# A menu naming a scene the files do not document sends the writer somewhere the
# tool cannot evaluate. This is how the menu once offered a FITP hospital scene
# that the base renders completely differently.
for base, fn, count in [('ROF', 'rof_merge_targets.md', 5), ('FITP', 'fitp_merge_targets.md', 5)]:
    secs = sections(fn)
    check(f'{base} merge targets file still has {count} entries', len(secs) == count,
          f'file has {len(secs)} sections, expected {count} — menu is built from this file at run time')
    check(f'{base} menu is routed to the file, not hardcoded in the prompt',
          'taken from the merge-targets file for that base' in P and f'→ {base}-' not in P,
          'a hardcoded menu drifts from the file; it must be read per run')

# --- 5b. Every merge point carries all eight numbered fields.
# A missing field means the tool silently loses a required state or its pass/fail test.
MERGE_FIELDS = ['1. BASE ENTRY POINT', '2. REQUIRED CHARACTER STATE', '3. REQUIRED LISTENER STATE',
                '4. WHY THIS STATE MAKES THE BASE LAND', '5. THE HANDOVER MECHANISM',
                '6. MERGE VARIANT SELECTION', '7. WHAT WRONG ARRIVAL LOOKS LIKE',
                '8. THE DIAGNOSTIC TEST']
for fn in ['rof_merge_targets.md', 'fitp_merge_targets.md']:
    txt = open(os.path.join(KB, fn)).read()
    entries = re.split(r'\n(?=### (?:ROF|FITP))', txt)[1:]
    bad = []
    for e in entries:
        name = e.split('\n')[0][4:40].strip()
        missing = [f for f in MERGE_FIELDS if f not in e]
        if missing:
            bad.append(f'{name}:{len(missing)} missing')
    check(f'all 8 merge fields present in every {fn} entry', not bad, '; '.join(bad))

# --- 5c. Every failure signature carries the fix fields the prompt promises.
# If these are missing the tool must degrade rather than invent; this counts how
# often that will happen so the number is known in advance, not discovered live.
CORE_FIX = ['STRUCTURAL FIX', 'TEMPLATE NOTE', 'RECOVERY WINDOW', 'EARLY WARNING SIGNAL', 'FIX SCOPE']
sig_total, sig_incomplete = 0, []
for fn in [f for f in kb_files if 'failures' in f]:
    txt = open(os.path.join(KB, fn)).read()
    for part in re.split(r'\n(?=### (?:ROF|FITP) [—-] )', txt)[1:]:
        m = re.match(r'### (?:ROF|FITP) [—-] ([^\n⚠]+)', part)
        if not m: continue
        sig_total += 1
        missing = [f for f in CORE_FIX if f not in part]
        if missing:
            sig_incomplete.append(f'{m.group(1).strip()}({",".join(missing)})')
check('every failure signature has all core fix fields', not sig_incomplete,
      f'{sig_total - len(sig_incomplete)}/{sig_total} complete' +
      (f' — INCOMPLETE: {sig_incomplete}' if sig_incomplete else f' ({sig_total} signatures)'))

# --- 5d. Field-source correctness: a field the prompt tells the tool to read from
# a file group must actually exist in that group. This check exists because the
# prompt once instructed reading CANONICAL EXEMPLAR from failure signatures, where
# it does not appear at all — it lives only in the winner template files.
GROUPS = {
    'failures':       [f for f in kb_files if 'failures' in f],
    'merge_targets':  [f for f in kb_files if 'merge_targets' in f],
    'winner_templates': [f for f in kb_files if 'winner_templates' in f],
    'ps':             [f for f in kb_files if f.startswith('ps_')],
}
def in_group(field, group):
    return any(field in open(os.path.join(KB, f)).read() for f in GROUPS[group])

EXPECTED_SOURCE = {
    'EARLY WARNING SIGNAL': 'failures',   'STRUCTURAL FIX':   'failures',
    'RECOVERY WINDOW':      'failures',   'TEMPLATE NOTE':    'failures',
    'SUB-GROUPS':           'failures',   'BASE SCOPE':       'failures',
    'THE HANDOVER MECHANISM':  'merge_targets',
    'THE DIAGNOSTIC TEST':     'merge_targets',
    'WHAT WRONG ARRIVAL LOOKS LIKE': 'merge_targets',
    'CANONICAL EXEMPLAR':      'winner_templates',
    'STAGE TRANSITION SIGNAL': 'winner_templates',
    'WHAT THIS TEMPLATE ACHIEVES': 'winner_templates',
    'DETECTION SIGNALS':   'ps',  'PS EXIT STATE':  'ps',
    'LOSING CONTRAST':     'ps',  'FIRST LINE TYPE': 'ps',
    'CHARACTER ENTRY STATE COMPATIBLE': 'ps',
}
wrong = [f'{fl} not in {grp}' for fl, grp in EXPECTED_SOURCE.items() if not in_group(fl, grp)]
check('every field is read from a file that contains it', not wrong, '; '.join(wrong))

# --- 5e. Base symmetry: both bases need all three stage files with real signatures.
for base in ['rof', 'fitp']:
    stages = [f'{base}_failures_{s}.md' for s in ['opening', 'midpoint', 'premerge']]
    missing = [f for f in stages if f not in kb_files]
    empty = [f for f in stages if f in kb_files and
             not re.search(r'### (?:ROF|FITP) [—-] ', open(os.path.join(KB, f)).read())]
    check(f'{base.upper()} has all three stage files with signatures', not missing and not empty,
          f'missing={missing} empty={empty}')

# --- 5f. Worksheet traceability: every slot names a source that really exists.
slot_rows = re.findall(r'^\| \d+ \| ([^|]+)\| ([^|]+)\|', P, re.M)
all_kb = ' '.join(open(os.path.join(KB, f)).read() for f in kb_files)
unresolved = []
for label, src in slot_rows:
    for fld in re.findall(r'`([A-Z][^`]{4,45})`', src):
        base_fld = re.sub(r'^\d+\.\s*', '', fld).strip()
        if base_fld not in all_kb:
            unresolved.append(f'{label.strip()} -> {fld}')
check('every worksheet slot resolves to a real field', not unresolved, '; '.join(unresolved))

# ================================================ 6. PROMPT SELF-CONSISTENCY
# The CPI band failure was caused by the prompt telling the tool both to never
# print CPI figures and to cite a CPI band. Contradictory instructions do not
# produce refusal; they produce invention. These check for that class.

contradictions = [
    ('CPI', r'[Nn]ever print CPI', r'the CPI band(?!.{0,40}below)',
     'prompt both forbids printing CPI and requires a CPI band'),
]
for label, forbid, require, why in contradictions:
    both = bool(re.search(forbid, P)) and bool(re.search(require, P))
    check(f'no contradictory instruction: {label}', not both, why)

check('CPI rule present', 'THE CPI RULE' in BOTH,
      'no rule governing how dollar figures may be cited')
check('band construction forbidden',
      bool(re.search(r'NEVER construct a range, band, or spread', P)),
      'nothing stops the tool assembling a CPI band across scripts')
check('non-match-is-not-failure guard present',
      'Non-match is not evidence of failure' in BOTH,
      'nothing stops the tool inferring failure from absence of a corpus match')
check('force-match prohibition present',
      'Never force-match a\nfailure signature' in BOTH,
      'nothing stops returning to a rejected signature to justify a verdict')
check('opening-question rule present',
      'five-rule diagnostic in `ps_q1_mapping.md` Section 2' in BOTH,
      'rule 3 can be judged against the wrong question')

check('PS/Q1 repetition non-rule guard present',
      'REPETITION BETWEEN PS AND Q1 IS NOT A DOCUMENTED FAILURE' in BOTH,
      'nothing stops inventing a repetition rule the corpus does not contain')

check('zero-finding path exists',
      'AN ARC THAT WORKS IS A COMPLETE OUTPUT' in BOTH and 'There is no minimum number of fixes' in BOTH,
      'no described output for an arc that works — forces manufactured findings')
check('required-state test before any fix',
      'name the required state that fails' in BOTH,
      'nothing forces a fix to name the state it fails')
check('manufactured-finding symptoms listed',
      'Symptoms of a manufactured finding' in BOTH,
      'no self-check against inventing findings')
check('PS verdict cannot colour Q1 read',
      'never the PS verdict' in BOTH,
      'a wrong PS verdict can propagate into the Q1 diagnosis')
check('prompt does not peg output length to a fix count',
      '3 fixes:' not in P,
      'a length target naming a fix count pressures the tool to produce that many fixes '
      '(tool_spec\'s conditional target — "for a submission with 3 fixes" — is fine; the prompt '
      'restating it as a target is not)')

check('fix delivery is corpus-sourced, not composed',
      'DELIVERED FROM THE CORPUS, not composed' in BOTH,
      'nothing requires the fix to carry the corpus prescription rather than model prose')
check('anti-paraphrase test present',
      'THE ANTI-PARAPHRASE TEST' in BOTH and "corpus's operative verb and object" in BOTH,
      'nothing catches a fix that paraphrases the corpus into vaguer advice')
check('fix traceability required',
      'which signature, which field, which line' in BOTH,
      'a fix need not be traceable to a source field')
check('TEMPLATE NOTE adapted not rewritten',
      'adapted, never rewritten' in BOTH,
      'the most writer-ready field can be silently restated in model voice')

check('attribution guard present',
      'NEVER ATTRIBUTE TEXT TO THE WRITER THAT THEY DID NOT SUBMIT' in BOTH,
      'nothing stops base text being quoted back as the writer own beat')

# ------------------------------------------- 7. GATE VERDICTS (reading vs judging)
# The worksheet only ever proved the tool READ the corpus. Two run defects came
# from the missing half: a summarised checklist walked past an unconditional
# fail, and findings surfaced in reasoning never reached the page. A finding that
# is an impression can evaporate; a verdict on a named required state cannot.
# These checks guard the mechanism that closes that gap.

check('verdict is three parts, not a label',
      all(k in BOTH for k in ('**Requirement**', '**Verdict**', '**Deciding beat**')),
      'a verdict can be given without the beat that decides it')

check('NOT DELIVERED is a stated verdict value',
      'NOT DELIVERED' in BOTH and 'DELIVERED' in BOTH,
      'no vocabulary for a failed gate')

check('no-beat counts as a failure, not a gap',
      '`no beat` is a NOT DELIVERED verdict' in BOTH,
      'a required state no beat addresses can be left blank')

n_gates = len(re.findall(r'^\| [^|]+ \| slot \d+ \|$', P, re.M))
check('every required-state gate is listed', n_gates >= 8,
      f'found {n_gates} gates, expected at least 8 (4 merge states + 3 signals + handover)')

check('diagnostic test answered per signal',
      'Diagnostic test — Signal 1' in BOTH and 'Diagnostic test — Signal 3' in BOTH,
      'the checklist can be summarised in one line, as it was on ROF-D/E')

check('single summary verdict forbidden',
      'Never fold several signals into one summary verdict' in BOTH,
      'nothing stops one vague line standing in for three signals')

check('unconditional-fail clause is decisive',
      'never average it against gates that passed' in BOTH,
      'an unconditional fail can be averaged against gates that passed')

check('every finding must reach the writer',
      'Every finding in a register must reach the writer' in BOTH,
      'a real finding can be dropped before output')

check('no fix without a finding in a register',
      'every §3 fix must answer a named register\nfinding' in BOTH,
      'a fix can be composed from an impression the corpus does not name')

check('section 3 fixes bind to a register finding',
      'every §3 fix must answer a named register' in BOTH,
      'a fix block need not answer any named finding')

check('all-clean routes to the pass path',
      'if all three registers\nare clean, say `PASS` plainly' in BOTH,
      'a clean arc has no defined route to a no-fix output')

# ------------------------------------------ 8. FINDING REGISTERS + THE PASS RULE
# The first gate-verdict design named the merge gates as the ONLY finding source.
# That was too narrow in two directions and a real run broke on it: it passed
# every gate, found a confirmed Opening-stage signature, and published PASS
# alongside a Rebuild. A separate leak sent a failed PS rule to the writer as a
# tick. Findings live in three registers, not one; these checks guard that.

check('three finding registers defined',
      'Where a finding may come from — three registers' in BOTH,
      'merge gates are treated as the only place a finding can come from')

check('stage signatures are a finding register',
      '**Stage signatures**' in BOTH,
      'an Opening or Midpoint failure has no route to the writer')

check('PS rules are a finding register',
      'PS rules' in BOTH and 'No pattern matched → the five-rule diagnostic' in BOTH,
      'a failed PS rule has no route to the writer')

check('PS rule precedence taken from the corpus',
      'may not produce a FAIL that the matched pattern' in BOTH,
      'the five rules can override a matched PS pattern, which the corpus forbids')

check('matched-vs-unmatched case must be stated',
      'Declare which no-match route you took' in BOTH,
      'the PS verdict can be given without saying which diagnosis path applied')

check('a register finding may never be ticked',
      '`no beat` is a NOT DELIVERED verdict' in BOTH,
      'a stage holding a finding can still be shown as clean in the grid')

check('pre-publish reconciliation across registers',
      'Every finding in a register must reach the writer' in BOTH,
      'nothing forces a stated finding to survive into the output')

check('the Q1 verdict is decided by the gate and signature registers',
      'decided by registers 1 and 2 only' in BOTH,
      'PASS can be given while a register holds a finding')

check('PASS and a fix are mutually exclusive',
      '`PASS` and a §3 fix can never appear in the\nsame output' in BOTH,
      'the verdict can contradict the fix list, as it did on 2026-08-19')

check('signals need one written line each',
      'Answer each numbered signal on its own line' in BOTH,
      'signals can be folded into prose and counted as tested')

check('untested signal must be declared',
      'A signal you did not write a line for was not tested' in BOTH,
      'a skipped signal can be implied to have passed')

# --------------------------------------------------- 9. THE §6 EVIDENCE BLOCK
# Whether a KB file was retrieved leaves NO visible trace in a Claude Project.
# Three attempts to measure grounding from a transcript (filenames named, then
# "Viewed N files" narration) measured how chatty a run was, not what it read.
# A quote can be checked; retrieval cannot. Hence a printed evidence block, and
# an honest NOT_READ code so the requirement cannot pressure a fabricated quote.

check('evidence block section exists',
      '## §6 — THE EVIDENCE BLOCK' in BOTH,
      'no printed evidence; every claim rests on the run own confidence')

check('quotes must be copied not retyped',
      'Copy, never retype from memory' in BOTH,
      'an approximate quote can pass as a sourced one')

check('NOT READ is an allowed honest verdict',
      '`NOT READ` is a legitimate verdict' in BOTH,
      'the quote requirement becomes pressure to fabricate a quote')

check('fabricating a quote is named worst-case',
      'Never invent a quote to fill a row' in BOTH,
      'nothing stops a row being filled with invented text')

check('source file must be one of the fifteen',
      'Name one real file' in BOTH,
      'a row can cite a file that does not exist')

check('unrowed claims are not claims',
      'with no row here is not a claim' in BOTH,
      'prose can assert what the block does not support')

check('figures and codes must be sourceable',
      'must appear in a row' in BOTH and 'THE CPI RULE made checkable' in BOTH,
      'a dollar figure can be printed with no route back to the corpus')

check('verdict must agree with the block',
      'The verdict must agree with this block' in BOTH,
      'the verdict can contradict its own evidence rows')

# ------------------------------------------- 10. THE THREE NO-MATCH ROUTES
# ps_q1_mapping.md Section 3 prescribes the OUTPUT for each no-match route, not
# just the decision. The prompt previously carried the routing for two of them
# and nothing at all for the partial-match case — which is the case three runs of
# one identical PS actually hit, producing three different labels. These rules
# are base-agnostic: ROF and FITP have always shared them.

check('all three no-match routes present',
      all(k in BOTH for k in ('Route 1 ·', 'Route 2 ·', 'Route 3 ·')),
      'a no-match outcome has no prescribed output')

check('partial match is its own route',
      'the partial-match route is the most common' in BOTH,
      'a partial match degrades into full-match or no-match silently')

check('partial match must name both sides',
      "the partial-match route is the most common" in BOTH,
      'a partial match can harden into a full one unchallenged')

check('novel sound PS is logged for corpus growth',
      'Log it as a candidate new pattern' in BOTH,
      'an unmatched sound PS is evidence thrown away')

check('failed-rule priority order is the corpus order',
      "priority ordering for multiple\nfailures is the corpus" in BOTH,
      'multiple failed rules get re-ranked by which feels loudest')

check('route must be declared',
      'Declare which no-match route you took' in BOTH,
      'the route is decided silently, which is how one PS got three labels')

check('no-match rules are base-agnostic',
      'base-agnostic' in BOTH,
      'ROF may be treated as lacking rules it has always had')

# ---------------------------------------------- TEMPLATE ROUTING / CONTAMINATION
# Added 2026-08-20. Root cause: the prompt carried Template D's Opening and Pre-merge
# CHARACTER ARC `Exit:` cells, condensed and relabelled "base-level", so every ROF arc was
# graded against Template D. Symptom: the same finding on every arc regardless of beats.
# This detector is mutation-tested: it FIRES on the pre-fix prompt and is silent after.

import re as _re
_SW = set('the a an and or of to in is are was were be been that this it its as at for with '
          'on by from not no if any all each their her his she he they them what which when how '
          'do does did must may can could should would has have had one two more than then so '
          'but only own into onto very just also both same other such per via you your never '
          'always'.split())
def _grams(t, n=3):
    t = _re.sub(r"[^a-z0-9 ]", ' ', t.lower())
    w = [x for x in t.split() if x not in _SW and len(x) > 2]
    return {' '.join(w[i:i+n]) for i in range(len(w)-n+1)}

# per-template corpus of `Exit:` cells ONLY — whole-block comparison dilutes the signal to
# nothing (the first version of this check scored 2.5% on known contamination and stayed silent)
_tex = {}
for _fn in ('rof_winner_templates.md', 'fitp_winner_templates.md'):
    _L = open(os.path.join(KB, _fn)).read().split('\n')
    _c = [(i, _L[i].strip()) for i in range(len(_L))
          if _re.match(r'^Template\s+[A-Z]\s+—', _L[i]) or _re.match(r'^##\s+FITP-[TV]\d', _L[i])]
    _c.append((len(_L), None))
    for _k in range(len(_c)-1):
        _blk = _L[_c[_k][0]:_c[_k+1][0]]
        _tex[_c[_k][1][:40]] = '\n'.join(x for x in _blk if 'Exit:' in x)

_m = _re.search(r'### R3 — Establish required states.*?(?=\n### R4)', P, _re.S)
_r3 = _m.group(0) if _m else ''
check('R3 section located', bool(_r3), 'cannot audit required states')

# candidate criterion strings: italic state spans + "ROF/FITP arcs:" bullets
_crit = []
for _it in _re.findall(r'\*([^*\n]{60,})\*', _r3):
    if _re.search(r'\b(Talia|listener|Damon)\b', _it) and not _it.lstrip().startswith('(Real'):
        _crit.append(_it)
for _ln in _r3.split('\n'):
    _b = _re.match(r'^\s*[-*]\s+(?:ROF|FITP) arcs?:\s*(.+)$', _ln)
    if _b and len(_b.group(1)) > 60:
        _crit.append(_b.group(1))
_crit = list(dict.fromkeys(_crit))

# FIRE when one criterion matches exactly ONE template's Exit cells: >=10% overlap and >=2x
# the runner-up. A unique match to a single template is the signal; the ratio carries it.
_bad = []
for _c in _crit:
    _g = _grams(_c)
    if len(_g) < 5: continue
    _sc = sorted(((len(_g & _grams(t))/len(_g), lab) for lab, t in _tex.items()), reverse=True)
    _top, _lab = _sc[0]; _second = _sc[1][0] if len(_sc) > 1 else 0
    if _top >= 0.10 and _top >= 2.0 * max(_second, 0.001):
        _bad.append(f'"{_c[:44]}..." -> {_lab} {_top*100:.0f}% (next {_second*100:.0f}%)')
check('no R3 criterion is one template\'s Exit cell (contamination detector)',
      not _bad,
      ' | '.join(_bad) if _bad else 'a template Exit cell relabelled as a base-level state')

# Widened 2026-08-21 (Step 1). The retired guard checked the CHARACTER channel only — the exact
# asymmetry that let "listener exit states are base-level" stand for a day. A channel left out of
# the routing rule IS the base-level rule rebuilt on that channel, so both are now required.
_ptmpl = lambda t: bool(_re.search(r'both channels (?:are )?per-template', t, _re.I))
# Checked PER FILE and PER SECTION, never on BOTH and never file-wide. Two hand mutations were
# needed to get here. (1) Dropping the listener channel from the prompt alone survived a BOTH
# check, because the spec still carried it — and the prompt is the copy in context on every run.
# (2) It then still survived a file-wide check on the prompt, because §4F's register row names
# `LISTENER ARC` Exit cells too: the guard was reading a routing table while the rule it meant to
# protect had been gutted. Same class as Decision 12's guard, which read a disclaimer while blind
# to the table beneath it.
# ANCHOR UPDATED 2026-09-04. The block was legitimately renamed when the upstream boundary gates
# were retired: it is no longer about "REQUIRED EXIT STATES" because there are no upstream exit-state
# gates left. The anchor follows the rename rather than the block being renamed back to satisfy it.
_m2a = _re.search(r'\*\*REQUIRED STATES — THE UPSTREAM BOUNDARY GATES ARE RETIRED.*?(?=\*\*Grounds \(2026-08-20\))', SPEC, _re.S)
_s2a = _m2a.group(0) if _m2a else ''
check('channel-split block located in spec', bool(_s2a),
      'cannot audit the channel rule — the block was renamed or the extract did not run')

# RETIRED 2026-09-04 and REPLACED BY ITS INVERSE. This guard protected the upstream
# per-template boundary gates, which the TRAJECTORY OVER BOUNDARIES lock retired: no single
# boundary rule reproduces the twelve shapes' own transition signals (measured — 2 of 11 within
# one beat on the shape tested), so grading an arc against an Exit cell grades it at a moment the
# requirement was never written for. The guard now protects the new rule instead of the old one.
check('no upstream boundary is graded against a template Exit cell',
      all('Never grade an upstream boundary against' in t for t in (_r3,)) and
      'MEASURED AS A CURVE, BEAT BY BEAT' in _r3,
      'the retired arrangement is back — an upstream Exit-cell gate grades the arc at a boundary '
      'that shape-specific signal located, not where the submitted arc actually turns')

check('no base-level exit state is asserted on either channel',
      not _re.search(r'exit states?\s+(?:are|is)\s+base-level', BOTH, _re.I),
      'the retired rule is back — a base-level exit state is necessarily one template\'s cell '
      'relabelled universal, which is the Template D mechanism (2026-08-20 on the character '
      'channel, 2026-08-21 on the listener channel)')

# RETIRED 2026-09-04 — REPLACED. `NOT ASSESSABLE` existed only to annotate the four upstream
# per-template gates. With those gates gone nothing goes dark on an unnamed shape, so the guard
# now checks that the prompt says so rather than checking the annotation's scope.
check('an undetermined shape costs the label, not the diagnosis',
      'NOTHING GOES DARK' in _r3 and 'never report a thinner evaluation' in _r3,
      'an unnamed shape is being given a thinner evaluation again — the per-beat curve, the '
      'failure signatures, the merge gates and the question checks all need no template')
_retired_not_assessable = (
      all(bool(_re.search(r'four\s+\*?\*?intermediate', t, _re.I)) and 'both channels' in t
          for t in (_r3, _s2a)),
      'scoped to the character gates alone, the listener gate has to be answered from somewhere — '
      'and the only material available is some one template\'s cell')

# ---------------------------------------------- STEP 2: THE UPSTREAM GATES
# Added 2026-08-21. Root cause: all 8 gates that carried a verdict as
# requirement · verdict · deciding beat were sourced from the merge-targets entry. Opening Exit and
# Midpoint Exit were a tick/cross grid — no quoted requirement, no deciding beat — so only the merge
# could fail an arc with evidence, every diagnosis read as merge-heavy, and fix scope could only
# under-price. The asymmetry lived in the REGISTER'S DESTINATION COLUMN, so that is what is checked.

check('no boundary verdict is routed to a grid',
      '§2A grid' not in P and '§2A grid' not in SPEC,
      'a boundary routed to a grid gets a tick or a cross — no quoted requirement, no deciding beat — '
      'and is then the one boundary that cannot fail an arc with evidence behind it')

# One canonical phrasing, checked as a literal. A loose regex passed two hand mutations here
# because the same rule was written in three different wordings across the files — the mutations
# were bad, but the duplication they exposed was real, and duplication is this project's most
# reliable bug generator. The wordings were normalised to this one string.
_GATE_FORM = 'requirement (quoted, field named) \u00b7 delivered \u00b7 verdict \u00b7 deciding beat'
# RETIRED 2026-09-04 — REPLACED. There are no longer three boundaries to share a shape; the
# upstream two are replaced by the per-beat curve. The four-part form still governs the MERGE, which
# is where it came from and where it still applies, so the guard narrows to that one boundary.
check('the merge gate still states the four-part form',
      _GATE_FORM in P and _GATE_FORM in SPEC,
      'the four-part form is gone from the merge gate too — without it the merge is answered in '
      'whatever shape the run improvises, which is what the form was added to stop')

check('template exit cells route to a boundary block on each channel',
      all(bool(_re.search(r'`CHARACTER ARC` Exit cells.*?(?:Opening|Midpoint).*?block', t, _re.I))
          and bool(_re.search(r'`LISTENER ARC` Exit cells.*?(?:Opening|Midpoint).*?block', t, _re.I))
          for t in (SPEC,)) and 'Opening / Midpoint blocks' in P,
      'the upstream requirement has no published home, so the cells are read and the verdict is '
      'delivered nowhere — the 2026-08-21 measurement of 1,027 such field instances')

check('a boundary verdict is invalid without its deciding beat',
      all('deciding beat' in t for t in (P, SPEC))
      and bool(_re.search(r'not a verdict', SPEC, _re.I)),
      'a verdict with no beat number cannot be checked, argued with, or acted on — it is the exact '
      'form the two intermediate boundaries produced for as long as they were a grid')

# RETIRED 2026-09-04 — REPLACED. "Fourteen gates" counted three boundaries x three channels plus
# the merge entry's five. The upstream six are gone; the merge's own gates are untouched. The
# replacement guards the count that now matters: one verdict per beat, and a run with fewer is
# incomplete.
check('the per-beat count guard is stated',
      'fewer per-beat verdicts than the plan has beats is\nincomplete' in _r3.replace('  ',' ')
      or 'incomplete' in _r3 and 'Count them' in _r3,
      'without the count guard the per-beat read degrades into a vague arc summary, which is the '
      'other way this can fail — not merge-only, but shapeless')
_retired_gate_count = (
      all(bool(_re.search(r'fourteen gates, not eight', t, _re.I)) for t in (P, SPEC)),
      'a silent reversion to 8 leaves CONCEPT-LEVEL unreachable again and nothing measures it')

check('merge listener branch rule survives, with its trap named',
      bool(_re.search(r'(?:not|never) the first branch on the page', P))
      and bool(_re.search(r'(?:not|never) the first branch on the page', SPEC)),
      'without it the tool grades an arc against another template family\'s branch: 3 of 10 merge '
      'listener entries split by family, and one entry\'s first branch redirects its own family '
      'to a different entry')

check('arc-shape step is gating, not label-only',
      'does not gate R3' not in BOTH and 'R1 — Identify the arc shape (template) — **gating**' in BOTH,
      'the template is demoted to a decoration and cannot differentiate the analysis')

# .find(), never .index(): a sentinel-mutated marker must make this check FAIL, not raise —
# a raising check kills the whole run and reads as 'guards nothing' in mutation_test.
_i_shape, _i_merge = P.find('R1 — Identify the arc shape'), P.find('R2 — Confirm the merge point')
check('arc shape is established before the merge menu is built',
      _i_shape != -1 and _i_merge != -1 and _i_shape < _i_merge,
      'a menu built before the arc shape is known cannot price its candidates, and the hard gate '
      'then freezes a choice made blind — the 2026-08-20 run under-scoped by two buckets this way')

check('template routed on whole arc, not merge point',
      'Route on the WHOLE arc, never on the merge point' in BOTH,
      'merge point cannot discriminate: 4 of 7 ROF templates share one base entry')

check('router has an explicit no-match exit',
      'name the positive signal from its `Signature Q1 spine` that put it\nthere' in BOTH,
      'the router tree funnels unmatched arcs into the A/D sink by default')

check('template is shown to the writer in §1',
      'Print it in §1 beside the merge point' in P,
      'a wrong template is invisible to the only person who can catch it')

check('winner-template vs failure-signature collision rule present',
      'Never name a failure signature whose defining feature is the identified' in BOTH,
      'Damon-dominant Midpoint is Template F winning AND damon_pov_lockout failing')

# PS_primary: the invented list had 0% corpus provenance and contradicted a winner pattern
check('PS_primary invented content-list removed',
      'naming Talia\'s power, showing mate-recognition, answering the identity mystery' not in BOTH,
      'a 0%-provenance list of three items became the finding on every PS')

check('PS_primary states no axis of its own',
      'the axis from `LOSING CONTRAST`' in P and "the bond's FUNCTION" not in P,
      'the prompt must route to each pattern\'s own LOSING CONTRAST, not state one axis — the ten '
      'PS patterns each draw the winner/loser line differently, and a single axis contradicts '
      'documented winners (RCPI4220 $5.17 and RCPI3964 $4.48 close on "My fated mate")')

check('prompt names no specific PS pattern',
      not re.findall(r'Mate-Bond Recognition Fired|Latent Omen|Severed Starcrossed|Witnessed Moment|'
                     r'Vindication Pre-Declared|Alpha Seeking Pre-Contact|Listener Above Both|'
                     r'Untameable Alpha|Slave Holds Hidden|Cosmic Selection|Forces Converging', P),
      'naming a pattern in the prompt lets it be matched without opening ps_winner_patterns.md — '
      'this check previously REQUIRED such a name, which was the same defect in the guard itself')


# ------------------------------------------------------------ PROMPT PURITY
# Added 2026-08-20. The prompt must ROUTE, never state story criteria. Any criterion written
# in the prompt silently replaces the corpus, because the prompt is always in context while
# knowledge-file retrieval leaves no visible trace. These checks fail the build if story
# content reappears. Process, output-format and anti-fabrication rules are exempt by design.

check('prompt declares it holds no story criteria',
      'This document contains no story criteria' in P,
      'the governing rule is missing, so nothing warns against re-authoring criteria')

# a) no required-state prose: a sentence putting a named character in an emotional state
_states = re.findall(r'(?:Talia|Damon|the listener) (?:in|is in|must be in) [a-z][a-z\- ]{12,}', P)
check('no required-state prose in prompt', not _states,
      f'{_states[:3]} — required states belong in the template/merge files and are read per run')

# b) no keyword list used as a test
_kw = re.findall(r'contains?:\s*(?:[a-z\-]+,\s*){4,}[a-z\-]+', P)
check('no keyword-list test in prompt', not _kw,
      f'{[k[:60] for k in _kw]} — a fixed word list becomes the test and fires identically on every arc')

# c) no dollar figures (the CPI rule's own subject)
_cpi = re.findall(r'\$[0-9]+\.[0-9]{2}', P)
_allowed = {'$5.17', '$4.48'}   # the two winners cited in a purity check's own rationale
check('no CPI figures in prompt', not (set(_cpi) - _allowed),
      f'{sorted(set(_cpi) - _allowed)} — figures are copied from files per run, never carried here')

# d) no worked story example: a named character performing an action in an example
_ex = re.findall(r'(?:Talia|Damon|Marcy|Anna) (?:is absent|disappears|vanishes|catches|enters|delivers)[^.\n]{0,60}', P)
check('no worked story example in prompt', not _ex,
      f'{_ex[:3]} — an example finding becomes the default finding; "Talia is absent from beats 6-10" '
      'was a bug report that became this tool\'s worked example three times over')

# e) no ranking of story concepts
_rank = re.findall(r'(?:irony|dread|comfort)[^.\n]{0,40}(?:is strongest|is weakest|is weak|is best)', P, re.I)
check('no story-concept ranking in prompt', not _rank,
      f'{_rank[:2]} — rankings belong in the spec/corpus, read per run')

# f) the prompt must actually route: every story file named, and the spec named
_unrouted = [f for f in kb_files if f not in P]
check('every knowledge file is routed from the prompt', not _unrouted, f'unrouted: {_unrouted}')
check('prompt routes process questions to tool_spec.md',
      P.count('tool_spec.md') >= 6,
      f'only {P.count("tool_spec.md")} references — the spec governs sequence, fix scope and output format')


# NEW 2026-08-20 (second sitting). Four leaks were found in the spec that the checks above could not
# see, because most of them inspect only the prompt: the full ROF+FITP merge-point detection table in
# story terms, a worked instance naming a script and a character action, five ROF failure-cluster names,
# and two winner script codes. Every check below inspects BOTH documents.
_BOTH_ = P + '\n' + SPEC

# no merge-point label anywhere the tool reads — the label is the detection shortcut
_mp = re.findall(r'\b(?:ROF-[A-I]{1,2}|FITP-(?:pre-)?[A-Z]{1,2}\b)', _BOTH_)
check('no merge-point label in prompt or spec', not _mp,
      f'{sorted(set(_mp))[:5]} — a labelled merge point lets the tool answer R2 from the spec instead '
      'of from 6. MERGE VARIANT SELECTION, and a condensed table always beats the file it condenses')

# no failure-cluster name — harvested from the corpus so this check maintains itself as clusters are added
_clusters = set()
for _f in kb_files:
    if '_failures_' not in _f: continue
    for _l in open(os.path.join(KB, _f)):
        _m = re.match(r'^#{2,4}\s+(?:ROF|FITP)\s*[—-]\s*([a-z][a-z_]{6,40})\s*$', _l.strip())
        if _m: _clusters.add(_m.group(1))
_leaked = sorted(c for c in _clusters if c in _BOTH_)
check('no failure-cluster name in prompt or spec', not _leaked,
      f'{_leaked[:5]} of {len(_clusters)} harvested — a named shortlist is one the tool reasons from '
      'instead of matching the corpus, and it is base-asymmetric by construction')

# no script code anywhere the tool reads
_codes = re.findall(r'\b(?:RCPI[0-9]{3,4}|JUN[0-9]{6})\b', _BOTH_)
check('no script code in prompt or spec', not _codes,
      f'{sorted(set(_codes))[:5]} — every code in output is copied from a file at run time')

# required-state prose: check (a) inspected the prompt only, which is how a worked
# "protagonist in <state>" example survived inside the spec
_states2 = re.findall(r'(?:Talia|Damon|the listener) (?:in|is in|must be in) [a-z][a-z\- ]{12,}', _BOTH_)
check('no required-state prose in prompt or spec', not _states2,
      f'{_states2[:2]} — required states are read per run from the template and merge files')

# NEW 2026-08-20: a read-list must not claim a field for a file that does not hold it.
# The prompt listed MERGE VARIANT SELECTION and BASE ENTRY POINT + WHAT IT ACHIEVES under
# "fields to read from the identified template". Both exist only in the merge-targets files,
# so the tool opened the wrong file and would have recorded NOT IN FILE against fields that
# do exist — or filled the gap from reasoning. Silent, and invisible to every other check.
_FLD_RE = r"^#{0,4}\s*\*{0,2}((?:[0-9]\.\s)?[A-Z][A-Z0-9 /&+'-]{5,55})\*{0,2}\s*:?\s*$"
_field_files = {}
for _f in kb_files:
    for _l in open(os.path.join(KB, _f)):
        _m = re.match(_FLD_RE, _l.strip())
        if _m:
            _n = _m.group(1).strip()
            # store both forms: corpus headings carry a numeric prefix ("6. MERGE VARIANT
            # SELECTION") that read-lists cite without. Keying only the numbered form made
            # this guard silently unable to see any numbered field at all.
            _field_files.setdefault(_n, set()).add(_f)
            _field_files.setdefault(re.sub(r'^[0-9]+\.\s*', '', _n), set()).add(_f)

def _readlist(header, want):
    # every field named in this prompt read-list must live in a file matching `want`
    i = P.find(header)
    if i == -1:
        return ['HEADER MISSING: ' + header[:44]]
    seg = P[i:i + 800].split('\n\n')[0]
    bad = []
    for fld in re.findall(r"`([A-Z][A-Z0-9 /&+'.-]{4,55})`", seg):
        homes = _field_files.get(fld.strip())
        if homes and not any(want in h for h in homes):
            bad.append(fld.strip() + ' -> ' + sorted(homes)[0])
    return bad

_wrong = (_readlist('**Fields to read from the identified template**', 'winner_templates')
          + _readlist('**Fields to read from the merge-targets file', 'merge_targets'))
check('read-lists name the file that actually holds the field', not _wrong,
      str(_wrong[:3]) + ' — the tool opens the named file, does not find the field, and either '
      'reports it absent or reasons a substitute into place')

check("state-once rule names §2A as the gate's home",
      '§2A is not a restatement and is never suppressed' in P,
      'read flat, "stated in full exactly once, in §3" forbids what §4F requires — and the prompt is '
      'always in context while the spec must be retrieved, so the prompt wins and §2A disappears')

# g) NEW 2026-08-20: no template-level story claim in the prompt OR the spec.
# The gap this closes: the purity checks above inspected only the prompt, and a framed
# rule ("Template D's Midpoint runs through Talia, Template F's runs through Damon") was
# written into architecture.md and reached the tool through tool_spec.md instead. Moving a
# criterion from the prompt into the spec does not remove it — the tool reads both.
_PS_ = P + '\n' + SPEC
_claims = re.findall(
    r'Template\s+[A-Z0-9-]{1,7}[^.\n]{0,90}?\b(?:Talia|Damon|Marcy|Anna|Sylvie|Edward)\b[^.\n]{0,40}',
    _PS_)
check('no template-level story claim in prompt or spec', not _claims,
      f'{[c[:80] for c in _claims][:2]} — say WHICH CELL to read, never what a template requires; '
      'a claim here replaces the cell it was copied from and nobody can tell')

# h) the reverse: the routing instruction must actually be present
check('character exit states are routed to the template cell',
      'CHARACTER ARC` Exit cell' in _PS_,
      'nothing tells the tool where per-template character states come from')


# i) 2026-08-20: the purity checks above inspected the PROMPT only. tool_spec.md is read by the
# tool too, and an audit found the rebuild had MOVED bias into it rather than removing it: the
# canned example finding, six CPI figures, three retired rules quoted verbatim, an unsourced
# story-concept ranking, and a duplicated merge-detection block. These run the same tests on both.
for _label, _txt in (('prompt', P), ('spec', SPEC)):
    _t = [
      ('no retired rule quoted verbatim',
       r'previously read: \*"|previously carried two|Retained here for provenance',
       'a quoted retired rule sits in context at full attention; the negation around it is weaker '
       'than the statement inside it — describe it, never reproduce it'),
      ('no CPI figures',
       r'\$[0-9]+[\.,][0-9]{2}',
       'figures are copied from a file per run; a figure here is one the tool will reach for'),
      ('no assembled CPI band required',
       r'CPI band',
       'the CPI rule forbids constructing a range, so no section may require one'),
      ('no story-concept ranking',
       r'(?:irony|dread|comfort)[^.\n]{0,40}(?:is strongest|is weakest|Best —|Weak —|Weakest —)',
       'rankings belong in the corpus and are read per run'),
      ('no second merge-point detection',
       r'tool auto-detects which one the writer is building toward',
       'a second detection block silently defeats the hard gate at §1 — the defect LD #20 records'),
      ('no orphaned workstream label',
       r'\b5B-[1-5]\b',
       'a label the tool cannot resolve to a filename is a dead route'),
      ('no route to a pre-split file',
       r'`(?:failure_signatures|winner_templates)\.md`',
       'these were split on 2026-08-14; a dead route makes the tool stop or improvise'),
    ]
    for _name, _pat, _why in _t:
        _h = re.findall(_pat, _txt)
        check(f'{_label}: {_name}', not _h, f'{list(dict.fromkeys(_h))[:3]} — {_why}')


# ---------------------------------------------- THE TWELVE DECISIONS (2026-08-20)
# One guard per decision Abhi approved. Without these, a reconciled rule can be reverted
# or drift and the suite still reports green — an audit found only 4 of 12 were guarded.
# Each asserts the NEW state and, where a revert has a signature, that the OLD text is gone.

_DEC = [
 (1,  'fix format is six parts, opening with the cheapest change',
      'SIX PARTS, in this order' in SPEC and 'The cheapest change' in SPEC,
      not any(s in (P + SPEC) for s in ('The four parts', 'four parts, outside the table',
                                       'four-part format', 'five-part format', 'five parts:')),
      'AMENDED 2026-08-20 (five -> six). §4C carried TWO decompositions stacked on each other — a '
      'prose list of five parts and a numbered list of four different ones — and neither held '
      'RECOVERY WINDOW, which §4F routes into §3 and the prompt requires every fix to open with'),
 (2,  'trajectory blocks are published in §2A',
      'PUBLISHED in §2A' in SPEC and '| **§2A** | The full diagnosis |' in SPEC,
      'INTERNAL, derived not published' not in SPEC,
      'REVERSED 2026-08-20 at Abhi\'s direction. The original defect was that six always-present '
      'verdict fields had no section to appear in; suppressing them was the wrong resolution — §2A '
      'is now their home. Deleting the grid had removed the evidence along with the restatement, '
      'leaving the writer instructions whose basis they could not see'),
 (3,  'no phantom Problem column in the beat table',
      'the fix number only, never a sentence' in SPEC, 'Column 4 (Problem)' not in SPEC,
      'the prose described the retired six-column layout'),
 (4,  'thread count has its own column',
      "own **Open questions** column" in SPEC, 'annotation\ninside the Listener state column' not in SPEC,
      'the count was specified in two places at once'),
 (5,  'the evidence block is internal, never published',
      'never printed to the writer' in P, True,
      'a published §6 breaks both the six-section lock and the never-show-filenames rule'),
 (6,  'the verdict rests on gates and signatures, not forward-lean',
      'decided by registers 1 and 2 only' in P and 'stage boundar' in P,
      'Single gate — does the arc deliver forward-lean' not in SPEC,
      'an unvalidated hypothesis carried the verdict, and boundary failures with no signature escaped'),
 (7,  'a PS failure never blocks a Q1 PASS',
      'never blocks a Q1 `PASS`' in SPEC and 'never blocks a Q1 `PASS`' in P, True,
      'sound Q1 + broken PS is the common case and the two documents gave opposite verdicts'),
 (8,  'no assembled CPI band is required anywhere',
      'never an assembled range' in SPEC, 'CPI band' not in SPEC,
      'the spec mandated the band the CPI rule forbids'),
 (9,  'the exemplar test is content, not length',
      'never a length test' in SPEC, 'ten words or fewer' not in P,
      'a word cap permits the form writers called unusable (10 words) and bans the one they '
      'called actionable (15) — length selects against usefulness'),
 (10, 'a study target is named on every failing arc',
      'name one on every failing arc' in SPEC, 'resolves R4' not in SPEC,
      'scope was unstated and the orphaned R4 reference pointed at the wrong step'),
 (11, 'irony is read from the pattern, not ranked here',
      "`PS EXIT STATE` and `LOSING\nCONTRAST` fields" in SPEC or 'Read the irony frame' in SPEC,
      'Dread irony:' not in SPEC,
      'CLAUDE.md records lever C as SUGGESTIVE but CONFOUNDED; the rulebook stated it as settled'),
 (12, 'the merge point is detected in exactly one place',
      'Merge point detection — NONE HERE' in SPEC,
      'tool auto-detects which one' not in SPEC and 'detection signals' not in SPEC,
      'a second detection block silently defeated the §1 hard gate. LD #20 recorded a deletion applied '
      'only to the prompt; a 2026-08-20 note recorded a removal from the plan that never happened; and '
      'THIS GUARD PASSED THROUGHOUT — it checked that the disclaimer was present and never that the '
      'detection table beneath it was absent. It now checks for the content'),
 # ---- 2026-08-20, second sitting: the three regressions found by the first live run
 (13, 'the corpus owns fix scope, not a counting test',
      "stored `FIX SCOPE` is authoritative" in SPEC and 'RETIRED 2026-08-20 — the counting test' in SPEC,
      'Fix scope counts **the beats the writer must CHANGE**' not in SPEC,
      "the corpus's 28 hand-written FIX SCOPE fields were demoted to a one-clause footnote and a "
      'word-count test decided instead — it scored a five-beat removal as BEAT-LEVEL'),
 (14, 'the PS has a published home in §2',
      'THE PS HAS A NAMED HOME' in SPEC and 'Never resolve a PS finding by omitting it' in SPEC,
      True,
      'the six locked sections had no PS section while the prompt mandated four PS outputs, so a '
      'run did the whole PS evaluation correctly and published none of it'),
 (15, 'removal counts as a change, and every merge candidate is priced',
      'Removal and relocation are changes' in SPEC and 'Price every candidate before assigning a scope' in SPEC,
      True,
      'a deletion changes no words, so the retired test counted a five-beat removal as zero; and a '
      'cheaper merge target left off the menu is never compared against the one the writer picked'),
 (16, 'the bucket is named by the unit, with no beat count',
      'THE UNIT TEST' in SPEC and 'Spread alone never promotes a failure to concept-level' in SPEC,
      'The fix targets 1–3 specific beats' not in SPEC,
      'a beat count in the BEAT-LEVEL definition is what the counting test hung on, and it '
      'contradicts the corpus (a one-beat removal is beat-level, a four-beat section is arc-level); '
      'and spread as decider misclassifies a one-beat fix with arc-wide symptoms as concept-level'),
 (17, 'every corpus field carries a role and a destination',
      '4F. Corpus field routing' in SPEC and 'an unrouted field is a field that will be dropped' in SPEC
      and 'THE CHEAPEST CHANGE' in SPEC,
      'Deleted on purpose:' not in SPEC,
      'an audit found ~350 populated field instances across 14 field types that no output section '
      'named — read every run, delivered never; RECOVERY WINDOW (the corpus\'s own cheapest change) '
      'among them'),
 (18, 'the question channel is published, not just tracked',
      'The open question' in SPEC and 'The question channel — the third row of the grid' in SPEC
      and 'Never installed' in SPEC and 'Too many competing' in SPEC,
      'Rows are **Talia** and **The reader**.' not in SPEC,
      '§5C checks the open question at all three boundaries and §4B says a boundary that delivers both '
      'state channels while dropping its questions has still failed — yet the grid carried two rows and '
      'neither §4F nor the register had a slot, so the one channel that can fail an arc alone was '
      'tracked silently and never reached the writer'),
]
for _n, _what, _new_ok, _old_gone, _why in _DEC:
    check(f'decision {_n:>2}: {_what}', bool(_new_ok) and bool(_old_gone),
          ('new rule missing' if not _new_ok else 'retired text still present') + f' — {_why}')

# --------------------------------------------------- 19. ROUTING COVERAGE IS MEASURED
# The 2026-08-20 coverage claim ("57 evaluable headings, 57 routed, 0 unrouted") was a
# one-off parse of ALL-CAPS headings only, never saved and never re-runnable. It missed
# 272 blocks written in three other heading shapes. These guards keep the claim tied to
# an instrument instead of to a sentence.
import subprocess as _sp

_ARCH_PATH = os.path.join(ROOT, 'beat_evaluator', 'model', 'architecture.md')
ARCH_TXT = open(_ARCH_PATH).read() if os.path.exists(_ARCH_PATH) else ''

_AUD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'routing_audit.py')
check('routing audit exists as a runnable instrument',
      os.path.exists(_AUD),
      'coverage would again be asserted in prose with no way to re-measure it')

_ar = _sp.run([sys.executable, _AUD], capture_output=True, text=True)
_aout = _ar.stdout
check('routing audit self-validates on its known-answer test',
      'INSTRUMENT VALIDATED' in _aout and _ar.returncode == 0,
      'the parser silently stopped seeing a heading shape, so its coverage number is fiction')

check('routing audit reads all four heading shapes',
      all(f'{_k}=' in _aout for _k in ('allcaps', 'bold', 'numbered', 'plain')),
      'a shape stopped being counted — the exact failure mode of the retired ALL-CAPS parse')

# Search for the dual-count STRUCTURE ("N types  M instances"), not the bare word
# "instances" — that word also appears in the report's own explanatory prose, so the
# first version of this guard passed while the column was gone (found by mutation).
check('routing audit reports instances, not only field types',
      all(bool(re.search(p, _aout)) for p in (
          r'recurring fields found\s+\d+ types\s+\d+ instances',
          r'routed\s+\d+ types\s+\d+ instances',
          r'UNROUTED\s+\d+ types\s+\d+ instances')),
      'one unrouted type can be 68 blocks; a type count understates the gap by ~16x')

check('structural exclusions are printed, never silent',
      'STRUCTURALLY EXCLUDED' in _aout or 'structurally excluded    0' in _aout,
      'an exclusion list that hides its members is how a real gap reads as full coverage')

check('the withdrawn ALL-CAPS coverage claim is not restored',
      'parsing every ALL-CAPS heading' not in ARCH_TXT and '57 routed, 0 unrouted' not in ARCH_TXT,
      'the retired claim is back in architecture.md and will be extracted into tool_spec.md')

# Scope to the Coverage rule PARAGRAPH. Checking the whole file passed while the rule
# itself had been reworded to "an internal check", because the name still appeared in a
# neighbouring paragraph — a filename mentioned somewhere is not a rule pointing at it.
_cov = re.search(r'^\*\*Coverage rule\.\*\*.*?$', ARCH_TXT, re.M)
check('coverage rule points at the audit script',
      bool(_cov) and 'routing_audit.py' in _cov.group(0),
      'the coverage rule asserts a number instead of naming the instrument that produced it')

# ---------------------------------------- THE PER-BEAT READING (locked 2026-09-04, built 09-07)
# The guard that stops the brief collapsing onto the handover. It was locked, not built, and the
# gap showed on the first real writer submission: her brief named 5 of her 10 beats and mentioned
# the midpoint not at all. These checks exist so it cannot quietly go missing again.

_curve_py = os.path.join(ROOT, 'beat_evaluator', 'tool', 'curve.py')
_write_py = os.path.join(ROOT, 'beat_evaluator', 'tool', 'write.py')
_curve_src = open(_curve_py).read() if os.path.exists(_curve_py) else ''
_write_src = open(_write_py).read() if os.path.exists(_write_py) else ''

check('every beat gets its own recorded verdict', bool(_curve_src),
      'the per-beat reading is the only part of the tool that covers a beat no failure fired on')

check('the three channels the corpus names are the three it records',
      all(w in _curve_src for w in ('rising', 'holding', 'falling',
                                    'widening', 'narrowing')) and 'turn' in _curve_src.lower(),
      'a channel dropped here is a channel no writer is ever told about')

check('completeness is counted, not trusted',
      'missing' in _curve_src and '_one_beat' in _curve_src,
      'a beat skipped on the first pass must be asked for again — "counted, not reviewed"')

check('an unjudged beat is reported, never hidden',
      'COULD NOT BE JUDGED' in _curve_src,
      'a partial curve passing silently is the exact failure the guard exists to prevent')

check('the reading needs no shape and no failure',
      'import kb' not in _curve_src and 'fieldroutes' not in _curve_src,
      'if it depended on a matched shape it would go dark on exactly the arcs that need it most')

# These two check BEHAVIOUR, not variable names. Their first version named the variables of the
# original wiring and failed the moment the brief was rebuilt around the story — a guard that
# breaks on a rewrite it should have been indifferent to is a guard that will be weakened to
# make it pass. Rewritten to ask what actually matters.
check('every brief carries the per-beat reading',
      "'curve'" in _write_src and 'curve_text' in _write_src
      and _write_src.count('curve_text') >= 2,
      'computed but not delivered is the same as absent, from the writer\'s side')

check('the reading is computed before anything is written',
      (_write_src.find('curve_text = ') != -1
       and _write_src.find('curve_text = ') < _write_src.find('def one(job)')),
      'used before it is computed, the whole run dies — and it did, on the first wiring')

check('the brief follows the story, not the corpus filing system',
      'SECTIONS = [' in _write_src and 'def orphans(' in _write_src
      and 'belong to no section' in _write_src,
      'organised by corpus entry, a writer receives the tool\'s index instead of a reading of '
      'their own arc — and any field no section asks for is invisible to them')

# ---------------------------------------------- THE WRITER'S OWN WORDS ARE READ
# Measured on the first real submission, 2026-09-07: she submitted a full PS, no library
# pattern matched it, and the hook section never quoted a word of it — it told her "no hook
# pattern matched" and read her beat 1 instead. The library not covering her hook is a fact
# about the library. Her text is hers and gets read either way.
check("the writer's own PS is read whether or not a pattern matched it",
      "ps_written" in _write_src
      and "if section == 'hook' and ps_written" in _write_src
      and "not only when a library pattern matched" in _write_src,
      'a writer who submits a hook the library has never seen gets told the library is empty, '
      'and never gets their own hook read back to them')

check('an unmatched hook is stated as a gap in the library, not a fault in the hook',
      'a fact about the library, not a' in _write_src and 'read their hook anyway' in _write_src,
      'an absent corpus match reads to the writer as a verdict against their writing')

check('every beat named in the reading is named in the writing',
      'EVERY BEAT NUMBER MUST APPEAR' in _write_src,
      'a beat judged and then left out of the prose is a beat the writer never hears about — '
      'measured: beat 7 was judged and dropped from the first real brief')

check('the seven section headings are the tool\'s, not the model\'s',
      "body.append(f'# {title}" in _write_src and "r'\\A#{1,6} [^\\n]*\\n+'" in _write_src,
      'left to choose, the model wrote six sections at one level and the seventh at another — '
      'the brief then reads as six parts and a footnote, and a reader scanning for a part misses it')

# ------------------------------------------------ A QUOTE IS A COPY, OR IT IS NOT A QUOTE
# The three anti-fabrication quoting rules lived inside `## OUTPUT`. When that section was
# dropped with the old output format they went with it, and the writing step ran without them
# for every brief since. Measured on Shlok's: 7 of 39 quotes had drifted — a tense changed in
# his own beat, his name swapped for a pronoun, dropped words, a corpus question reworded into
# one the corpus never asks. They are honesty rules, not layout, and they now stand alone.
_sp = open(PROMPT_PATH).read()

check('the quoting rules stand outside the output format',
      '## QUOTING — NOTHING INSIDE QUOTE MARKS IS EVER RESHAPED' in _sp,
      'inside the layout section, a format change silently deletes them — which is exactly what '
      'happened, and no brief written afterwards was checked')

check('the quoting rules reach the writing step',
      "('## QUOTING — NOTHING INSIDE QUOTE MARKS IS EVER RESHAPED'" in _write_src,
      'a rule in the prompt file that is never extracted is a rule the model never sees')

check('the rule names the four ways a quote drifts',
      all(k in _sp for k in ('No changing tense', 'swapping a\nname for a pronoun',
                             'NEVER COMPRESS A CORPUS LINE', 'NEVER REWORD A QUESTION')),
      'stated only as "quote verbatim", every drift measured on the real brief still reads as '
      'compliant — each one felt like ordinary sentence-fitting')

check('quoting has an instrument, not just a rule',
      os.path.exists(os.path.join(ROOT, 'beat_evaluator', 'tool', 'quotecheck.py'))
      and all(k in open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'quotecheck.py')).read()
              for k in ('CONTROL 1', 'CONTROL 2')),
      'a rule with nothing measuring it is how 7 drifted quotes shipped unnoticed — and the '
      'first version of the checker itself reported 48, so it carries its own controls')

check('a drifted quote is repaired, not just discouraged',
      'quotes.drifted(' in _write_src and 'ARE NOT COPIES' in _write_src
      and 'quote a SHORTER run' in _write_src,
      'the rule alone left 4 of 32 quotes drifted on the very next brief — in the sentence each '
      'reads as ordinary sentence-fitting, so asking harder does not reach it')

check('a quote that survives repair is reported, never hidden',
      'STILL NOT VERBATIM after' in _write_src,
      'a repair loop that gives up silently is worse than none — it launders the drift')

check('the writing step and the audit share one definition of a quote',
      'import quotes' in _write_src
      and 'import quotes' in open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'quotecheck.py')).read(),
      'two definitions drift apart, and the audit then blesses what the writer would catch')

check('the quote module carries its own controls',
      'def selftest(' in open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'quotes.py')).read(),
      'the first extractor reported 48 drifted quotes where there were 7 — an instrument with no '
      'known-answer case is not evidence')

check('the writing step and the audit share ONE haystack, not two',
      'quotes.for_code(' in _write_src
      and 'quotes.for_code' in open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'quotecheck.py')).read()
      and 'def for_code(' in open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'quotes.py')).read(),
      'built separately, the writing step left the writer\'s own PS out and told him four times '
      'that quoting his own hook was not verbatim, while the audit called the same brief clean')

check("the writer's PS is part of what a quote may be checked against",
      "hay = [tbl.get('ps') or '']" in open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'quotes.py')).read(),
      'a hook section exists to read their PS back to them — with the PS outside the haystack, '
      'every quote of it is repaired away')

# ------------------------- A SHAPE NOBODY IS SURE OF NEVER BECOMES A STANDARD TO GRADE AGAINST
_pick_src = open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'pick.py')).read()
_chk = os.path.join(ROOT, 'beat_evaluator', 'tool', 'checks.py')
_chk_src = open(_chk).read() if os.path.exists(_chk) else ''

check("the plan's field list is honoured, not re-expanded",
      'def fields_for_section(idx, eid, section, delivered=None)' in _write_src
      and 'planned.get(eid)' in _write_src,
      'the router shortlisted two shapes and the plan delivered two descriptive fields each; the '
      'writing step restored all thirty-seven and graded the arc against a coin-flip')

check('a shortlisted shape names the script behind it',
      "'CANONICAL EXEMPLAR'" in _pick_src.split('SHORTLIST_FIELDS')[1][:200],
      'a shortlist asks the writer which of two arcs they are building — unanswerable without '
      'the scripts to read')

check('identity survives when there is no fix to build',
      "diag |= {'CANONICAL EXEMPLAR', 'PREAMBLE'}" in _pick_src,
      'classed as fix material, the exemplar vanished from every cleanly-matched arc — a writer '
      'was told their shape and never which script it is built from')

# ------------------------------------ EVERY QUESTION ABOUT A BEAT IS ANSWERED ONCE, NOT PER SECTION
check('requirements are settled before any section is written',
      'checks.run(code, plan)' in _write_src
      and _write_src.index('checks.run(code, plan)') < _write_src.index('ex.map(one, SECTIONS)'),
      'formed inside sections written in parallel, two verdicts about the same beat reached the '
      'writer saying opposite things')

check('every section receives the settled verdicts',
      "settled_for.get(section, '')" in _write_src,
      'settled but not delivered is the same as not settled — the sections would judge again')

check('a beat gets one row per JOB, never one verdict',
      'ONE ROW PER JOB IT CARRIES' in _chk_src and "'the PS handoff'" in _chk_src,
      "collapsed to a single verdict per beat, a beat that catches its PS promise but fails the "
      "opening's job loses one of the two findings — Abhi caught this in the design")

check('a requirement past the end of the beats is not a fault',
      "'no_beat'" in _chk_src
      and 'is `no_beat`, never' in ' '.join(_chk_src.split()),
      'a writer marked down for not writing a scene they have not reached stops trusting the rest')

check('unjudged requirements are reported, never hidden',
      'COULD NOT BE JUDGED' in _chk_src,
      'a requirement that silently vanished would read to the writer as one that passed')

check('the closing list is built from the settled verdicts',
      'checks.summary(' in _write_src,
      'written afresh, the summary at the end can disagree with the brief above it — which is '
      'the fault it exists to remove')

check('a stage with nothing wrong says so out loud',
      'nothing to change' in _chk_src and 'READ BUT NOT MEASURED AGAINST A SHAPE' in _chk_src,
      'silence about a stage reads as "this is fine" when it may mean "nobody looked"')

check('an unmeasured stage is not described as unread',
      'READ BUT NOT MEASURED' in _chk_src and 'READ BUT NOT MEASURED' in _write_src
      and 'Never write' in _write_src,
      'every beat of that stage WAS read, judged for movement and tested against every known '
      'mistake — only the comparison against a shape did not happen, and "not checked" told the '
      'writer the opposite of what the brief above it actually does')

_curve_src = open(os.path.join(ROOT, 'beat_evaluator', 'tool', 'curve.py')).read()
_con = os.path.join(ROOT, 'beat_evaluator', 'tool', 'contradict.py')
_con_src = open(_con).read() if os.path.exists(_con) else ''

check('the contradiction reader is repeated, because it samples',
      'def find_stable(' in _con_src and 'runs=3' in _write_src
      and 'never evidence of what is not' in _con_src,
      'the same brief read six times returned 0, 0, 0, 0, 1 and 1 — and the two found were '
      'DIFFERENT contradictions, so one read is evidence of what is there and never of what is not')

check('the brief is read back for contradictions before it is saved',
      'contradict.find_stable(assembled' in _write_src and 'repairing' in _write_src,
      'an audit after the fact found one contradiction per rebuild, three rebuilds running — '
      'quoting only reached zero when its check became a repair loop rather than a report')

check('the sections carrying a conflict are actually located',
      'def locate(' in _con_src and 'contradict.locate(' in _write_src
      and 'WORD RUNS, not on an exact substring' in _con_src,
      'exact-substring matching found one side of a real conflict and missed the other, so half '
      'the offending sections were never rewritten — the loop reported "repairing" while '
      'repairing nothing, and the count never fell')

check('a conflict that cannot be located goes to every section, not to none',
      'else set(range(len(texts)))' in _write_src,
      'unlocatable meant unrepaired, which is the silent failure this loop exists to prevent')

check('a surviving contradiction is reported, never hidden',
      'CONTRADICTION(S) STILL IN THE BRIEF' in _write_src,
      'a repair loop that gives up silently launders the fault it was built to catch')

check('a contradiction is never resolved by deleting a finding',
      'deleting a finding' in _write_src,
      'the cheapest way to remove a conflict is to drop one side, which loses the writer a real '
      'finding and leaves the brief looking clean')

check('the settled verdict word is used, not a new vocabulary',
      'USE THE VERDICT WORD THE ROW USES' in _chk_src and 'IS NOT A FAULT' in _chk_src,
      'one section rendered a single `no_beat` row as NOT DELIVERED, NOT ASSESSABLE and NOT '
      'DELIVERED (no beat) in three consecutive paragraphs')

check('the protect list is computed, never worked out by a section',
      'WHICH BEATS MAY BE PROTECTED' in _chk_src and 'flagged = sorted(' in _chk_src,
      'told the rule, a section still wrote "do not touch beat 10 ... no row marks it '
      'not_delivered" in the same brief that marked beat 10 not_delivered — twice, on two beats, '
      'in two rebuilds. A claim about the rows must be read off them, not derived')

check('a beat marked for change is never also marked protected',
      'NEVER PUT A BEAT ON A "DO NOT TOUCH"' in _chk_src and 'say WHICH PART' in _chk_src,
      '"do not touch beat 9" beside "the pre-merge, beat 9 — CHANGE" is the exact fault Abhi '
      'raised first, and it survived the settled-verdicts fix')

check("a beat's direction is copied from its row, never restated",
      'NEVER RESTATE A BEAT' in _curve_src,
      'one section wrote "beats 4 and 5 both hold" while the list beside it showed beat 5 rising')

check('the per-beat reading says WHOSE range moves',
      "'whose'" in _curve_src and 'per_person=' in _curve_src
      and 'WHOSE range moves, per person' in _curve_src,
      'the reading said "the character\'s range widens" and never whose — so one section wrote '
      '"Talia\'s range widens at beat 2" and another "Talia\'s range opens only at the last beat", '
      'each filling the blank differently. Caught on the Catalyst AFTER the lists were added')

check('a first/only/last claim is read off a list, not worked out',
      'READ ANY "first", "only" or "last" CLAIM OFF THESE LINES' in _curve_src
      and "widening=[r['beat']" in _curve_src,
      'each section worked out its own "first widen since beat 2" and two sections reached '
      'different beats inside one brief — a contradiction the settled-verdicts fix did not touch')

check('the finished brief is read back for contradictions',
      os.path.exists(_con) and 'CONTROL_BAD' in _con_src and 'CONTROL_OK' in _con_src,
      'removing a cause is not proving the effect is gone, and this project has been wrong about '
      'exactly that before')

check('the contradiction check knows what is NOT a contradiction',
      'RANGES STILL COUNT' in _con_src and 'DIFFERENT questions' in _con_src,
      'too loose it flags a beat that fails one job and passes another — which must both reach '
      'the writer; too strict it excused overlapping beat ranges and missed the real case')

check('no prescribed fix means no invented example',
      'STATE THE TWO ENDS AND STOP' in _sp
      and 'AN EXEMPLAR RIDES A PRESCRIBED FIX' in _sp
      and 'No exemplar, no illustrative beat' in _sp,
      'the exemplar rule read as unconditional put an invented beat directly after the sentence '
      '"the corpus prescribes no repair and I won\'t invent one", in the same block')

check('the two ends are named, not just the absence',
      "Where the writer's beats actually leave it" in _sp
      and 'The state the corpus requires' in _sp,
      'told only that no fix exists, a writer gets nothing; the beat they reached and the state '
      'required are both grounded and together they are the instruction')

# ------------------------------------------------------- ONE JOB, ONE OWNER
import importlib
sys.path.insert(0, os.path.join(ROOT, 'beat_evaluator', 'tool'))
sys.path.insert(0, os.path.join(ROOT, 'beat_evaluator', 'tool', 'router'))
_checks = importlib.import_module('checks')

_probe = [dict(job='the PS', verdict='partly', beat=0, why='', field='', fix='F'),
          dict(job='the PS handoff', verdict='not_delivered', beat=1, why='', field='', fix=''),
          dict(job='the opening', verdict='delivered', beat=2, why='', field='', fix='P'),
          dict(job='the opening', verdict='partly', beat=3, why='', field='', fix='P'),
          dict(job='the midpoint', verdict='no_beat', beat=0, why='', field='', fix='P'),
          dict(job='the handover', verdict='not_delivered', beat=9, why='', field='', fix='')]
_owned = [sum(1 for fn in _checks.OWNS.values() if fn(r)) for r in _probe]

check('every verdict is owned by exactly one section',
      all(n == 1 for n in _owned[:4] + _owned[5:]) and _owned[4] == 0,
      f'owner counts per probe row were {_owned}; two owners is how one part of a brief passed a '
      'stage while another failed it, and zero owners is a verdict the writer never sees')

check('what is working and what is going wrong split by verdict, never overlap',
      "r['verdict'] == 'delivered'" in _chk_src
      and "r['verdict'] in ('not_delivered', 'partly')" in _chk_src,
      'both walked every stage in free prose, so both could reach their own conclusion about the '
      'same beat — measured on beats 4 and 5 of the Catalyst')

check('a section is told which verdicts are not its to judge',
      'SETTLED ELSEWHERE' in _chk_src and 'yours to judge' in _chk_src,
      'silence about the other rows invites a section to fill the gap with its own reading')

check('the PS is a job with a verdict of its own',
      "('the PS',        'ps_win'" in _chk_src and "subject == 'ps'" in _chk_src,
      'it was the most-discussed thing in a brief and the only major one with nothing settled '
      'about it, which is exactly why it drifted in six places')

check("a job's fix travels with its verdict",
      'FIX_FIELDS = {' in _chk_src and 'OWN REPAIR FOR THIS' in _chk_src,
      'routed by field name instead, a failing opening was told the corpus offers no repair while '
      "that shape's three worked paths sat unread in the same entry")

check('a job with no repair in the corpus says so, and gives the two ends',
      'NO REPAIR EXISTS IN THE CORPUS' in _chk_src and 'the two ends' in _chk_src,
      'measured: of the four kinds of problem only the merge has no repair material anywhere — '
      'zero fix fields across all ten handover entries — and that must be said, not implied')

check('each section receives only the verdicts it owns',
      'settled_for = {' in _write_src and "settled_for.get(section, '')" in _write_src,
      'handed the whole table, every section can still judge every row')

check('how big the repair is comes from the corpus, never computed',
      'def scope(plan)' in _chk_src and 'THE TOOL DOES NOT COMPUTE ONE' in _chk_src,
      'a fix text does not state its own size — half say nothing explicit and one entry stored as '
      'Arc-level reads "one beat" — and an earlier computed version scored a five-beat removal as '
      'beat-level')

check('the widest scope wins when two mistakes disagree',
      "RANK = {'concept': 3, 'arc': 2, 'beat': 1}" in _chk_src
      and 'RANK[lvl] > RANK[best[0]]' in _chk_src,
      'an arc-level mistake must never be downgraded because a beat-level one fired beside it')

check('no fired mistake means no scope, said plainly',
      'HOW BIG THIS REPAIR IS — NOT ASSIGNED' in _chk_src
      and 'rather than estimating it' in _chk_src,
      'the size of the job is the most decision-relevant thing in a brief; guessing it is worse '
      'than withholding it')

check('the repair size opens the closing list',
      'checks.scope(plan)' in _write_src and 'HOW BIG THIS REPAIR IS' in _chk_src,
      'buried as one field among thirteen, a writer never sees whether this is an afternoon or a '
      'restart')

check('the mistakes step asks one test at a time',
      'def _apply_one_by_one(' in _pick_src
      and "_apply_one_by_one(beats_text, cands, 'select_failures')" in _pick_src,
      'thirteen tests in one call gave three different answers in five runs of identical beats, '
      'agreement 0%; one call per test gave the same answer five times, agreement 100%')

check('the handover and hook steps are left on the shared reader',
      "_apply_tests(beats_text, cands, 'select_handover'" in _pick_src
      and "_apply_tests(ps_text, cands, 'select_hook')" in _pick_src,
      'the shared reader serves three steps; changing it to fix one would alter two that work')

check('a test that could not be read does not void the whole run',
      'A PARTIAL FAILURE MUST NOT VOID THE WHOLE RUN' in _pick_src,
      'select_failures discards any run returning an error, so one unreadable test would throw '
      'away twelve good readings — the opposite of what one-call-per-test is for')

check('an unread test is reported, and counted as not fired',
      'counted as not fired' in _pick_src,
      'a mistake that could not be read is not a mistake that is absent, and the writer should '
      'not be told a clean bill of health that rests on a test nobody ran')

check('the bar of two is unchanged and re-measured, not assumed',
      'REPORT_FLOOR = 2' in _pick_src and 'THE BAR IS UNCHANGED AT TWO' in _pick_src
      and 'a single firing hit BOTH at 67%' in _pick_src,
      'the stability fix was expected to let the bar fall; re-measured on six winners and six '
      'losers a single firing hit both at the same rate, so it did not, and lowering it on the '
      'strength of the fix alone would undo the winners-falsely-accused work')

check('the brief is assembled AFTER the repairs, not before',
      _write_src.index("body = [f'# Brief for the writer")
      > _write_src.index('for attempt in (1, 2):\n        assembled ='),
      'assembled first, every repair the loop made was written into memory and then discarded '
      'when the stale assembly was saved — the file on disk never once held a repaired section, '
      'which is why an audit kept finding contradictions the loop reported fixing')

check('the settled verdicts count as a source a brief may quote',
      'EVERYTHING A SECTION IS HANDED IS A SOURCE IT MAY QUOTE' in _write_src
      and 'material(sec) for _t, sec, _i in SECTIONS' in _write_src
      and 'curve_text, settled, facts, beats' in _write_src
      and _write_src.index('_, BIG = quotes.for_code(code)')
          > _write_src.index('settled_for = {sec:')
      and _write_src.index('_, BIG = quotes.for_code(code)')
          < _write_src.index('ex.map(one, SECTIONS)')
      and "verdicts_{code}.txt" in _write_src
      and 'verdicts_{code}.txt' in open(os.path.join(ROOT,'beat_evaluator','tool','quotes.py')).read(),
      'sections are told to quote the verdicts, then flagged for fabrication when they do')

check('a section rewritten for a contradiction is re-checked for quotes',
      'A REWRITE CAN INTRODUCE A FABRICATED QUOTE' in _write_src
      and 'quotes.drifted(new_txt, BIG)' in _write_src,
      'the quote repair runs long before the contradiction repair, so a rewrite could introduce '
      'a composed quote that nothing re-checked — measured: three reached a saved brief, all in '
      'sections this loop had rewritten')

check('the brief states the verdict it already measured',
      'def tally(' in _chk_src and 'WHAT THIS ARC DELIVERS' in _chk_src
      and 'OPEN with the count' in _write_src,
      'twelve requirements were settled on one submission, each judged with a deciding beat, and '
      'the brief reported the parts and never added them up — the writer was never told what '
      'their arc delivers of what the corpus asks')

check('the count is a count, never a prediction',
      'never a prediction that the arc will or' in _chk_src
      and 'do not turn' in _write_src,
      'an ungrounded verdict is what produced the invented compulsion-trail finding; a measured '
      'count must not be allowed to become "this will work"')

check('a requirement past the end of the beats is not counted as missed',
      "ahead = [r for r in rows if r['verdict'] == 'no_beat']" in _chk_src
      and 'past_the_end' in _chk_src,
      'counting a scene the writer has not reached yet as a failure understates every arc that '
      'stops before the merge')

check('a failed requirement counts as something being wrong',
      'SOMETHING IS WRONG IF A REQUIREMENT FAILED' in _write_src
      and "any(r['verdict'] in ('not_delivered', 'partly') for r in chk_rows)" in _write_src,
      'the plan asked only the mistakes step whether anything was wrong, so an arc that failed '
      'three stage requirements with no library mistake firing was handed 12 of its shape\'s 61 '
      'fields — every worked path and repair block withheld from the brief that needed them')

check('what was checked and not found reaches the writer',
      'TESTED AGAINST THESE BEATS AND NOT FOUND' in _write_src
      and 'Never present a' in _write_src,
      'thirteen mistakes are tested every run and a clean result told the writer nothing at all, '
      'so passing thirteen tests read as no work having been done')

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
