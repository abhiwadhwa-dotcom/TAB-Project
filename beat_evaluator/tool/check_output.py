#!/usr/bin/env python3
"""
Beat Evaluator — output checker.

verify.py checks the PROMPT. mutation_test.py checks verify.py's checks.
THIS checks a RUN'S OUTPUT — the only one of the three that sees what a writer
actually receives.

Why it exists: in a Claude Project, knowledge base files are retrieved without
leaving a visible trace, so you cannot tell from a transcript what a run read.
Every attempt to measure that from narration measures how chatty the run was,
not how grounded it was. A quote, however, can be checked. This reads the §6
evidence block and verifies each quote character-for-character against the file
the run named, then checks every dollar figure and script code in the whole
output against the corpus.

    python3 beat_evaluator/tool/check_output.py <run_output.txt>
    python3 beat_evaluator/tool/check_output.py <run_output.txt> --submission beats.md
    python3 beat_evaluator/tool/check_output.py --selftest

Exit 0 = nothing unsourceable found. Exit 1 = at least one problem.
"""
import argparse, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KB   = os.path.join(ROOT, 'beat_evaluator', 'model', 'knowledge_base')


def norm(s):
    """Make Google-Doc-exported markdown comparable to raw corpus text."""
    s = s.replace('\\_', '_').replace('\\*', '*').replace('\\#', '#')
    s = (s.replace('‘', "'").replace('’', "'")
          .replace('“', '"').replace('”', '"')
          .replace('—', '-').replace('–', '-').replace('…', '...'))
    s = re.sub(r'[*_`>"]', '', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip().lower()


def words(s):
    """Word-only form for n-gram comparison: punctuation adheres to tokens
    ('(talia' != 'talia') and silently breaks every window it touches."""
    return ' '.join(re.findall(r"[a-z0-9']+", norm(s)))


def load_kb():
    files = sorted(f for f in os.listdir(KB) if f.endswith('.md'))
    raw = {f: open(os.path.join(KB, f)).read() for f in files}
    return files, raw, {f: norm(t) for f, t in raw.items()}


class Report:
    def __init__(self): self.rows = []
    def add(self, ok, label, detail=''): self.rows.append((ok, label, detail))
    def fails(self): return [r for r in self.rows if not r[0]]
    def render(self, title):
        w = max((len(l) for _, l, _ in self.rows), default=10)
        print('\n' + '=' * 78); print(title.center(78)); print('=' * 78)
        for ok, label, detail in self.rows:
            print(f'  {"ok  " if ok else "FAIL"}  {label:<{w}}  {detail}')
        print('-' * 78)
        n = len(self.rows) - len(self.fails())
        print(f'  {n}/{len(self.rows)} checks clean')
        print('=' * 78 + '\n')


def parse_rows(out):
    """Evidence-block rows: | item | verdict | source file | quote |"""
    rows = []
    for line in out.split('\n'):
        if line.count('|') < 4:
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 4:
            continue
        item, verdict, src, quote = cells[0], cells[1], cells[2], cells[3]
        if re.match(r'^[-: ]+$', item) or item.lower() in ('item', ''):
            continue
        if not re.search(r'\.md', src):
            continue
        rows.append({'item': item, 'verdict': verdict.upper(),
                     'file': re.sub(r'[^a-z0-9_.]', '', src.replace('\\_', '_').lower()),
                     'quote': quote})
    return rows


def check(out, submission=None):
    files, raw, nkb = load_kb()
    all_kb = ' \n '.join(nkb.values())
    r = Report()
    nout = norm(out)

    rows = parse_rows(out)
    r.add(bool(rows), 'evidence block present',
          f'{len(rows)} rows parsed' if rows else 'NO §6 evidence block — nothing in this output is checkable')

    # --- every quote must exist verbatim in the file the row names
    bad_quote, bad_file, not_read = [], [], []
    for row in rows:
        if 'NOT READ' in row['verdict'] or 'NOT READ' in row['quote'].upper():
            not_read.append(row['item']); continue
        if row['file'] not in files:
            bad_file.append(f"{row['item']} -> {row['file']}"); continue
        q = norm(row['quote'])
        if len(q) < 12:
            continue
        if q not in nkb[row['file']]:
            where = [f for f in files if q in nkb[f]]
            bad_quote.append(f"{row['item']}: not in {row['file']}"
                             + (f" (found in {where[0]})" if where else " (found in NO file)"))
    r.add(not bad_file, 'every source file is one of the 15', '; '.join(bad_file[:3]))
    r.add(not bad_quote, 'every quote verifies in its named file',
          f'{len(bad_quote)} unverifiable: ' + ' | '.join(bad_quote[:3]))
    r.add(True, 'rows marked NOT READ',
          f'{len(not_read)} — honest but unsourced, verdict must not rest on these'
          if not_read else 'none')

    # --- completeness of the required rows
    n_ps  = sum(1 for x in rows if re.search(r'\b(RW|FW)[1-7]\b', x['item']))
    n_sig = sum(1 for x in rows if re.search(r'(?i)signal\s*[123]', x['item']))
    r.add(n_ps in (5, 7), 'all PS patterns for the base have a row', f'{n_ps} found (need 7 ROF / 5 FITP)')
    r.add(n_sig == 3, 'all three diagnostic signals have a row', f'{n_sig} of 3')

    # --- every figure and code printed anywhere must be sourceable
    figs = sorted(set(re.findall(r'\$([0-9]+\.[0-9]{2})', out)))
    unsourced = [f for f in figs if f'${f}' not in all_kb and f not in all_kb]
    r.add(not unsourced, 'every dollar figure appears in the corpus',
          f'{len(unsourced)} invented: ' + ', '.join('$' + u for u in unsourced[:6]))

    codes = sorted(set(re.findall(r'\b([A-Z]{3,4}\d{3,6})\b', out)))
    missing = [c for c in codes if c.lower() not in all_kb]
    r.add(not missing, 'every script code appears in the corpus',
          f'{len(missing)} unknown: ' + ', '.join(missing[:6]))

    # --- verdict consistency
    said_pass = bool(re.search(r'\*\*PASS\*\*', out))
    has_fix   = bool(re.search(r'(?i)###?\s*\**\s*Fix\s*\d', out))
    nd_rows   = [x['item'] for x in rows if 'NOT DELIVERED' in x['verdict']]
    r.add(not (said_pass and has_fix), 'PASS and a fix do not co-occur',
          'verdict says PASS while §3 gives fixes' if (said_pass and has_fix) else '')
    r.add(not (said_pass and nd_rows), 'PASS not given over a failed row',
          f'PASS despite NOT DELIVERED: {nd_rows[:3]}' if (said_pass and nd_rows) else '')

    # --- attribution: anything quoted as the writer's beat must be theirs
    if submission is not None:
        nsub = norm(submission)
        # revis/rework/rebuil -> a suggested rewrite; handing into/the base -> base
        # text correctly labelled; rcpi -> a cited exemplar from another script.
        FRAME_SHIFT = re.compile(r'(?i)\b(revis\w*|rework\w*|rebuil\w*|instead|'
                                 r'rcpi\d+|handing into|the base\w*|corpus)\b')
        # Quoting base text AS base text is legitimate and the prompt asks for it.
        # Only an ATTRIBUTING frame turns a corpus line into a real defect. Narrow on
        # purpose: a check that cries wolf gets ignored, which is as bad as none.
        #
        # Quote-agnostic by design. The real 2026-08-18 defect nested single quotes
        # inside double quotes, which no quote-extractor parses reliably, so this
        # scans the WORDS following an attributing phrase instead of the delimiters.
        ATTRIB = re.compile(r'(?i)(?:your|their)\s+beat\s*\d*\s*'
                            r'(?:reads|read|says|said|contains|contained|is|was)?|'
                            r'you wrote|as you (?:wrote|have it)|'
                            r'beat \d+\s*(?:reads|says|contains|contained)')
        sub_w = words(submission)
        kb_w = words(all_kb)
        stolen = []
        for m in ATTRIB.finditer(out):
            # 90 chars, not 320: the real defect put the corpus text inside the
            # SAME clause as the attribution. A wide window instead catches text
            # that merely follows it — a base scene correctly labelled "what your
            # arc is handing into", a cited RCPI quote, a suggested rewrite. All
            # three were observed as false positives on 2026-08-19 and are in the
            # selftest below.
            w = words(out[m.end():m.end() + 90]).split()
            for i in range(max(0, len(w) - 5)):
                win = ' '.join(w[i:i + 6])
                if win in sub_w:
                    continue
                # Three frames the PROMPT itself asks for, in which corpus text
                # legitimately appears near an attribution. A marker before the
                # match means the frame changed and this is not a claim about the
                # writer's words. All three were observed as false positives.
                if FRAME_SHIFT.search(' '.join(w[:i])):
                    continue
                if win in kb_w:
                    stolen.append(' '.join(w[i:i + 14])[:80]); break
        r.add(not stolen, 'no corpus text attributed to the writer',
              (f'{len(stolen)} corpus line(s) framed as theirs: ' + ' | '.join(stolen[:2]))
              if stolen else "none framed as the writer's")
    return r


def selftest():
    """Validate the checker on known-answer cases before trusting a real run."""
    files, raw, nkb = load_kb()
    src = 'rof_merge_targets.md'
    real = re.search(r'([A-Z][a-z][^.\n]{60,150}\.)', raw[src]).group(1)
    print(f'known-true quote drawn live from {src}:\n  "{real[:90]}..."\n')

    good = ("| Item | Verdict | Source file | Quote |\n|---|---|---|---|\n"
            f"| RW1 | NO MATCH | {src} | {real} |\n")
    bad  = ("| Item | Verdict | Source file | Quote |\n|---|---|---|---|\n"
            f"| RW1 | NO MATCH | {src} | Talia sharpened her knife and waited for the moon to rise fully. |\n")

    cases = [
        ('real quote passes',          good, 'every quote verifies in its named file', True),
        ('invented quote is caught',   bad,  'every quote verifies in its named file', False),
        ('invented figure is caught',  good + '\nCPI band $99.99 here', 'every dollar figure appears in the corpus', False),
        ('real figure passes',         good + '\nRCPI2201 ($8.26)', 'every dollar figure appears in the corpus', True),
        ('unknown code is caught',     good + '\nStudy RCPI9999', 'every script code appears in the corpus', False),
        ('missing block is caught',    'no table here at all', 'evidence block present', False),
        ('PASS+fix contradiction',     good + '\n**PASS**\n### Fix 1 — do a thing', 'PASS and a fix do not co-occur', False),
    ]
    ok = True
    for name, text, label, expect in cases:
        rep = check(text)
        got = next((o for o, l, _ in rep.rows if l == label), None)
        hit = (got is expect)
        print(f'  {"pass" if hit else "SELFTEST FAILED"}  {name:<28} expected {expect}, got {got}')
        ok &= hit

    # Real false positives observed 2026-08-19 — legitimate frames that must NOT flag.
    legit = [
        ('base scene correctly labelled',
         'Worth comparing beat-for-beat against your beats 3-12. The towel-delivery scene '
         'your arc is handing into: Anna assigns the errand as a cruel joke, Talia flinches.'),
        ('cited corpus quote about another script',
         'the eye-match is the discovery your beat 11 is built to deliver. The closest losing '
         'shape is RCPI6414: "beneath the omega everyone despised was the Luna chosen for him".'),
        ('suggested rewrite of the writer own PS',
         'Here are your beats reworked with the fixes applied. PS revised: Every Omega in the '
         'Red Moon pack knew not to ask about her dreams, until one night the dream changed.'),
    ]
    for name, text in legit:
        rep = check(good + '\n' + text, submission='Anna assigns Talia to deliver towels.')
        got = next((o for o, l, _ in rep.rows if 'attributed' in l), None)
        print(f'  {"pass" if got is True else "SELFTEST FAILED"}  {name:<28} expected True, got {got}')
        ok &= (got is True)

    sub = "Anna assigns Talia to deliver towels to Damon's room."
    line = 'Talia froze. "Right now? But... what if he\'s inside?"'
    rep = check(good + f'\nyour beat 12 reads "{line}"', submission=sub)
    got = next((o for o, l, _ in rep.rows if 'attributed' in l), None)
    print(f'  {"pass" if got is False else "SELFTEST FAILED"}  '
          f'{"real attribution bug is caught":<28} expected False, got {got}')
    ok &= (got is False)
    print('\n' + ('SELFTEST OK — the checker detects what it claims to detect'
                  if ok else 'SELFTEST FAILED — do not trust this checker'))
    return 0 if ok else 1


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('output', nargs='?')
    ap.add_argument('--submission')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if not a.output:
        ap.error('give a run-output file, or --selftest')
    sub = open(a.submission).read() if a.submission else None
    rep = check(open(a.output).read(), sub)
    rep.render('BEAT EVALUATOR — OUTPUT CHECK')
    sys.exit(1 if rep.fails() else 0)
