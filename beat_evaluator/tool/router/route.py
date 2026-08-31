"""
Beat Evaluator - template router.

Design contract (do not violate):
  1. This module decides WHICH template an arc is. It never decides whether the arc is good.
  2. It reads only questions_*.json and profiles_*.json. It never reads a CHARACTER ARC or
     LISTENER ARC cell, a merge target, or a failure signature. That separation is what stops
     routing data from contaminating grading data (see architecture.md L1500).
  3. Given the same answers it returns the same result, every time. The only non-deterministic
     part of the system is the classifier that produces the answers.

Scoring is a weighted profile match across ALL templates - never a short-circuit decision tree.
A tree cannot express "this arc matches two templates", which is a real and common case.
"""
import json, os
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))

# TIE_MARGIN is DERIVED: selftest.py measures the tightest true identity margin in the
# matrix (ROF D-vs-G = 0.23, FITP T2-vs-T5 = 0.25). The margin must sit below that, or a
# correct route would be reported ambiguous. 0.15 leaves headroom. Re-run selftest.py after
# any profile edit; if the tightest margin drops below 0.15 this value must drop with it.
TIE_MARGIN      = 0.15

# NOT YET CALIBRATED. Provisional. Cannot be set from the matrix alone - it needs the score
# distribution of real classifier output on the 58 known scripts, which requires a live run.
# Until that run happens this value is a guess and any 'novel' verdict it produces is
# provisional. calibrate.py sets it from measured data and rewrites this line.
NOVEL_THRESHOLD = 0.40

MIN_COVERAGE    = 0.60   # fraction of routing weight actually answerable from the beats


def load(base):
    q = json.load(open(os.path.join(HERE, f"questions_{base}.json")))
    p = json.load(open(os.path.join(HERE, f"profiles_{base}.json")))
    return q, p


def score_one(answers, profile, weights):
    """Return (score in -1..1, answered_weight, per-question detail)."""
    pts = mx = 0
    detail = []
    for qid, expected in profile.items():
        w = weights[qid]
        if expected == "any":
            detail.append((qid, expected, answers.get(qid), "not_constrained", 0))
            continue
        a = answers.get(qid)
        if a in (None, "unknown"):
            detail.append((qid, expected, a, "unanswered", 0))
            continue
        mx += w
        if a == expected:
            pts += w
            detail.append((qid, expected, a, "match", +w))
        else:
            pts -= w
            detail.append((qid, expected, a, "mismatch", -w))
    return (pts / mx if mx else 0.0), mx, detail


def separating_questions(base, t1, t2):
    """Which questions would tell these two templates apart? Computed, not hand-listed."""
    _, p = load(base)
    a, b = p["templates"][t1]["profile"], p["templates"][t2]["profile"]
    return [q for q in a if a[q] != "any" and b[q] != "any" and a[q] != b[q]]


def documented_tiebreak(p, t1, t2):
    for amb in p.get("documented_ambiguities", []):
        if set(amb["pair"]) == {t1, t2}:
            return amb
    return None


def route(base, answers):
    q, p = load(base)
    weights = {x["id"]: x["weight"] for x in q["questions"]}
    total_w = sum(weights.values())

    # HARD CONSTRAINTS. The corpus states four columns each separate one template from all
    # others on that column alone. Weighting alone is not enough: a rival can match everything
    # else and out-score the true template despite failing the one column that defines it
    # (measured 2026-08-30 - a Damon-POV arc scored C at 0.67 against F at 0.73). So a
    # mismatch on a decisive question ELIMINATES that template rather than merely penalising it.
    hard = [x["id"] for x in q["questions"] if x.get("hard")]
    eliminated = {}
    for name, t in p["templates"].items():
        for h in hard:
            exp, got = t["profile"].get(h), answers.get(h)
            if exp not in ("any", None) and got not in (None, "unknown") and got != exp:
                eliminated[name] = f"{h}={got} but this shape requires {exp}"
                break

    ranked = []
    for name, t in p["templates"].items():
        if name in eliminated:
            continue
        s, aw, detail = score_one(answers, t["profile"], weights)
        ranked.append({"template": name, "name": t["name"], "score": round(s, 3),
                       "answered_weight": aw, "concepts": t["concepts"],
                       "detail": detail,
                       "heterogeneity_warning": t.get("heterogeneity_warning")})
    ranked.sort(key=lambda r: -r["score"])

    answered_w = sum(weights[k] for k, v in answers.items()
                     if k in weights and v not in (None, "unknown"))
    coverage = answered_w / total_w

    out = {"base": base, "ranked": ranked, "coverage": round(coverage, 3),
           "answers": answers, "eliminated": eliminated}

    if not ranked:
        out.update(verdict="novel", reason="every shape was eliminated on a decisive question",
                   nearest=None, diverges_on=hard)
        return out
    if len(ranked) == 1:
        out.update(verdict="routed", template=ranked[0]["template"], confidence=1.0,
                   matched_on=[d[0] for d in ranked[0]["detail"] if d[3] == "match"],
                   reason="the only shape not eliminated on a decisive question")
        return out

    if coverage < MIN_COVERAGE:
        unanswered = [k for k in weights if answers.get(k) in (None, "unknown")]
        out.update(verdict="insufficient_input",
                   reason=f"only {coverage:.0%} of routing weight was answerable from these beats",
                   missing=unanswered)
        return out

    top, second = ranked[0], ranked[1]

    if top["score"] < NOVEL_THRESHOLD:
        # A genuine novel arc. Say what it is UNLIKE, which is real information.
        nearest = ranked[0]
        unlike = [d[0] for d in nearest["detail"] if d[3] == "mismatch"]
        out.update(verdict="novel",
                   reason=(f"no template scores above {NOVEL_THRESHOLD:.2f}; "
                           f"nearest is {nearest['template']} at {nearest['score']:.2f}"),
                   nearest=nearest["template"],
                   diverges_on=unlike)
        return out

    if top["score"] - second["score"] < TIE_MARGIN:
        pair = (top["template"], second["template"])
        amb = documented_tiebreak(p, *pair)
        out.update(verdict="ambiguous",
                   candidates=[top["template"], second["template"]],
                   reason=(f"{top['template']} {top['score']:.2f} vs "
                           f"{second['template']} {second['score']:.2f} - within {TIE_MARGIN}"),
                   separating_questions=separating_questions(base, *pair),
                   documented=bool(amb),
                   tiebreak=(amb["tiebreak_question"] if amb else
                             "Not a documented ambiguity. Resolve on the separating questions above."))
        return out

    out.update(verdict="routed", template=top["template"],
               confidence=round(top["score"] - second["score"], 3),
               matched_on=[d[0] for d in top["detail"] if d[3] == "match"])
    if top.get("heterogeneity_warning"):
        out["caveat"] = top["heterogeneity_warning"]
    return out


if __name__ == "__main__":
    import sys
    print(json.dumps(route(sys.argv[1], json.loads(sys.argv[2])), indent=2))
