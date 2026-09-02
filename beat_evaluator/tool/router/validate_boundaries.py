"""
Known-answer check on the boundary marker.

The marker never sees a shape. But for 58 scripts the corpus records the shape, and every shape
states its own STAGE TRANSITION SIGNAL - what event ends its Opening and its Midpoint. So:

    the marker says the Opening ends at beat N.
    the shape says the Opening ends when <signal>.
    does the beat AFTER N show that signal?

A second, independent judge answers yes/no/unclear. It is shown the beats, the signal and the
marked boundary - never the marker's reasoning, so it cannot simply agree with it.

If this does not clear well, the marker is not usable and the 128-script run must not happen.
"""
import json, os, re, sys, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, ".."))
import llm, stage_boundaries as SB
import audit_templates as A
KB = os.path.join(HERE, "../../model/knowledge_base")
BT = os.path.join(HERE, "../../data/beat_tables")

def signals():
    """{(base, shape): {'Opening': text, 'Midpoint': text}} straight from the corpus."""
    out = {}
    for kind, path in (("rof", "rof_winner_templates.md"), ("fitp", "fitp_winner_templates.md")):
        for t, body in A.split_templates(os.path.join(KB, path), kind).items():
            key = (kind, t.replace("Template ", "").replace("FITP-", ""))
            d = {}
            for stage in ("Opening", "Midpoint"):
                m = re.search(rf'^#{{0,4}}\s*\**{stage} Stage', body, re.M)
                if not m: continue
                nxt = re.search(r'^#{0,4}\s*\**(Opening|Midpoint|Pre-merge) Stage', body[m.end():], re.M)
                seg = body[m.end(): m.end() + (nxt.start() if nxt else 20000)]
                s = re.search(r'\**STAGE TRANSITION SIGNAL\**:?\s*(.{0,420})', seg, re.S)
                if s: d[stage] = " ".join(s.group(1).split()).lstrip("* ")
            out[key] = d
    return out

def truth():
    t = {}
    for base in ("rof", "fitp"):
        p = json.load(open(os.path.join(HERE, f"profiles_{base}.json")))["templates"]
        for shape, v in p["templates"].items() if "templates" in p else p.items():
            for c in v["scripts"]: t[c] = (base, shape)
    return t

JUDGE = ("You are checking one factual claim about a beat plan. You are shown the plan, a described "
 "transition event, and a beat number that was proposed as the LAST beat before that event.\n\n"
 "Answer whether the event actually occurs at or immediately after that beat.\n"
 "- YES: the event occurs in the beat right after the proposed one, or within one beat of it.\n"
 "- NEAR: the event occurs, but three or more beats away from where it was placed.\n"
 "- NO: the event does not occur in this plan at all, or occurs on the wrong side entirely.\n"
 "Reply with exactly one line: <YES|NEAR|NO> | <beat where the event actually occurs, or 0> | "
 "<under 15 words>")

def check(code, base, shape, sig, marked):
    beats = json.load(open(os.path.join(BT, code + ".json")))["beats"]
    out = {}
    for stage, slot in (("Opening", "opening_ends"), ("Midpoint", "middle_ends")):
        if stage not in sig or not marked.get(slot):
            out[stage] = ("SKIP", 0, "no signal recorded" if stage not in sig else "not marked")
            continue
        L = ["BEAT PLAN:"]
        for i, b in enumerate(beats, 1):
            L.append(f"{i}. {b.get('what_happens','')}")
        L += ["", f"TRANSITION EVENT: {sig[stage][:400]}", "",
              f"PROPOSED: beat {marked[slot]} is the last beat before that event.",
              "Does that event occur at or immediately after beat %d?" % marked[slot]]
        try:
            txt, _ = llm.ask(JUDGE, "\n".join(L), max_tokens=1200)
        except Exception as e:
            out[stage] = ("ERR", 0, str(e)[:60]); continue
        line = next((l for l in txt.splitlines() if "|" in l), "")
        p = [x.strip() for x in line.split("|")]
        v = p[0].upper().lstrip("-* ") if p else "?"
        v = "YES" if "YES" in v else "NEAR" if "NEAR" in v else "NO" if "NO" in v else "?"
        m = re.search(r"\d+", p[1]) if len(p) > 1 else None
        out[stage] = (v, int(m.group()) if m else 0, p[2] if len(p) > 2 else "")
    return code, out

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    SIG, T = signals(), truth()
    codes = [c for c in sorted(T) if os.path.exists(os.path.join(BT, c + ".json"))][:n]
    jobs = []
    for c in codes:
        base, shape = T[c]
        jobs.append((c, base, shape, SIG.get((base, shape), {}), SB.mark(c)))
    with ThreadPoolExecutor(5) as ex:
        res = list(ex.map(lambda j: check(*j), jobs))
    tally = collections.Counter()
    print(f"{'script':11s} {'shape':7s} {'Opening':22s} {'Midpoint':22s}")
    for code, out in res:
        base, shape = T[code]
        cells = []
        for stage in ("Opening", "Midpoint"):
            v, at, why = out[stage]; tally[v] += 1
            cells.append(f"{v:5s} (actual {at:2d})")
        print(f"{code:11s} {base[:4]}:{shape:3s} {cells[0]:22s} {cells[1]:22s}")
    tot = sum(tally.values())
    print(f"\n  {dict(tally)}   YES+NEAR = {(tally['YES']+tally['NEAR'])/tot:.0%} of {tot} checks")
    print(f"  {llm.spend_report()}")
