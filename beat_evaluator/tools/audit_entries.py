#!/usr/bin/env python3
"""Audit a failure-knowledge file for claims absent from the scripts it covers.

NO ATTRIBUTION GUESSING. Scope is the entry (or the sub-group heading in force).
A quote is reported only when it appears in NONE of that scope's member scripts —
so the tool never has to decide which member a quote belonged to.

Usage: audit_entries.py <file.md> [start] [end]
"""
import json, os, re, sys, unicodedata

BT = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'
CODE = re.compile(r'\b((?:RCPI|JUN)\d+)\b')
ENTRY = re.compile(r'^#{2,3} +((?:ROF|FITP)(?: —|-| ).+)$')
SUBG = re.compile(r'^#{3,4} +Sub-group\b.*?\(([^)]*)\)', re.I)
DQ = re.compile(r'[“”"]([^“”"\n]{14,240})[“”"]')
SKIPQ = re.compile(r'\.(md|json|py|csv)\b|winner_templates|failure_signatures|^[A-Z0-9 _/+-]+$')

def norm(s):
    s = unicodedata.normalize('NFKD', s)
    for a, b in (('’',"'"),('‘',"'"),('“','"'),('”','"'),
                 ('—','-'),('–','-'),('…','...')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z0-9 ]', ' ', re.sub(r'\s+', ' ', s).lower()).strip()

_cache = {}
def table(code):
    if code not in _cache:
        p = os.path.join(BT, f'{code}.json')
        if not os.path.exists(p):
            _cache[code] = None
        else:
            d = json.load(open(p))
            b = d if isinstance(d, list) else next((d[k] for k in ('beats','beat_table','rows') if isinstance(d.get(k), list)), [])
            _cache[code] = norm(json.dumps(b, ensure_ascii=False))
    return _cache[code]

def clean(l): return re.sub(r'^[#*\s]+|[*:\s]+$', '', l).strip()

def members(block):
    on, out = False, []
    for l in block:
        c = clean(l)
        if c.upper().startswith('SCRIPTS + EVIDENCE'): on = True; continue
        if on and c.isupper() and len(c) > 3 and not c.startswith('RCPI'): break
        if on: out += CODE.findall(l)
    return sorted(set(out))

def main():
    path = sys.argv[1]
    lines = open(path, errors='replace').read().split('\n')
    lo = int(sys.argv[2]) - 1 if len(sys.argv) > 2 else 0
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else len(lines)
    idx = [i for i in range(lo, hi) if ENTRY.match(lines[i])] or [lo]
    idx.append(hi)
    tot = bad = noscope = 0
    for a, b in zip(idx, idx[1:]):
        name = clean(lines[a])[:52] if ENTRY.match(lines[a]) else os.path.basename(path)
        block = lines[a:b]
        mem = members(block)
        scope = mem
        hits = []
        for l in block:
            m = SUBG.match(l)
            if m:
                sg = CODE.findall(m.group(1))
                scope = sg if sg else mem
            inline = CODE.findall(l)
            here = inline if len(inline) == 1 else scope
            for q in DQ.finditer(l):
                s = q.group(1).strip()
                if not s or SKIPQ.search(s): continue
                tot += 1
                tabs = [t for t in (table(c) for c in here) if t]
                if not tabs: noscope += 1; continue
                ns = norm(s)
                if not any(ns in t for t in tabs):
                    bad += 1; hits.append((s, here))
        if hits:
            print(f"\n### {name}   members: {' '.join(mem) if mem else '(none)'}")
            for s, sc in hits[:40]:
                print(f"   ABSENT from {'/'.join(sc) if sc else '?'} :: {s[:120]}")
    print(f"\n{tot} quotes checked · {bad} absent from every script in scope · {noscope} unscoped")

if __name__ == '__main__':
    main()
