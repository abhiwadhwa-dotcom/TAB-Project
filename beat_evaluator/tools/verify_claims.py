#!/usr/bin/env python3
"""Verify that a claim about a script is actually in that script's beat table.

Three checks, matching the three fabrication types found on 2026-09-14:
  quote  — a quoted string attributed to a script that does not contain it
  char   — a named character prescribed for a script they do not appear in
  beat   — a beat index cited that does not exist in the script

Usage:  verify_claims.py <claims.tsv>
        claims.tsv lines:  <kind>\t<script>\t<value>\t<expected: PRESENT|ABSENT>
"""
import json, sys, os, re, unicodedata

BT = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'

def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = s.replace('’', "'").replace('‘', "'")
    s = s.replace('“', '"').replace('”', '"')
    s = s.replace('—', '-').replace('–', '-')
    return re.sub(r'\s+', ' ', s).strip().lower()

def load(code):
    p = os.path.join(BT, f'{code}.json')
    if not os.path.exists(p):
        return None
    return json.load(open(p))

def beats(d):
    if isinstance(d, list): return d
    for k in ('beats', 'beat_table', 'rows', 'table'):
        if isinstance(d, dict) and isinstance(d.get(k), list): return d[k]
    return []

def blob(code):
    d = load(code)
    if d is None: return None, 0
    b = beats(d)
    return norm(json.dumps(b, ensure_ascii=False)), len(b)

def check(kind, code, value):
    text, n = blob(code)
    if text is None: return 'NO_TABLE', f'{code}.json not found'
    if kind == 'beat':
        try: i = int(value)
        except ValueError: return 'BAD_INPUT', value
        return ('PRESENT' if 1 <= i <= n else 'ABSENT'), f'{n} beats in table'
    return ('PRESENT' if norm(value) in text else 'ABSENT'), f'{n} beats searched'

def main():
    rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
    hits = misses = 0
    print(f"{'kind':6} {'script':10} {'got':8} {'want':8} {'ok':3}  detail / value")
    for kind, code, value, want in rows:
        got, detail = check(kind, code, value)
        ok = (got == want)
        hits += ok; misses += (not ok)
        flag = 'OK ' if ok else '** '
        print(f"{kind:6} {code:10} {got:8} {want:8} {flag}  {detail} | {value[:58]}")
    print(f"\nharness agreed with the known answer on {hits}/{hits+misses}")
    return 0 if misses == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
