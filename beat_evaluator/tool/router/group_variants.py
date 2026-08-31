"""
Propose variant groups inside each shape, mechanically, then test whether the tool
could tell them apart. Grouping is by answer signature on the questions the shape's
members disagree about - scripts that answer the same way are one group.

Naming the groups needs a human read of the openings; that is deliberately not done here.
"""
import json, os, collections, itertools
HERE = os.path.dirname(os.path.abspath(__file__))

ev = json.load(open(os.path.join(HERE, "rebuild_evidence.json")))
res = {r["code"]: r for r in json.load(open(os.path.join(HERE, "score_run0.json"))) if r.get("answers")}

def groups_for(v):
    """Cluster members by their signature on the split questions."""
    split_q = sorted(v["split"])
    if not split_q: return {"single group": sorted(v["openings"])}
    sig = collections.defaultdict(list)
    for code in sorted(v["openings"]):
        a = res[code]["answers"]
        sig[tuple(a.get(q, "unknown") for q in split_q)].append(code)
    return {f"G{i+1}": codes for i, (s, codes) in
            enumerate(sorted(sig.items(), key=lambda x: -len(x[1])))}, split_q

def separable(groups, qids):
    """Smallest question set that gives every group a unique signature."""
    for n in (1, 2, 3):
        for combo in itertools.combinations(qids, n):
            seen = {}
            clash = False
            for g, codes in groups.items():
                sigs = {tuple(res[c]["answers"].get(q, "unknown") for q in combo) for c in codes}
                for s in sigs:
                    if seen.get(s, g) != g: clash = True
                    seen[s] = g
                if clash: break
            if not clash: return combo
    return None

print(f"{'shape':10s} {'scr':>4s} {'groups':>7s}  {'sizes':<16s} separable by")
rows = {}
for key, v in ev.items():
    g = groups_for(v)
    if isinstance(g, dict): groups, split_q = g, []
    else: groups, split_q = g
    qids = list(res[next(iter(v['openings']))]["answers"])
    sep = separable(groups, qids) if len(groups) > 1 else ("n/a",)
    sizes = "/".join(str(len(c)) for c in groups.values())
    rows[key] = dict(groups=groups, split_q=split_q, separator=list(sep) if sep else None)
    print(f"{key:10s} {v['n_scripts']:4d} {len(groups):7d}  {sizes:<16s} "
          f"{list(sep) if sep else 'NOT SEPARABLE'}")
json.dump(rows, open(os.path.join(HERE, "variant_groups.json"), "w"), indent=1)
