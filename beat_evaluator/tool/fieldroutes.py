"""
WHICH CORPUS FIELDS THE TOOL OPENS — TAKEN FROM THE CORPUS, NOT FROM ME.

The selective fetch is what made this tool work: handing over 2 MB and asking for the right
paragraph produced generic output, and opening only the few entries a diagnosis names produced
briefs that quote real beats. That design stays.

WHAT WAS WRONG WITH IT. The list of fields to open was one I hand-wrote. Measured 2026-09-06:
over a million characters of the knowledge base were never opened by any question - including
the handover entries' own `8. THE DIAGNOSTIC TEST`, the failure entries' `CHARACTER STATE CHAIN`
and `LISTENER STATE CHAIN`, every stage's `ILLUSTRATIVE PATHS`, and almost all of the hook
craft. Real material, written to be delivered, never read.

The corpus already says where each field goes. `architecture.md` section 4F gives every field a
ROLE (diagnose = it is a test; prescribe = it is material for the fix; both) and a DESTINATION
(a numbered output section, or `backend` meaning it does necessary work and correctly never
reaches the writer). This module reads that table and derives the fetch from it, so the routing
has one home instead of two - correct at source, rather than my parallel version of it.

EFFICIENCY IS PRESERVED BY THE ROLE, NOT BY A SHORTER LIST. A `prescribe` field is only opened
for an entry that actually fired, because a prescription with no fix to attach to is dead
weight. A `backend` field is never delivered at all. So the brief grows only where the corpus
says the writer needs the material.

    python3 fieldroutes.py        show the routing, and what it costs
"""
import collections, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.join(HERE, '..', 'model', 'architecture.md')

# Which 4F table belongs to which kind of entry in the index.
TABLE_KIND = {
    'Merge targets': 'handover',
    'Winner templates': 'arc',
    'Q1 failure signatures': 'failure',
    'PS winner patterns': 'ps_win',
    'PS failure signatures': 'ps_fail',
}

# The table names a few fields descriptively rather than by their exact heading. Each of these
# is a documented alias, not a guess: the left side is how 4F writes it, the right side is the
# heading as it appears in the files. An alias that matches nothing is reported, never assumed.
ALIASES = {
    'CHARACTER ARC Exit cells': ['Opening / CHARACTER ARC', 'Midpoint / CHARACTER ARC',
                                 'Pre-merge / CHARACTER ARC'],
    'LISTENER ARC Exit cells': ['Opening / LISTENER ARC', 'Midpoint / LISTENER ARC',
                                'Pre-merge / LISTENER ARC'],
    'ILLUSTRATIVE PATHS': ['Opening / ILLUSTRATIVE PATHS', 'Midpoint / ILLUSTRATIVE PATHS',
                           'Pre-merge / ILLUSTRATIVE PATHS', 'ILLUSTRATIVE PATHS'],
    'STAGE TRANSITION SIGNAL': ['Opening / STAGE TRANSITION SIGNAL',
                                'Midpoint / STAGE TRANSITION SIGNAL', 'STAGE TRANSITION SIGNAL'],
}


# The six sub-blocks the corpus writes INSIDE `WHAT BREAKS THIS TEMPLATE` — "(1) WHAT THE WRITER
# DOES", "(2) WHY IT LOOKS RIGHT" and so on. 4F routes the parent field; the index sees the
# children. They inherit the parent's role and destination, which is what the corpus intends.
WHAT_BREAKS_PARTS = {'WHAT THE WRITER DOES', 'WHY IT LOOKS RIGHT',
                     'EXACT CHARACTER STATE PRODUCED', 'EXACT LISTENER STATE PRODUCED',
                     'CASCADE FAILURE', 'WHY IT CANNOT BE RECOVERED',
                     'WRONG EXIT STATE DELIVERED', 'WHICH MOVE BREAKS IT'}


# FIELDS 4F DOES NOT NAME, added deliberately and with a reason each. These are decisions, not
# discoveries - 4F is the source of truth and these are marked as sitting outside it, so a future
# reader can see what was added by hand and challenge it.
# FIELDS 4F MARKS `backend` THAT A WRITER SHOULD SEE — reviewed one by one, 2026-09-07, at
# Abhi's instruction that nothing be held back while the tool is being tested.
#
# The genuinely internal ones stay internal: PAIRED PS PATTERN (a cross-check key), BASE SCOPE
# and BASE ALIGNMENT/MISALIGNMENT (gates that decide whether an entry applies at all),
# DETECTION SIGNALS (the tool's own test for spotting a pattern). None of those is writing
# guidance and printing them would be noise.
#
# These five are a different matter, and each was checked against what it actually says:
OVERRIDE_TO_WRITER = {
    'arc': {
        # The clearest statement in the corpus of what an arc is FOR. Marked backend, and it is
        # the single most useful sentence for telling a writer what they are building.
        'WHAT THIS TEMPLATE ACHIEVES': 'what this arc is built to achieve',
        # What remains here once the beat-1 handoff is split out: how the PS works for this arc.
        'PS STAGE': 'how the PS works for this arc',
    },
    'failure': {
        # The shape of what is going wrong, in the corpus's words. A writer cannot act on a
        # finding whose pattern they are never shown.
        'BEAT PATTERN SIGNATURE': 'the shape of the problem',
        # 4F itself routes this BOTH ways - "backend for disambiguation - §3 the near-miss to
        # avoid while fixing". The parser kept only the first clause.
        'RELATED FAILURES': 'the near-miss to avoid while fixing',
    },
    'ps_win': {
        # "the axis differs per pattern; never generalise one" is a caution about generalising,
        # not an instruction to withhold. The losing version of a hook is exactly what a writer
        # needs to see beside the winning one.
        'LOSING CONTRAST': 'the losing version of this hook, for contrast only',
    },
}

