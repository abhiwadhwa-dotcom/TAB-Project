"""
Deterministic self-test of the routing matrix. No model, no beats, no API.

It answers: given PERFECT answers, does the matrix identify each template uniquely,
and with how much room to spare? A matrix that cannot separate its own templates
under perfect input can never separate them under real input.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import route

FAIL = 0

def check(cond, msg):
    global FAIL
    if not cond:
        FAIL += 1
        print("   FAIL:", msg)
    return cond

for base in ("rof", "fitp"):
    q, p = route.load(base)
    weights = {x["id"]: x["weight"] for x in q["questions"]}
    names = list(p["templates"])
    print("=" * 78)
    print(f"{base.upper()}  -  {len(names)} templates")
    print("=" * 78)

    # 1. IDENTITY - each template's own profile must route to itself
    print("\n1. Identity test (perfect answers -> correct template)")
    margins = {}
    for t in names:
        prof = {k: v for k, v in p["templates"][t]["profile"].items() if v != "any"}
        r = route.route(base, prof)
        top = r["ranked"][0]
        gap = r["ranked"][0]["score"] - r["ranked"][1]["score"]
        margins[t] = gap
        ok = check(top["template"] == t, f"{t} routed to {top['template']}")
        v = r["verdict"]
        flag = "" if v == "routed" else f"  <-- verdict={v}"
        print(f"   {t:3s} -> {top['template']:3s}  score={top['score']:+.2f}  "
              f"margin={gap:+.2f}  runner-up={r['ranked'][1]['template']}{flag}")

    # 2. SEPARATION MATRIX - closest confusable pairs
    print("\n2. Closest pairs (smallest margin = hardest call)")
    for t, m in sorted(margins.items(), key=lambda x: x[1])[:3]:
        prof = {k: v for k, v in p["templates"][t]["profile"].items() if v != "any"}
        r = route.route(base, prof)
        rival = r["ranked"][1]["template"]
        sep = route.separating_questions(base, t, rival)
        doc = route.documented_tiebreak(p, t, rival)
        print(f"   {t} vs {rival}: margin {m:+.2f} | separates on {sep} | "
              f"documented in corpus: {bool(doc)}")

    # 3. LOAD-BEARING TEST - drop each question, see what breaks
    print("\n3. Which questions are load-bearing (drop one, who breaks?)")
    for qid in weights:
        broke = []
        for t in names:
            prof = {k: v for k, v in p["templates"][t]["profile"].items()
                    if v != "any" and k != qid}
            r = route.route(base, prof)
            if r["ranked"][0]["template"] != t or r["verdict"] != "routed":
                broke.append(f"{t}:{r['verdict'][:4]}")
        print(f"   drop {qid:28s} w={weights[qid]}  breaks: {broke if broke else 'nothing'}")

    # 4. NOVEL TEST - an arc matching nothing must NOT be forced into a template
    print("\n4. Novel-arc test (deliberately off-profile answers)")
    if base == "rof":
        novel = {"q1_story_content": "present", "beat1_pov": "narrator_or_retrospective",
                 "collision_in_q1": "yes_onscreen", "dual_thread_supernatural": "yes",
                 "talia_agency_to_merge": "chose", "legacy_frame": "pre_answered_promise",
                 "damon_in_q1": "absent", "origin_opening": "deathbed_handoff"}
    else:
        novel = {"q1_story_content": "present", "beat1_pov": "narrator_or_world",
                 "dual_thread_supernatural": "no", "recognition_in_q1": "yes_both_sides",
                 "supernatural_acts_on_talia": "no", "revelation_outcome": "publicly_corrupted",
                 "sylvie_position": "mid_q1", "transformation_in_q1": "no"}
    r = route.route(base, novel)
    print(f"   verdict={r['verdict']}  best={r['ranked'][0]['template']} "
          f"{r['ranked'][0]['score']:+.2f}")
    check(r["verdict"] in ("novel", "ambiguous"),
          f"off-profile arc was force-routed to {r['ranked'][0]['template']}")
    if r["verdict"] == "novel":
        print(f"   nearest={r['nearest']}  diverges_on={r['diverges_on']}")
    print()

print("=" * 78)
print("SELFTEST FAILURES:", FAIL)
sys.exit(1 if FAIL else 0)
