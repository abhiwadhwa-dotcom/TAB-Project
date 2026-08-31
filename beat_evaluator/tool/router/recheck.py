"""
Recheck each shape's written description against the scripts filed under it.

For every shape x routing question, compare what the DESCRIPTION claims (the hand-derived
profile, read from the template prose) against what the SCRIPTS contain (the blind
classifier's reading of each member's beat table). Report every disagreement, with the
member vote, so a human can decide which side is right.

This does not edit anything. It produces evidence.
"""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))

def load():
    res = [r for r in json.load(open(os.path.join(HERE, "score_run0.json"))) if r.get("answers")]
    return res

def votes(res, base):
    R = [r for r in res if r["base"] == base]
    by = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for r in R:
        for q, v in r["answers"].items():
            by[r["truth"]][q][v] += 1
    return by, R

def report(base):
    res = load()
    by, R = votes(res, base)
    hand = json.load(open(os.path.join(HERE, f"profiles_{base}.json")))["templates"]
    qs = json.load(open(os.path.join(HERE, f"questions_{base}.json")))["questions"]
    qids = [q["id"] for q in qs]
    rows = []
    for t in sorted(hand):
        n_scripts = len([r for r in R if r["truth"] == t])
        for q in qids:
            claim = hand[t]["profile"][q]
            c = by[t][q]
            if not c: continue
            known = collections.Counter({k: v for k, v in c.items() if k != "unknown"})
            if not known: continue
            top, n = known.most_common(1)[0]
            tot = sum(known.values())
            supports = known.get(claim, 0) if claim != "any" else tot
            rows.append(dict(shape=t, question=q, claim=claim, scripts_say=top,
                             agree=n, of=tot, claim_support=supports, n_scripts=n_scripts,
                             spread=dict(known.most_common()),
                             disagrees=(claim != "any" and supports < tot / 2)))
    return rows

if __name__ == "__main__":
    for base in ("rof", "fitp"):
        rows = report(base)
        bad = [r for r in rows if r["disagrees"]]
        print(f"\n{'='*100}\n{base.upper()}   {len(bad)} of {len(rows)} description claims are contradicted "
              f"by a majority of that shape's own scripts")
        print(f"\n  {'shape':6s} {'question':28s} {'description says':22s} {'scripts say':22s} support")
        for r in sorted(bad, key=lambda x: (x["shape"], x["question"])):
            print(f"  {r['shape']:6s} {r['question']:28s} {r['claim'][:21]:22s} "
                  f"{r['scripts_say'][:21]:22s} {r['claim_support']}/{r['of']}")
        json.dump(rows, open(os.path.join(HERE, f"recheck_{base}.json"), "w"), indent=1)