ADDITIONS = {
    'arc': {
        # Where the 2026-09-04 shape rebuilds and the 2026-09-06 corrections live. A tool that
        # does not read this quotes the cells those corrections supersede - which is precisely
        # the defect found in FITP T3 and ROF F.
        'PREAMBLE': ('prescribe', 'the shape as rebuilt from its own scripts'),
        # THE HANDOFF FROM THE PS INTO BEAT 1 — the one passage saying what state the listener
        # and the character arrive in, and where that state comes from. 4F never named it, the
        # index never saw its heading, and it sat swallowed inside PS STAGE, which is routed
        # `backend`. So the corpus described the handoff and no writer was ever shown it.
        'LISTENER entry state at Q1 beat 1': ('both', 'how the listener arrives at beat 1'),
        'CHARACTER entry state at Q1 beat 1': ('both', 'how the character arrives at beat 1'),
        'Cold start': ('both', 'how beat 1 lands when there is no PS at all'),
    },
    'failure': {
        'PREAMBLE': ('diagnose', 'status caveats - PROVISIONAL, singleton, corrections'),
        'SUB-GROUPS': ('both', 'which sub-group of the cluster an arc belongs to'),
    },
    'ps_win': {
        'Q1 COMPATIBILITY (OPENING STAGE)': ('both', 'whether this hook suits the arc submitted'),
    },
}


def _canonical(name):
    """The heading as 4F names it: stage prefix off, repeat number off, sub-block folded up."""
    bare = name.split(' / ')[-1]
    bare = re.sub(r'\s*#\d+$', '', bare).strip()
    if bare in WHAT_BREAKS_PARTS:
        return 'WHAT BREAKS THIS TEMPLATE'
    return bare


def _tables():
    txt = open(ARCH).read()
    seg = txt[txt.index('### 4F. Corpus field routing'):]
    seg = seg[:seg.index('#### The two remaining files')]
    out = {}
    parts = re.split(r'^#### (.+?)$', seg, flags=re.M)
    for i in range(1, len(parts), 2):
        head, body = parts[i], parts[i + 1]
        kind = next((v for k, v in TABLE_KIND.items() if head.startswith(k)), None)
        if not kind:
            continue
        rows = []
        for line in body.split('\n'):
            if not line.startswith('|') or line.startswith('|---') or '| Role |' in line:
                continue
            cells = [c.strip() for c in line.strip('|').split('|')]
            if len(cells) < 4:
                continue
            name = cells[0].strip('`').strip()
            name = re.sub(r'^the ["“](.+?)["”] clause$', r'\1', name)
            name = re.sub(r'^the unlabelled ["“](.+?)["”] clause$', r'\1', name)
            name = name.replace('`', '').strip()
            rows.append(dict(field=name, role=cells[1].strip(), dest=cells[3].strip()))
        if rows:
            out[kind] = rows
    return out


def routing():
    """kind -> {field name as it appears in the files: (role, destination)}."""
    import kb
    idx = kb.load_index()
    real = collections.defaultdict(set)
    for v in idx.values():
        real[v['kind']].update(v['fields'])
    out, unmatched = collections.defaultdict(dict), []
    for kind, rows in _tables().items():
        # what 4F names, reduced to canonical headings
        want = {}
        for r in rows:
            for nm in ALIASES.get(r['field'], [r['field']]):
                want[_canonical(re.sub(r'^\d+\.\s*', '', nm))] = (r['role'], r['dest'])
        matched = set()
        for actual in real[kind]:
            key = _canonical(actual)
            if key in want:
                out[kind][actual] = want[key]
                matched.add(key)
        for k in want:
            if k not in matched:
                unmatched.append((kind, k))
        for f, (role, why) in ADDITIONS.get(kind, {}).items():
            for actual in real[kind]:
                if _canonical(actual) == f or actual == f:
                    out[kind][actual] = (role, f'added here, not in 4F — {why}')
    return out, unmatched


def deliver(kind):
    """Fields the corpus routes to the writer, plus the reviewed overrides above."""
    r, _ = routing()
    over = OVERRIDE_TO_WRITER.get(kind, {})
    return sorted(f for f, (_role, dest) in r.get(kind, {}).items()
                  if f in over
                  or (not dest.lower().startswith('`backend`')
                      and not dest.lower().startswith('backend')))


def diagnose(kind):
    """Fields the corpus calls tests — consulted to find and name the failure."""
    r, _ = routing()
    return sorted(f for f, (role, _d) in r.get(kind, {}).items() if 'diagnose' in role)


def main():
    sys.path.insert(0, HERE)
    import kb
    idx = kb.load_index()
    r, unmatched = routing()
    print(f'{"kind":<11}{"routed by 4F":>14}{"to the writer":>15}{"backend only":>14}'
          f'{"in files, unrouted":>20}')
    print('-' * 74)
    for kind in ('handover', 'arc', 'failure', 'ps_win', 'ps_fail'):
        real = set()
        for v in idx.values():
            if v['kind'] == kind:
                real.update(v['fields'])
        d = set(deliver(kind))
        back = len(r.get(kind, {})) - len(d)
        print(f'{kind:<11}{len(r.get(kind, {})):>14}{len(d):>15}{back:>14}'
              f'{len(real - set(r.get(kind, {}))):>20}')
    if unmatched:
        print(f'\n  named in 4F but not found in the files ({len(unmatched)}):')
        for k, f in unmatched:
            print(f'    {k}: {f}')


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    main()
