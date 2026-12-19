"""Check that every quote in a set of markdown files appears in its source text.

Usage:
  python3 check_quotes.py <files...> --scripts <folder>     each '### CODE' block checked against <folder>/CODE.txt
  python3 check_quotes.py <files...> --corpus <files...>    every quote checked against all the corpus files together
Quotes are text between double quotes, paired line by line, 15+ characters (12+ with --scripts); an ellipsis splits
a quote into parts, each checked. Curly quotes, dashes, markdown and spacing are normalised. Prints every miss —
open each in its source: misses from line breaks and links are not errors.
"""
import re, sys, unicodedata

def norm(t):
    t = unicodedata.normalize('NFKC', t).replace('\\', '')
    t = re.sub(r'[‘’]', "'", t); t = re.sub(r'[“”]', '"', t)
    t = t.replace('—', '-').replace('–', '-').replace('*', '')
    return re.sub(r'\s+', ' ', t).lower()

args = sys.argv[1:]
mode = '--scripts' if '--scripts' in args else '--corpus'
i = args.index(mode); files, rest = args[:i], args[i + 1:]
corpus = norm(' '.join(open(f).read() for f in rest)) if mode == '--corpus' else None
tot, miss = 0, []
for f in files:
    s = open(f).read()
    blks = re.split(r'\n(?=### )', s)[1:] if mode == '--scripts' else [s]
    for blk in blks:
        src = corpus
        if mode == '--scripts':
            code = re.match(r'### (\S+)', blk).group(1)
            src = norm(open(f'{rest[0]}/{code}.txt').read())
        for line in blk.split('\n'):
            for q in norm(line).split('"')[1::2]:
                if len(q) < (12 if mode == '--scripts' else 15): continue
                tot += 1
                parts = [p.strip(' .,!?-') for p in re.split(r'\.\.\.|…|\[|\]', q) if len(p.strip()) > 8]
                if not all(p in src for p in parts): miss.append((f.split('/')[-1], q[:110]))
print(tot, 'quotes checked;', len(miss), 'not found')
for m in miss: print('  ', m)
