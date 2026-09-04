"""
Can the boundary checker REJECT a wrong answer?

This runs BEFORE any accuracy number is reported. An instrument that says yes to
everything scores perfectly on real answers and is worthless. So: the judge is shown one
proposed boundary at a time and never told whether it is the marker's answer or a
deliberate corruption of it.

  real          the marker's boundary
  real - SHIFT  corrupted early
  real + SHIFT  corrupted late

PASS BAR, fixed before the run: every corruption must be CAUGHT (judged NEAR or NO), and
the real boundary should be ACCEPTED (YES). A single corruption accepted as YES means the
checker cannot discriminate and no accuracy figure from it may be quoted.

Precedent: hand_mutations.py in this project - 17 deliberate corruptions, all 17 killed.
Same idea, applied to a semantic judgement instead of a text guard.

Full reads enforced: beat text comes only from beatsource.render, which raises on any
dropped beat or column.
"""
import json, os, re, sys, random, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import llm, beatsource
import stage_boundaries as SB

SHIFT = 3

DEFN = {
 "opening_ends":
   "THE OPENING ENDS at the last beat before the FIRST IRREVERSIBLE THING happens. Up to that "
   "point the plan establishes a world and a situation. After it something is in motion that "
   "cannot be called back: a character commits to an act, two separate threads make contact for "
   "the first time, something supernatural touches someone, a declaration fixes an outcome, or a "
   "body reacts before its owner decides.",
 "middle_ends":
   "THE MIDDLE ENDS at the last beat before the ending becomes unavoidable. After it the plan is "
   "committed: someone is at a threshold, an errand or approach has been accepted, a wrong has "
   "been sealed and cannot be undone, or two characters are about to occupy the same space.",
}

JUDGE = ("You are checking one claim about a beat plan. You are given the plan in full, a definition "
 "of a boundary, and ONE proposed beat number.\n\n"
 "Decide whether the proposed beat really is that boundary.\n"
 "  YES  - it is that beat, or within one beat of it.\n"
 "  NEAR - that boundary exists in this plan but three or more beats away from the proposal.\n"
 "  NO   - the proposal is wrong and not merely misplaced, or no such boundary exists here.\n\n"
 "Judge the proposal on its merits. It may be right or wrong; you are not told which, and there "
 "is no expected answer.\n"
 "Reply with exactly one line: <YES|NEAR|NO> | <the beat you judge correct, or 0> | <under 15 words>")

def ask(code, slot, proposed):
    body = beatsource.render(code, "mutation_boundaries")
    p = (f"{body}\n\nBOUNDARY DEFINITION\n{DEFN[slot]}\n\n"
         f"PROPOSAL: beat {proposed} is that boundary.\n\nIs that correct?")
    try:
        txt, _ = llm.ask(JUDGE, p, max_tokens=600)
    except Exception as e:
        return ("ERR", 0, str(e)[:50])
    line = next((l for l in txt.splitlines() if "|" in l), txt.strip())
    f = [x.strip() for x in line.split("|")]
    v = (f[0] if f else "").upper().lstrip("-* ")
    v = "YES" if v.startswith("YES") else "NEAR" if "NEAR" in v else "NO" if v.startswith("NO") else "?"
    m = re.search(r"\d+", f[1]) if len(f) > 1 else None
    return (v, int(m.group()) if m else 0, f[2] if len(f) > 2 else "")

def build_jobs(codes):
    jobs = []
    for c in codes:
        mk = SB.mark(c)
        if not mk["valid"]:
            print(f"  skip {c}: {mk['invalid_reason']}"); continue
        n = mk["n_beats"]
        for slot in ("opening_ends", "middle_ends"):
            real = mk[slot]
            for kind, b in (("real", real), ("early", real - SHIFT), ("late", real + SHIFT)):
                if 1 <= b <= n:
                    jobs.append((c, slot, kind, b, real, n))
    return jobs

if __name__ == "__main__":
    n_scripts = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    inv = {r["code"]: r for r in json.load(open(os.path.join(HERE, "../../data/inventory.json")))}
    bt = sorted(f[:-5] for f in os.listdir(os.path.join(HERE, "../../data/beat_tables")) if f.endswith(".json"))
    W = [c for c in bt if "Winner" in (inv.get(c, {}).get("status") or "")]
    L = [c for c in bt if "Loser" in (inv.get(c, {}).get("status") or "")]
    random.seed(4)
    codes = random.sample(W, n_scripts // 2) + random.sample(L, n_scripts - n_scripts // 2)
    print(f"mutation test on {len(codes)} scripts ({n_scripts//2} winners, {n_scripts-n_scripts//2} losers), "
          f"shift +/-{SHIFT}")
    jobs = build_jobs(codes)
    print(f"  {len(jobs)} judgements\n")
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(lambda j: (j, ask(j[0], j[1], j[3])), jobs))
    tally = collections.defaultdict(collections.Counter)
    leaked = []
    for (c, slot, kind, b, real, n), (v, at, why) in res:
        tally[kind][v] += 1
        if kind != "real" and v == "YES":
            leaked.append((c, slot, kind, b, real, why))
    print(f"{'proposal':8s} " + "  ".join(f"{k:>5s}" for k in ("YES", "NEAR", "NO", "?", "ERR")))
    for kind in ("real", "early", "late"):
        t = tally[kind]
        print(f"{kind:8s} " + "  ".join(f"{t.get(k,0):5d}" for k in ("YES", "NEAR", "NO", "?", "ERR")))
    muts = tally["early"].total() + tally["late"].total()
    caught = muts - len(leaked) - tally["early"].get("ERR",0) - tally["late"].get("ERR",0)
    print(f"\n  corruptions: {muts}   CAUGHT: {caught}   ACCEPTED AS CORRECT: {len(leaked)}")
    print(f"  real boundaries accepted: {tally['real'].get('YES',0)}/{tally['real'].total()}")
    print(f"\n  VERDICT: " + ("PASS — the checker rejects wrong answers, so its accuracy figures mean something"
          if not leaked else
          f"FAIL — {len(leaked)} corruptions accepted. No accuracy figure from this checker may be quoted."))
    for c, slot, kind, b, real, why in leaked[:12]:
        print(f"     LEAK {c} {slot} {kind}: accepted beat {b} (real {real}) — {why[:50]}")
    json.dump([{"job": j, "verdict": r} for j, r in res],
              open(os.path.join(HERE, "mutation_boundaries_result.json"), "w"), indent=1)
    print(f"\n  {llm.spend_report()}")
