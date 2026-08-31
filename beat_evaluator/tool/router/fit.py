"""
Fit each shape's profile from its OWN member scripts instead of from the prose.

Why: profiles hand-derived from the template prose encode what the corpus SAYS a shape is.
Measured 2026-08-30, that disagrees with what its member scripts actually contain - e.g. all
three T3 scripts read as Damon-POV at beat 1 while the hand profile said Talia, so all three
routed to T1. Fitting from members closes that gap.

Honesty: fitting on all 58 and scoring on the same 58 would be meaningless. Every number
below is LEAVE-ONE-OUT - each script is routed against a profile built only from the OTHER
members of its shape, so it never contributes to the profile it is judged by.
"""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import route

MODE_MIN = 0.60   # below this level of member agreement the cell is unconstrained ("any")

def fit(rows, qids, exclude=None):
    """rows: [(template, answers)] -> {template: {qid: value}}"""
    by = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for t, a, code in rows:
        if code == exclude: continue
        for q, v in a.items():
            if v != "unknown": by[t][q][v] += 1
    prof = {}
    for t in by:
        cells = {}
        for q in qids:
            c = by[t][q]
            if not c: cells[q] = "any"; continue
            top, n = c.most_common(1)[0]
            cells[q] = top if n / sum(c.values()) >= MODE_MIN else "any"
        prof[t] = cells
    return prof

def unanimous_hard(rows, qids):
    """A cell is a hard constraint only where every member of that shape agrees on it
    AND no other shape's members agree on a different value with the same unanimity."""
    by = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for t, a, code in rows:
        for q, v in a.items():
            if v != "unknown": by[t][q][v] += 1
    hard = set()
    for q in qids:
        unan = {t: by[t][q].most_common(1)[0][0] for t in by
                if by[t][q] and by[t][q].most_common(1)[0][1] == sum(by[t][q].values())}
        if len(set(unan.values())) > 1: hard.add(q)
    return hard
