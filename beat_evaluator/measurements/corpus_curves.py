"""Read the beat-by-beat curve of every corpus script, using the SAME reader the tool runs on a
writer's submission. Nothing is analysed here — this only produces the readings, so the analysis
that follows is looking at exactly what a writer's arc is measured with."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/tool'
SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import curve

BT = os.path.join(HERE, '..', 'data', 'beat_tables')
OUT = os.path.join(SP, 'corpus_curves.json')


def one(code):
    try:
        rows, missing = curve.read(code, 'corpus_curve')
        return code, dict(rows=[r for r in rows if r], missing=missing,
                          beats=len(rows), error='')
    except Exception as e:
        return code, dict(rows=[], missing=[], beats=0, error=f'{type(e).__name__}: {e}'[:120])


def main():
    codes = sorted(f[:-5] for f in os.listdir(BT)
                   if f.endswith('.json') and f.startswith('RCPI'))
    done = json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo = [c for c in codes if c not in done or not done[c].get('rows')]
    print(f'{len(codes)} corpus scripts; {len(todo)} still to read', flush=True)
    n = 0
    with ThreadPoolExecutor(max_workers=6) as ex:
        for code, r in ex.map(one, todo):
            done[code] = r
            n += 1
            mark = (f'{len(r["rows"])}/{r["beats"]} judged' if not r['error'] else r['error'])
            print(f'  [{n:>3}/{len(todo)}] {code:<10} {mark}', flush=True)
            if n % 10 == 0:
                json.dump(done, open(OUT, 'w'))
    json.dump(done, open(OUT, 'w'), indent=1)
    ok = sum(1 for v in done.values() if v.get('rows'))
    print(f'\n  {ok} of {len(codes)} scripts have a curve; saved to {OUT}')


if __name__ == '__main__':
    main()
