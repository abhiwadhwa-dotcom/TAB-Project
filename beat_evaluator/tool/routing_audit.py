#!/usr/bin/env python3
"""
Corpus field-routing audit — is every field in the 15 story files routed to an output?

WHY THIS EXISTS
    architecture.md §4F carried the line "Verified 2026-08-20 by parsing every ALL-CAPS
    heading in the fifteen story files: 57 evaluable headings, 57 routed, 0 unrouted."
    That parse was run once in conversation and never saved, so it could not be re-run —
    and its method was the defect. These field headings are NOT all-caps:

        Opening Stage Wrong Move 1:                                  (rof winner templates)
        **Opening — wrong move 1 (letting Talia notice she was seen):**  (fitp)
        Entry:  /  Progression:  /  Exit:                             (both)

    204 blocks were invisible to it. The audit verified its own parser, not the corpus.
    This script replaces that claim with something that runs every session.

WHAT COUNTS AS A FIELD
    Four heading formats are recognised (see PATTERNS). A candidate is promoted to a FIELD
    only if it repeats — the same heading in >= MIN_OCCURRENCES places. A real field recurs
    once per template / cluster / entry; a colon-terminated line of prose appears once.
    Singletons are still reported, under "unique — probably prose", so nothing is hidden.

WHAT COUNTS AS ROUTED
    §4F's table in architecture.md names each field in column 1. A field is routed if its
    name appears in that column (backticked or bare).

    python3 beat_evaluator/tool/routing_audit.py            # summary
    python3 beat_evaluator/tool/routing_audit.py --verbose  # every field, with counts
"""
import os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KB   = os.path.join(ROOT, 'beat_evaluator/model/knowledge_base')
ARCH = os.path.join(ROOT, 'beat_evaluator/model/architecture.md')

MIN_OCCURRENCES = 2          # a field recurs; prose does not
VERBOSE = '--verbose' in sys.argv

# ---------------------------------------------------------------- heading patterns
# Each returns the field NAME (group 1) when the line is a heading of that shape.
PATTERNS = [
    # 1. ALL-CAPS field, optionally as a markdown header or bolded.
    #    STRUCTURAL FIX / ### ARC STAGES / **CHARACTER ARC:**
    ('allcaps',  re.compile(r'^\s*(?:#{1,6}\s+)?\*{0,2}([A-Z][A-Z0-9 &/+\'’.,()—–-]{3,70}?)\s*:?\*{0,2}\s*$')),
    # 2. Numbered sub-field inside a wrong-move block.  (3) EXACT CHARACTER STATE PRODUCED:
    ('numbered', re.compile(r'^\s*\((\d)\)\s+([A-Z][A-Z ]{3,70}?)\s*:')),
    # 3. Plain mixed-case field at line start, with or without content on the same line.
    #    `Opening Stage Wrong Move 1:`  and  `  Entry: Talia enters Q1 in myth-mode — …`
    #    The trailing (?:\s|$) is load-bearing: it stops `Talia:` inside dialogue and any
    #    `word:word` construction from registering as a field.
    ('plain',    re.compile(r'^\s{0,4}([A-Z][A-Za-z0-9 —–-]{2,70}?)\s*:(?:\s|$)')),
    # 4. Bold markdown field, mixed case, optional parenthetical.
    #    **Opening — wrong move 1 (letting Talia notice she was seen):**
    #    The length cap is deliberately loose: a parenthetical can run past 100 chars
    #    (a 90-char cap dropped two FITP wrong moves). Prose is rejected by the
    #    word-count test on the STRIPPED name in classify(), not by character count.
    ('bold',     re.compile(r'^\s*\*\*([A-Za-z][^*\n]{2,180}?)\s*:?\*\*\s*$')),
]


