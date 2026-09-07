"""
DOES ANY TRAIT OF A CURVE TRACK COST PER INSTALL? — the measurement, with its controls.

Abhi's question, and it is the one that decides this: many scripts have good CPI and they do not
share a curve, so "follow the winning curve" would be false. The test is therefore not what the
cheap scripts LOOK like. It is what they AGREE ON.

A trait earns the right to produce a verdict only if BOTH hold:
  1. the cheap scripts converge on it — their middle half occupies a narrow part of the range;
  2. the expensive scripts fall outside that band more often than chance would put them there.

THREE CONTROLS RUN FIRST and are printed with the real traits, unlabelled in the same table:
  * PLANTED     a trait built from CPI itself. It MUST pass. If it does not, the test is too
                strict and a real signal would be thrown away.
  * RANDOM      a trait drawn from noise. It MUST fail. If it passes, the test is too loose.
  * BEAT COUNT  how many beats the script has — nothing to do with the curve. Reported for
                interest: if this separates, the traits below may only be measuring length.

Every trait is also given a permutation p-value: the cost figures are shuffled 2000 times and we
count how often the trait separates that well by luck alone.
"""
import json, os, random, statistics as st

SP = os.path.dirname(os.path.abspath(__file__))
CUR = json.load(open(f'{SP}/corpus_curves.json'))
CPI = json.load(open(f'{SP}/cpi.json'))
KEEP = json.load(open(f'{SP}/keep.json'))
random.seed(20260907)


def features(rows, n):
    L = [r['listener'] for r in rows]
    C = [r['character'] for r in rows]
    T = [r['turn'] for r in rows]
    n = len(rows) or 1

    def longest(seq, val):
        best = cur = 0
        for x in seq:
            cur = cur + 1 if x == val else 0
            best = max(best, cur)
        return best

    turns = [i for i, t in enumerate(T) if t]
    f = {
        'listener leans in (share of beats)':      L.count('rising') / n,
        'listener slackens (share of beats)':      L.count('falling') / n,
        'listener holds (share of beats)':         L.count('holding') / n,
        'longest slackening run (beats)':          longest(L, 'falling'),
        'longest holding run (beats)':             longest(L, 'holding'),
        'longest run without leaning in (beats)':  longest([x != 'rising' for x in L], True),
        'character opens up (share of beats)':     C.count('widening') / n,
        'character closes down (share of beats)':  C.count('narrowing') / n,
        'longest closing-down run (beats)':        longest(C, 'narrowing'),
        'number of turns':                         len(turns),
        'turns per beat':                          len(turns) / n,
        'how far in the first turn falls':         (turns[0] / n) if turns else 1.0,
        'how far in the last turn falls':          (turns[-1] / n) if turns else 0.0,
        'longest stretch with no turn (beats)':    longest(T, False),
        'ends leaning in':                         1.0 if L and L[-1] == 'rising' else 0.0,
        'opens leaning in':                        1.0 if L and L[0] == 'rising' else 0.0,
        'listener leans in while character closes': sum(
            1 for a, b in zip(L, C) if a == 'rising' and b == 'narrowing') / n,
    }
    return f


def build():
    data = {}
    for c in KEEP:
        rows = CUR[c]['rows']
        if not rows:
            continue
        f = features(rows, CUR[c]['beats'])
        f['BEAT COUNT (control)'] = len(rows)
        f['PLANTED (control)'] = -CPI[c] + random.gauss(0, 0.05)
        f['RANDOM (control)'] = random.random()
        data[c] = f
    return data


def separation(vals_cheap, vals_exp):
    """How far outside the cheap band the expensive scripts sit, and how tight that band is."""
    if len(vals_cheap) < 5 or len(vals_exp) < 5:
        return None
    lo, hi = st.quantiles(vals_cheap, n=4)[0], st.quantiles(vals_cheap, n=4)[2]
    allv = vals_cheap + vals_exp
    span = (max(allv) - min(allv)) or 1e-9
    tight = 1.0 - (hi - lo) / span                 # 1.0 = cheap scripts all agree
    outside = sum(1 for v in vals_exp if v < lo or v > hi) / len(vals_exp)
    return tight, outside, lo, hi


def main():
    data = build()
    codes = sorted(data)
    ranked = sorted(codes, key=lambda c: CPI[c])
    k = len(ranked) // 3
    cheap, exp = ranked[:k], ranked[-k:]
    print(f'{len(codes)} scripts with a trustworthy cost figure and a full curve')
    print(f'  cheapest third  : {len(cheap)} scripts, CPI {CPI[cheap[0]]:.2f}-{CPI[cheap[-1]]:.2f}')
    print(f'  dearest third   : {len(exp)} scripts, CPI {CPI[exp[0]]:.2f}-{CPI[exp[-1]]:.2f}\n')

    names = list(next(iter(data.values())))
    rows = []
    for f in names:
        vc = [data[c][f] for c in cheap]
        ve = [data[c][f] for c in exp]
        r = separation(vc, ve)
        if not r:
            continue
        tight, outside, lo, hi = r
        # PERMUTATION: shuffle who is cheap and who is dear, 2000 times.
        allv = [data[c][f] for c in codes]
        beat = 0
        for _ in range(2000):
            random.shuffle(allv)
            s = separation(allv[:len(vc)], allv[-len(ve):])
            if s and s[1] >= outside:
                beat += 1
        rows.append((outside, tight, f, lo, hi, beat / 2000))

    print(f'{"trait":<44}{"cheap agree":>12}{"dear outside":>14}{"by luck":>10}')
    for outside, tight, f, lo, hi, p in sorted(rows, reverse=True):
        flag = '  <= EARNS A VERDICT' if (tight >= 0.5 and outside >= 0.40 and p <= 0.05) else ''
        print(f'  {f:<42}{tight:>11.0%}{outside:>13.0%}{p:>10.1%}{flag}')
        if flag:
            print(f'    {"":<42}cheap scripts sit between {lo:.2f} and {hi:.2f}')


if __name__ == '__main__':
    main()
