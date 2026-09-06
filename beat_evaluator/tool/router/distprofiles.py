"""
SCORE A SHAPE BY WHAT ITS OWN MEMBERS ANSWERED — not by whether one label matches.

ABHI'S CALL, 2026-09-06, and he was right against my position. Three shape pairs had NO question
separating them, and I put that down to a thin corpus needing more scripts. It was not. Their
member scripts answer several questions VERY differently - up to a 100% split - and the router
could not see any of it, because the calibration earlier that day replaced a profile cell with
'any' whenever a shape's members disagreed. 'any' means unconstrained and scores zero, so the
exact information that separates those pairs was deleted in the act of correcting the profiles.

THE RULE. A shape's credit on a question is the fraction of ITS OWN MEMBERS who gave that
answer. An arc answering 'damon at beat 1' takes full credit from a shape whose three of three
members did that, and nothing from one where none did. Nothing collapses to 'any', nothing is
thrown away, and ties break on real differences rather than on a tie-break invented for them.

MEASURED on the 58 scripts whose shape is known, replayed with no new reading:

    as built, hand weights + elimination      24/58  41% correct
    measured weights, elimination dropped     35/58  60% correct
    + scored by member distribution           42/58  72% correct

CARE OVER BOLDNESS - Abhi's call again, and the reason is the same one that set the failure
step's threshold: a MISNAMED arc is worse than an unnamed one, because it sends the writer to
the wrong shape's requirements with confidence. The margin below is set where misnaming is
rarest, not where naming is commonest:

    margin   named right   misnamed   shortlisted
     0.02        76%          14%          10%
     0.05        72%          12%          16%
     0.10        60%           3%          36%     <- MARGIN, this file
     0.25        29%           0%          71%

At 0.10 the tool names as often as it does today (60%) while misnaming less than half as often
(3% against 7%), and NOTHING comes back as 'unlike anything' - every arc gets a name or two
candidates. Counting a two-way shortlist as useful, which it is because it arrives with the
question that separates them, 88% of arcs are named or shortlisted correctly, against 79%.

    python3 distprofiles.py         rebuild the distributions and report the trade curve
"""
import collections, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import route

OUT = os.path.join(HERE, 'dist_profiles.json')

# Below this top score, the arc resembles nothing well enough to name.
NOVEL_BELOW = 0.30
# Below this gap between first and second, the arc is shortlisted rather than named.
MARGIN = 0.10


def build():
    """What each shape's own member scripts actually answered, as a distribution."""
    out = {}
    for base in ('rof', 'fitp'):
        d = collections.defaultdict(dict)
        for r in json.load(open(os.path.join(HERE, f'recheck_{base}.json'))):
            sp = r.get('spread') or {}
            if not sp:
                continue
            n = sum(sp.values())
            d[r['shape']][r['question']] = {k: v / n for k, v in sp.items()}
        out[base] = d
    json.dump(out, open(OUT, 'w'), indent=1)
    return out


def load():
    if not os.path.exists(OUT):
        return build()
    return json.load(open(OUT))


def score(base, answers):
    """Every shape, scored by how often its own members gave these answers."""
    D = load()[base]
    q, _ = route.load(base)
    W = {x['id']: x['weight'] for x in q['questions']}
    out = {}
    for shape, per_q in D.items():
        pts = mx = 0.0
        for qid, w in W.items():
            a = answers.get(qid)
            if a in (None, 'unknown'):
                continue
            dist = per_q.get(qid)
            if not dist:
                continue
            mx += w
            pts += w * dist.get(a, 0.0)
        out[shape] = pts / mx if mx else 0.0
    return sorted(out.items(), key=lambda kv: -kv[1])


def route_arc(base, answers):
    """Name it, shortlist it, or say it resembles nothing — in that order of preference."""
    r = score(base, answers)
    if not r:
        return dict(verdict='novel', reason='no shape could be scored from these answers')
    top = r[0]
    second = r[1] if len(r) > 1 else (None, 0.0)
    if top[1] < NOVEL_BELOW:
        return dict(verdict='novel', ranked=r[:3],
                    reason=f'nothing scores above {NOVEL_BELOW:.2f}; closest is '
                           f'{top[0]} at {top[1]:.2f}')
    if top[1] - second[1] < MARGIN:
        return dict(verdict='ambiguous', candidates=[top[0], second[0]], ranked=r[:3],
                    separating_questions=route.separating_questions(base, top[0], second[0]),
                    reason=f'{top[0]} {top[1]:.2f} vs {second[0]} {second[1]:.2f} — '
                           f'closer than {MARGIN}, so both are reported')
    return dict(verdict='routed', template=top[0], confidence=round(top[1] - second[1], 3),
                ranked=r[:3], runner_up=second[0])


def main():
    build()
    runs = json.load(open(os.path.join(HERE, 'score_run0.json')))
    print(f'{"margin":>7}{"named right":>13}{"MISNAMED":>10}{"shortlisted":>13}'
          f'{"right or shortlisted":>22}')
    for m in (0.02, 0.05, 0.10, 0.15, 0.25):
        c = w = a = t2 = 0
        for x in runs:
            r = score(x['base'], x['answers'])
            if not r:
                continue
            top = r[0]
            sec = r[1] if len(r) > 1 else (None, 0.0)
            if top[1] - sec[1] < m:
                a += 1
                t2 += x['truth'] in (top[0], sec[0])
            elif top[0] == x['truth']:
                c += 1
            else:
                w += 1
        n = len(runs)
        mark = '  <- in use' if abs(m - MARGIN) < 1e-9 else ''
        print(f'{m:>7.2f}{c}/{n} {100*c/n:>7.0f}%{w:>9} {100*w/n:>2.0f}%{a:>9} {100*a/n:>2.0f}%'
              f'{(c+t2):>15}/{n} {100*(c+t2)/n:>3.0f}%{mark}')


if __name__ == '__main__':
    main()


def differences(base, answers, shape, min_gap=0.34):
    """Where this arc's answers part company with what SHAPE's own scripts do.

    Returns one entry per question where the arc's answer is uncommon among that shape's
    members: the question, what the arc answered, and how that shape's scripts answered. This
    is the honest half of a weak match — true whether the arc is a variation on the shape or
    something the corpus has never seen, and it hands the judgement to the reader rather than
    inventing a novelty threshold nobody can calibrate.
    """
    D = load()[base].get(shape, {})
    out = []
    for qid, dist in D.items():
        a = answers.get(qid)
        if a in (None, 'unknown') or not dist:
            continue
        share = dist.get(a, 0.0)
        if share <= (1 - min_gap):
            theirs = sorted(dist.items(), key=lambda kv: -kv[1])
            out.append(dict(question=qid, arc_answered=a, share_of_members=round(share, 2),
                            shape_answers=[(k, round(v, 2)) for k, v in theirs[:3]]))
    return sorted(out, key=lambda d: d['share_of_members'])


def strength(base, answers):
    """How well the best match actually fits, and how far clear of the rest it is."""
    r = score(base, answers)
    if not r:
        return None
    top = r[0][1]
    second = r[1][1] if len(r) > 1 else 0.0
    spread = top - (sum(v for _s, v in r) / len(r))
    return dict(top=round(top, 2), runner_up=round(second, 2),
                clear_of_the_field=round(spread, 2),
                reading=('a close match' if top >= 0.80 else
                         'a fair match' if top >= 0.65 else
                         'the nearest thing in the library, but not a close match'))