# ---------------------------------------------------------------- reuse guard
# Everything below runs the audit. It is guarded so other checks can do
#     from routing_audit import PATTERNS
# and reuse this heading reader instead of writing their own. Three separate checks in
# this project produced confident wrong numbers by writing a fresh regex that saw only
# ONE heading shape; the newest reported 36 fields "missing from FITP" that were all
# present as `### NAME` rather than `NAME:`. This module's own docstring already recorded
# the same failure ("204 blocks were invisible to it"). One reader, one home.
if __name__ == "__main__":

    # A parenthetical inside a bold heading names the INSTANCE, not the field. Strip it so
    # `wrong move 1 (letting Talia notice she was seen)` and `wrong move 1 (closing both
    # threads before the Q1 cut)` collapse to one field name and are seen to recur.
    PAREN = re.compile(r'\s*\([^)]*\)\s*$')


    def normalise(name):
        """Field identity: parenthetical instance stripped, case folded, spacing collapsed."""
        n = PAREN.sub('', name).strip().rstrip(':').strip()
        return re.sub(r'\s+', ' ', n).lower()


    def classify(line):
        """Return (kind, display_name) if the line is a heading, else None."""
        for kind, rx in PATTERNS:
            m = rx.match(line)
            if not m:
                continue
            name = (m.group(2) if kind == 'numbered' else m.group(1)).strip()
            if len(normalise(name)) < 3:
                continue
            # A heading is a label, not a sentence: reject anything that reads as prose.
            # Measure the STRIPPED name — a parenthetical names the instance, not the field,
            # so counting its words rejected every FITP wrong move on the first build.
            if kind in ('plain', 'bold'):
                bare = PAREN.sub('', name).strip()
                if len(bare.split()) > 9 or bare.rstrip().endswith(('.', '?', '!')):
                    continue
            return kind, name
        return None


    # ---------------------------------------------------------------- scan the story files
    files = sorted(f for f in os.listdir(KB) if f.endswith('.md') and f != 'tool_spec.md')
    if len(files) != 15:
        print(f'WARNING: expected 15 story files, found {len(files)}')

    # `Entry:` / `Progression:` / `Exit:` are LEAVES nested under `CHARACTER ARC:` or
    # `LISTENER ARC:`. Their identity is the pair, not the leaf — §4F routes "`CHARACTER ARC`
    # Exit cells" and says nothing about Entry or Progression. A flat matcher cannot tell
    # those apart, and it also mistook the bare leaf `Entry` for §4F's "1. BASE ENTRY POINT".
    NESTED_LEAVES = {'entry', 'progression', 'exit'}
    PARENT_ARCS   = re.compile(r'^\s*\*{0,2}(CHARACTER ARC|LISTENER ARC)\s*:?\*{0,2}\s*$')

    found = collections.defaultdict(lambda: {'count': 0, 'kind': '', 'display': '', 'files': set()})
    for fn in files:
        inside_code, parent = False, None
        for line in open(os.path.join(KB, fn), encoding='utf-8'):
            if line.lstrip().startswith('```'):
                inside_code = not inside_code
                continue
            if inside_code:
                continue
            raw = line.rstrip('\n')
            pm = PARENT_ARCS.match(raw)
            if pm:
                parent = pm.group(1)
            hit = classify(raw)
            if not hit:
                continue
            kind, name = hit
            key = normalise(name)
            if key in NESTED_LEAVES and parent:
                name = f'{parent} / {name}'
                key = normalise(name)
            rec = found[key]
            rec['count'] += 1
            rec['files'].add(fn)
            if not rec['display']:
                rec['display'], rec['kind'] = name, kind

    fields    = {k: v for k, v in found.items() if v['count'] >= MIN_OCCURRENCES}
    singleton = {k: v for k, v in found.items() if v['count'] < MIN_OCCURRENCES}

    # ---------------------------------------------------------------- what §4F routes
    arch = open(ARCH, encoding='utf-8').read()
    m = re.search(r'^### 4F\..*?(?=^### 4G\.|^## 5\.)', arch, re.S | re.M)
    if not m:
        sys.exit('FATAL: §4F not found in architecture.md')
    sec4f = m.group(0)

    routed_names = set()
    for row in re.findall(r'^\|([^|]+)\|', sec4f, re.M):
        cell = row.strip()
        if cell.lower() in ('field', '---', ''):
            continue
        # Add the backticked names AND the whole cell with backticks stripped. §4F writes
        # some fields as a phrase around the tick — "`CHARACTER ARC` Exit cells" — and
        # keeping only the ticked part loses the word that says WHICH cell is routed.
        for nm in re.findall(r'`([^`]+)`', cell):
            routed_names.add(normalise(nm))
        routed_names.add(normalise(cell.replace('`', '')))


    ENUM = re.compile(r'^\d+\.\s*')


    def is_routed(key, display):
        """Routed if §4F names this field.

        Matching is deliberately strict. §4F sometimes wraps a field name in a phrase
        ("`CHARACTER ARC` Exit cells"), so a containment test is needed — but a loose one
        marked the leaf `Entry` routed because §4F carries "1. BASE ENTRY POINT". So
        containment requires a MULTI-WORD field name; single-word fields need exact equality.
        """
        # A nested leaf is keyed "CHARACTER ARC / Exit"; §4F writes it "CHARACTER ARC Exit
        # cells". Try the flattened form too so the pair can match the phrase.
        cands = {ENUM.sub('', key), ENUM.sub('', key).replace(' / ', ' ')}
        for r in routed_names:
            r = ENUM.sub('', r)
            for k in cands:
                if k == r:
                    return True
                if len(k.split()) >= 2 and re.search(r'(?<!\w)' + re.escape(k) + r'(?!\w)', r):
                    return True
        return False



    # ---------------------------------------------------------------- structural exclusions
    # A heading that labels an INSTANCE or GROUPS entries is not an evaluable field and can
    # never be "routed to an output". Each rule carries its reason, and every excluded
    # heading is printed — an exclusion that hides its members is how the last audit
    # reported 0 unrouted. Be conservative: when unsure, leave it in the unrouted list.
    STRUCTURAL_RULES = [
        ('script code used as a heading — labels one instance, not a field',
         re.compile(r'^(for\s+)?(rcpi|jun)\d+', re.I)),
        ('ordinal / enumerator — orders a list, carries no field content',
         re.compile(r'^(first|second|third|fourth|single script|sub-group [a-z])$', re.I)),
        ('grouping header — announces a set of entries below it',
         re.compile(r'^(rof|fitp)\s+ps\s+(patterns|failure signatures)\b|^seed:', re.I)),
        ('prose connector inside a field, not a field of its own',
         re.compile(r'^in the .+ variant$', re.I)),
    ]


    def structural(key):
        for reason, rx in STRUCTURAL_RULES:
            if rx.match(key):
                return reason
        return None


    excluded = {k: v for k, v in fields.items() if structural(k)}
    unrouted = {k: v for k, v in fields.items()
                if not is_routed(k, v['display']) and k not in excluded}

    # ---------------------------------------------------------------- report
    W = 78
    print('=' * W)
    print('CORPUS FIELD ROUTING AUDIT'.center(W))
    print('=' * W)
    print(f'  story files scanned      {len(files)}')
    print(f'  §4F routing-table names  {len(routed_names)}')
    print()
    inst_all = sum(v['count'] for v in fields.values())
    inst_un  = sum(v['count'] for v in unrouted.values())
    print(f'  recurring fields found   {len(fields):4d} types  {inst_all:5d} instances'
          f'   (heading seen >= {MIN_OCCURRENCES} times)')
    inst_ex = sum(v['count'] for v in excluded.values())
    print(f'    routed                 {len(fields)-len(unrouted)-len(excluded):4d} types'
          f'  {inst_all-inst_un-inst_ex:5d} instances')
    print(f'    UNROUTED               {len(unrouted):4d} types  {inst_un:5d} instances')
    print(f'    structurally excluded  {len(excluded):4d} types  {inst_ex:5d} instances  (listed below)')
    print(f'  unique headings          {len(singleton):4d}        (seen once — probably prose)')
    print()
    print('  Field TYPES understate the scale: one unrouted type can be 68 written blocks.')
    print('  Instances are what the tool reads and fails to deliver.')
    print()

    by_kind = collections.Counter(v['kind'] for v in fields.values())
    print('  fields by heading format: ' + ', '.join(f'{k}={n}' for k, n in sorted(by_kind.items())))
    print()

    if unrouted:
        print('-' * W)
        print('UNROUTED FIELDS — read every run, delivered never')
        print('-' * W)
        for k, v in sorted(unrouted.items(), key=lambda x: -x[1]['count']):
            where = ', '.join(sorted(v['files'])) if len(v['files']) <= 3 else f'{len(v["files"])} files'
            print(f'  {v["count"]:5d}  [{v["kind"]:8s}] {v["display"][:46]:46s}  {where}')
        print()

    if excluded:
        print('-' * W)
        print('STRUCTURALLY EXCLUDED — not evaluable fields, so not routable')
        print('-' * W)
        for k, v in sorted(excluded.items(), key=lambda x: -x[1]['count']):
            print(f'  {v["count"]:5d}  {v["display"][:44]:44s}  {structural(k)[:30]}')
        print()

    if VERBOSE:
        print('-' * W)
        print('ALL RECURRING FIELDS')
        print('-' * W)
        for k, v in sorted(fields.items(), key=lambda x: -x[1]['count']):
            mark = ' ' if is_routed(k, v['display']) else '*'
            print(f' {mark}{v["count"]:5d}  [{v["kind"]:8s}] {v["display"][:60]}')
        print()
        print('-' * W)
        print('UNIQUE HEADINGS (seen once — reported so nothing is hidden)')
        print('-' * W)
        for k, v in sorted(singleton.items()):
            print(f'         [{v["kind"]:8s}] {v["display"][:60]}  ({list(v["files"])[0]})')
        print()

    # ---------------------------------------------------------------- known-answer test
    # Before this instrument is trusted it must independently rediscover what was found by
    # hand on 2026-08-21. Counts are of BLOCK INSTANCES, not distinct field names.
    print('-' * W)
    print('KNOWN-ANSWER TEST (hand-counted 2026-08-21)')
    print('-' * W)
    def tally(*keys):
        return sum(found.get(k, {}).get('count', 0) for k in keys)


    EXPECT = [
        ('Entry cells (both arcs)',       tally('character arc / entry',
                                                'listener arc / entry'),        68),
        ('Progression cells (both arcs)', tally('character arc / progression',
                                                'listener arc / progression'),  68),
        ('Exit cells (both arcs)',        tally('character arc / exit',
                                                'listener arc / exit'),         68),
        ('Wrong Move blocks',             sum(v['count'] for k, v in found.items()
                                              if 'wrong move' in k),            68),
    ]
    ok = True
    for label, got, expect in EXPECT:
        flag = 'OK  ' if got == expect else 'FAIL'
        if got != expect:
            ok = False
        print(f'  {flag}  {label:30s} expected {expect:4d}   found {got:4d}')
    print(f'        {"total":30s} expected  272   found {sum(g for _, g, _ in EXPECT):4d}')
    print()
    print('  INSTRUMENT VALIDATED — safe to trust the unrouted list above'
          if ok else
          '  INSTRUMENT NOT VALIDATED — the parser is wrong; do not trust the counts above')
    print('=' * W)
    sys.exit(0 if ok else 1)
