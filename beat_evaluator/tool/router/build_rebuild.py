"""
Assemble the evidence for rebuilding every winner shape's identifying fields.

Per shape: what ALL its scripts share, where they split, and each member's opening line.
No judgement here - this produces the table a human (or a careful writer) reasons from.
"""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
BT = os.path.join(HERE, "../../data/beat_tables")

def load():
    return [r for r in json.load(open(os.path.join(HERE, "score_run0.json"))) if r.get("answers")]

def opening(code, n=1):
    d = json.load(open(os.path.join(BT, code + ".json")))
    b = d["beats"][0]
    return (" ".join(b["what_happens"].split()), " ".join(b["underlying_emotion"].split()))

def build():
    res = load()
    out = {}
    for base in ("rof", "fitp"):
        prof = json.load(open(os.path.join(HERE, f"profiles_{base}.json")))["templates"]
        R = [r for r in res if r["base"] == base]
        qids = list(R[0]["answers"])
        for shape, meta in prof.items():
            mem = [r for r in R if r["truth"] == shape]
            if not mem: continue
            shared, split = {}, {}
            for q in qids:
                c = collections.Counter(r["answers"][q] for r in mem if r["answers"][q] != "unknown")
                if not c: continue
                if len(c) == 1:
                    shared[q] = c.most_common(1)[0][0]
                else:
                    split[q] = {v: sorted(r["code"] for r in mem if r["answers"][q] == v)
                                for v in c}
            out[f"{base}:{shape}"] = dict(
                base=base, shape=shape, name=meta["name"],
                n_scripts=len(meta["scripts"]), n_concepts=meta["concepts"],
                answered=len(mem), missing=sorted(set(meta["scripts"]) - {r["code"] for r in mem}),
                shared=shared, split=split,
                openings={r["code"]: opening(r["code"]) for r in mem})
    return out

if __name__ == "__main__":
    d = build()
    json.dump(d, open(os.path.join(HERE, "rebuild_evidence.json"), "w"), indent=1)
    print(f"{'shape':12s} {'scr':>4s} {'con':>4s} {'shared':>7s} {'split':>6s}   splits on")
    for k, v in d.items():
        print(f"{k:12s} {v['n_scripts']:4d} {v['n_concepts']:4d} {len(v['shared']):7d} {len(v['split']):6d}   "
              f"{sorted(v['split'])}")
