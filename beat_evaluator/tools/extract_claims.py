#!/usr/bin/env python3
"""Extract attributed claims from a knowledge file, for verify_claims.py.

Attribution rule, deliberately conservative: a claim is attributed to a script
ONLY when exactly one script code appears on that line. Lines naming two or more
scripts are reported as AMBIGUOUS and skipped rather than guessed — guessing the
attribution is the very error this tool exists to catch.

Emits TSV: kind \t script \t value \t PRESENT   (i.e. "this had better be there")
"""
import re, sys, os

CODE  = re.compile(r'\b((?:RCPI|JUN)\d+)\b')
DQ    = re.compile(r'[""«]([^""»\n]{12,300})[""»]|"([^"\n]{12,300})"')
BEAT  = re.compile(r'\b[bB](?:eat)?\s?(\d{1,2})\b')
CHARS = ['Talia','Damon','Marcy','Edward','Anna','Sylvie','Nora','Caden','Maya',
         'Cassandra','James','George','Matilda','Gideon','Sera','Elias','Lena']
# words that look like quotes but are file/section names, not script text
SKIP  = re.compile(r'\.(md|json|py|csv)|^[A-Z_ ]+$|winner_templates|failure_signatures|rel_|gap_|keep_')

def main(path, out):
    rows, amb, lines = [], 0, 0
    for ln in open(path, errors='replace'):
        lines += 1
        codes = set(CODE.findall(ln))
        if len(codes) != 1:
            amb += len(codes) > 1
            continue
        code = codes.pop()
        for m in DQ.finditer(ln):
            q = (m.group(1) or m.group(2) or '').strip()
            if q and not SKIP.search(q):
                rows.append(('quote', code, q))
        for c in CHARS:
            if re.search(rf'\b{c}\b', ln):
                rows.append(('char', code, c))
        for m in BEAT.finditer(ln):
            rows.append(('beat', code, m.group(1)))
    seen, uniq = set(), []
    for r in rows:
        if r not in seen:
            seen.add(r); uniq.append(r)
    with open(out, 'w') as f:
        f.write(f"# from {os.path.basename(path)} — {lines} lines, {amb} multi-script lines skipped\n")
        for kind, code, val in uniq:
            f.write(f"{kind}\t{code}\t{val}\tPRESENT\n")
    print(f"{os.path.basename(path):42} {len(uniq):5} claims  ({amb} ambiguous lines skipped)")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
