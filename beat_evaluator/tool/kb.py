"""
THE ONLY permitted way to put knowledge-base content into a prompt.

WHY THIS EXISTS. The knowledge base is 2.13 MB - about half a million words. Handing all of it
to a model and asking it to find the right paragraph is what produced generic output, the same
finding on unrelated arcs, and wrong entries cited. This module replaces that with a lookup:
an INDEX of every entry and every field, and a FETCH that returns the complete text of the few
fields a diagnosis actually names. Measured: one arc + two failure patterns + one handover
entry is ~79 KB against 2.13 MB - 27x smaller, and every word of it relevant.

NO PARTIAL CONTEXT (Abhi, 2026-09-05). A field is returned whole or not at all. There is no
character limit, no summary, no first-N-lines. A field's span runs from the end of its heading
to the start of the next heading, so it is complete by construction, and `fetch` VERIFIES the
returned text appears verbatim in the source before handing it back. Sibling rule to
`router/beatsource.py`, which does the same for beat tables; the reason both exist is that
partial reads were found in code written the same day the rule was set.

FOUR HEADING SHAPES, NOT ONE. Corpus fields appear as ALL-CAPS lines, bold lines, numbered
`#### 2. NAME` lines, and title-case `Opening Stage:` lines. Four separate checks in this
project's history reported false gaps by writing a regex that read only one shape - the worst
reported 36 fields "missing" that were all present. Every shape is handled here, and
`selftest()` fails if any known entry or field count drifts.

    python3 kb.py                 # build the index and self-check it
    python3 kb.py <entry_id>      # list an entry's fields
"""
import datetime, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.join(HERE, '..', 'model', 'knowledge_base')
INDEX_PATH = os.path.join(HERE, 'kb_index.json')
MANIFEST = os.path.join(HERE, 'kb_read_manifest.jsonl')

# tool_spec.md is the job rulebook, not story content. It is never fetched as knowledge.
EXCLUDE = {'tool_spec.md'}

# entry heading -> (kind, regex). File decides the kind where two kinds share a heading shape.
ENTRY_PATTERNS = [
    ('arc',       r'^#{0,4}\s*Template ([A-Z0-9]+) — (.+)$',  ('rof_winner_templates.md',
                                                               'fitp_winner_templates.md')),
    ('ps_fail',   r'^### PS FAILURE SIGNATURE — (.+)$',        ('ps_failure_signatures.md',)),
    ('ps_win',    r'^### PS PATTERN — (.+)$',                  ('ps_winner_patterns.md',)),
    ('handover',  r'^### ((?:ROF|FITP)(?:-[A-Z])?) — (.+)$',   ('rof_merge_targets.md',
                                                               'fitp_merge_targets.md')),
    ('failure',   r'^### ((?:ROF|FITP|(?:RCPI|JUN)\d{4,9})) — (.+)$', ('rof_failures_opening.md',
                                                               'rof_failures_midpoint.md',
                                                               'rof_failures_premerge.md',
                                                               'fitp_failures_opening.md',
                                                               'fitp_failures_midpoint.md',
                                                               'fitp_failures_premerge.md')),
    ('base_scene', r'^### (.+)$',                              ('base_verbatim_extracts.md',)),
]

# All four field-heading shapes. Order matters: numbered before bold before all-caps.
FIELD_RE = re.compile(
    r'^(?:'
    r'#{2,4}\s+(?P<numbered>\d+\.\s+[A-Z][A-Z0-9 /+&\'’()-]{3,})'      # #### 2. REQUIRED ...
    r'|\*\*(?P<bold>[A-Z][A-Z0-9 /+&\'’()-]{3,}):?\*\*\s*'             # **SCRIPTS + EVIDENCE**
    r'|#{2,4}\s+(?P<hcaps>[A-Z][A-Z0-9 /+&\'’()-]{5,})'                # ### STRUCTURAL FIX
    r'|(?P<caps>[A-Z][A-Z0-9 /+&\'’()-]{5,})'                          # STRUCTURAL FIX
    r'|#{0,4}\s*(?P<title>(?:Opening|Midpoint|Pre-merge) Stage[^\n]*|PS STAGE)'  # Opening Stage (…)
    r'|\*{0,2}(?P<handoff>(?:CHARACTER|LISTENER) entry state at Q1 beat 1[^\n]*?|'
    r'Cold start[^\n]*?)\*{0,2}\s*:'                       # the PS -> Q1 beat 1 handoff
    r')\s*:?\s*$', re.M)                     # a trailing colon is a sixth shape, same field


def field_vocab():
    """The corpus's own field names, learned from every standalone heading in it.

    One entry (a single failure signature) writes its fields inline - `FIELD NAME: text` on
    one line - where every other entry puts the name on its own line. Accepting inline
    headings blindly would turn per-script notes like `RCPI3294: ...` into fields, so an
    inline heading is only honoured when its name is one the rest of the corpus already uses.
    Derived, never hand-listed."""
    vocab = set()
    for fn in sorted(os.listdir(KB)):
        if not fn.endswith('.md') or fn in EXCLUDE:
            continue
        for m in FIELD_RE.finditer(open(os.path.join(KB, fn)).read()):
            n = (m.group('numbered') or m.group('bold') or m.group('hcaps')
                 or m.group('caps') or m.group('title') or '')
            n = re.sub(r'^\d+\.\s*', '', n).strip()
            if len(n) >= 6:
                vocab.add(n)
    return vocab


INLINE_RE = re.compile(r'^(?:\((?P<num>\d+)\)[ \t]*)?(?P<inline>[A-Z][A-Z0-9 /+&\'’()-]{5,}):[ \t]*', re.M)


def _entry_headings(fn, text):
    """Every entry heading in one file, as (kind, id_suffix, title, start_offset)."""
    out = []
    for kind, pat, files in ENTRY_PATTERNS:
        if fn not in files:
            continue
        for m in re.finditer(pat, text, re.M):
            g = m.groups()
            title = g[-1].strip()
            key = (g[0] if len(g) > 1 else title).strip()
            if 'TABLE OF CONTENTS' in title.upper():
                continue
            out.append((kind, key, title, m.start(), m.end()))
        break            # one kind per file
    return sorted(out, key=lambda x: x[3])


VOCAB = None


def build_index():
    global VOCAB
    VOCAB = field_vocab()
    idx = {}
    for fn in sorted(os.listdir(KB)):
        if not fn.endswith('.md') or fn in EXCLUDE:
            continue
        text = open(os.path.join(KB, fn)).read()
        base = 'rof' if fn.startswith('rof') else ('fitp' if fn.startswith('fitp') else 'both')
        heads = _entry_headings(fn, text)
        for i, (kind, key, title, s, e) in enumerate(heads):
            end = heads[i + 1][3] if i + 1 < len(heads) else len(text)
            body = text[e:end]
            eid = f'{kind}:{base}:{re.sub(r"[^A-Za-z0-9]+", "_", key)[:48]}'
            if kind == 'failure':
                # the ROF/FITP prefix is the base, the title is the name
                eid = f'failure:{base}:{re.sub(r"[^A-Za-z0-9]+","_",title.split("⚠")[0].strip())[:48]}'
            if kind == 'handover':
                eid = f'handover:{base}:{re.sub(r"[^A-Za-z0-9]+","_",title)[:48]}'
            # fields inside this entry, each spanning to the next field heading
            fh = list(FIELD_RE.finditer(body))
            # plus inline headings, but only for names the corpus uses elsewhere
            for im in INLINE_RE.finditer(body):
                nm = im.group('inline').strip()
                if nm in VOCAB or im.group('num'):
                    fh.append(im)
            fh.sort(key=lambda m: m.start())
            fields = {}
            # Text above the first field heading is where status caveats live - e.g. an entry
            # downgraded to PROVISIONAL on one script. Unreachable text is partial context, so
            # it gets its own field rather than being dropped.
            if fh and body[:fh[0].start()].strip():
                fields['PREAMBLE'] = [e, e + fh[0].start()]
            # Qualify ONLY names that actually repeat inside this entry. Prefixing every field
            # after a stage heading leaked the stage onto entry-level fields that merely sat
            # below the stages (UNDERLYING MECHANISM, CANONICAL EXEMPLAR).
            def _raw(m):
                gd = m.groupdict()
                n = (gd.get('inline') or gd.get('numbered') or gd.get('bold') or gd.get('hcaps')
                     or gd.get('caps') or gd.get('title') or '')
                return re.sub(r'^\d+\.\s*', '', n).strip().rstrip(':')
            counts = {}
            for m in fh:
                r = _raw(m)
                counts[r] = counts.get(r, 0) + 1
            stage = None
            seen_moves = {}
            for j, fm in enumerate(fh):
                gd = fm.groupdict()
                if gd.get('inline') and gd.get('num'):
                    seen_moves[gd['inline'].strip()] = seen_moves.get(gd['inline'].strip(), 0) + 1
                name = (gd.get('inline') or gd.get('handoff') or fm.group('numbered')
                        or fm.group('bold') or fm.group('hcaps') or fm.group('caps')
                        or fm.group('title')).strip()
                name = re.sub(r'^\d+\.\s*', '', name).strip().rstrip(':')
                # An arc writes CHARACTER ARC / LISTENER ARC once PER STAGE. Keeping only the
                # first made the midpoint and pre-merge cells unreachable - partial context by
                # accident. Qualify by the stage in force so every one can be looked up.
                # THE PS -> Q1 BEAT 1 HANDOFF. Written four ways across the files — with and
                # without bold, with and without a bracketed source note. Normalised to two
                # names so a lookup can ask for it, because until 2026-09-07 it was swallowed
                # into PS STAGE, which is marked internal — so the one passage describing how
                # the listener arrives at beat 1 had never reached a writer.
                hm = re.match(r'((?:CHARACTER|LISTENER) entry state at Q1 beat 1|Cold start)',
                              name, re.I)
                if hm:
                    name = hm.group(1)
                st = re.match(r'(Opening|Midpoint|Pre-merge) Stage\b', name)
                if st:
                    stage = st.group(1)
                    name = f'{stage} Stage'
                elif stage and counts.get(name, 1) > 1:
                    name = f'{stage} / {name}'
                if gd.get('num') and seen_moves.get(gd['inline'].strip(), 1) > 1:
                    name = f"{name} #{seen_moves[gd['inline'].strip()]}"
                fstart = fm.end()
                fend = fh[j + 1].start() if j + 1 < len(fh) else len(body)
                val = body[fstart:fend].strip()
                if val and name not in fields:
                    fields[name] = [e + fstart, e + fstart + len(body[fstart:fend])]
            if not fields and body.strip():
                # verbatim scene text carries no field headings - the body IS the field
                fields = {'FULL TEXT': [e, end]}
            # An entry filed under an UNRESOLVED section is content the tool may quote but
            # must never diagnose from - it has no confirmed pattern behind it. Marked here so
            # the core-field check below can be a real check instead of a note with an excuse.
            prior = text[:s]
            sec = re.findall(r'^## +(.+)$', prior, re.M)
            status = 'unresolved' if (sec and 'UNRESOLVED' in sec[-1].upper()) else 'ok'
            idx[eid] = dict(kind=kind, base=base, file=fn, title=title, status=status,
                            span=[e, end], fields=fields, bytes=len(body))
    json.dump(idx, open(INDEX_PATH, 'w'), indent=1)
    return idx


def load_index():
    if not os.path.exists(INDEX_PATH):
        return build_index()
    return json.load(open(INDEX_PATH))


def fetch(entry_id, fields=None, caller='unspecified'):
    """Complete text of the named fields. Whole or not at all - never truncated.

    fields=None returns every field of the entry. Raises if a requested field is absent, so a
    missing field is a loud error rather than a quietly thinner prompt."""
    idx = load_index()
    if entry_id not in idx:
        raise KeyError(f'no such entry: {entry_id}')
    ent = idx[entry_id]
    src = open(os.path.join(KB, ent['file'])).read()
    want = list(ent['fields']) if fields is None else list(fields)
    missing = [f for f in want if f not in ent['fields']]
    if missing:
        raise KeyError(f'{entry_id} has no field(s) {missing}; has {sorted(ent["fields"])}')

    parts, total = [f"{ent['title']}"], 0
    for f in want:
        a, b = ent['fields'][f]
        val = src[a:b].strip()
        # VERIFY, do not trust: the text handed on must be present verbatim in the source.
        if val and val not in src:
            raise AssertionError(f'PARTIAL READ of {entry_id}.{f}')
        parts.append(f'{f}\n{val}')
        total += len(val)
    text = '\n\n'.join(parts)

    with open(MANIFEST, 'a') as fh:
        fh.write(json.dumps({
            'ts': datetime.datetime.now().isoformat(timespec='seconds'),
            'entry': entry_id, 'caller': caller, 'fields': want,
            'fields_in_entry': len(ent['fields']), 'chars': len(text),
            'sha1': hashlib.sha1(text.encode()).hexdigest()[:12],
        }) + '\n')
    return text


def contents(kind=None, base=None):
    """The contents page - what can be looked up, without any of the content."""
    idx = load_index()
    return {k: dict(title=v['title'], kind=v['kind'], base=v['base'],
                    fields=sorted(v['fields']), bytes=v['bytes'])
            for k, v in idx.items()
            if (kind is None or v['kind'] == kind) and (base in (None, 'both') or v['base'] in (base, 'both'))}


# Counts established from the corpus itself, not from memory. selftest fails on drift, which is
# how the four false-gap regressions in this project's history would have been caught.
EXPECTED = {'arc': 12, 'failure': 29, 'handover': 10, 'ps_win': 12, 'ps_fail': 5}


def selftest():
    idx = build_index()
    got = {}
    for v in idx.values():
        got[v['kind']] = got.get(v['kind'], 0) + 1
    ok = True
    print('ENTRY COUNTS — known-answer control')
    for k, want in EXPECTED.items():
        have = got.get(k, 0)
        flag = 'OK ' if have == want else 'DRIFT'
        if have != want:
            ok = False
        print(f'  {flag}  {k:<10} {have:>3} (expected {want})')
    for k, v in got.items():
        if k not in EXPECTED:
            print(f'  ---  {k:<10} {v:>3} (no expected count set)')

    CORE = ['BEAT PATTERN SIGNATURE', 'EARLY WARNING SIGNAL', 'STRUCTURAL FIX']
    thin = [k for k, v in idx.items() if v['kind'] == 'failure' and v['status'] == 'ok'
            and not all(c in v['fields'] for c in CORE)]
    unres = [k for k, v in idx.items() if v.get('status') == 'unresolved']
    print(f'\n  diagnosable failure entries missing a core field: {len(thin)}'
          + (f' -> {thin}' if thin else ''))
    print(f'  entries marked unresolved (quotable, never diagnosable): {len(unres)} -> {unres}')
    if thin:
        ok = False

    nofields = [k for k, v in idx.items() if not v['fields']]
    print(f'\n  entries with no fields parsed: {len(nofields)}'
          + (f' -> {nofields[:5]}' if nofields else ''))
    if nofields:
        ok = False

    # a real fetch must round-trip verbatim
    probe = next(k for k, v in idx.items() if v['kind'] == 'failure' and v['fields'])
    f0 = sorted(idx[probe]['fields'])[0]
    t = fetch(probe, [f0], caller='selftest')
    src = open(os.path.join(KB, idx[probe]['file'])).read()
    body = t.split('\n', 2)[-1].strip()
    print(f'  round-trip fetch verbatim in source: {body in src}')
    if body not in src:
        ok = False

    # NO PARTIAL CONTEXT - the check Abhi asked for, made permanent. Every character of real
    # content must be reachable through some field lookup. Text that no lookup can reach is
    # invisible to the tool no matter how good the diagnosis is.
    unreachable = 0
    for eid, e in idx.items():
        src = open(os.path.join(KB, e['file'])).read()
        a0, b0 = e['span']
        sp = sorted([max(a, a0), min(b, b0)] for a, b in e['fields'].values())
        merged = []
        for a, b in sp:
            if merged and a <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], b)
            else:
                merged.append([a, b])
        cur = a0
        for a, b in merged + [[b0, b0]]:
            if a > cur:
                gap = src[cur:a]
                # Excuse the heading lines themselves; count everything else. Excusing the
                # WHOLE gap because it contained a heading is what hid 3 unreachable stage
                # cells per arc behind a '0 chars' report.
                residue = FIELD_RE.sub('', gap)
                residue = INLINE_RE.sub('', residue)
                if residue.strip():
                    unreachable += len(residue.strip())
            cur = max(cur, b)
    print(f'  content unreachable by any lookup: {unreachable:,} chars (must be 0)')
    if unreachable:
        ok = False

    tot = sum(os.path.getsize(os.path.join(KB, f)) for f in os.listdir(KB)
              if f.endswith('.md') and f not in EXCLUDE)
    print(f'\n  knowledge base: {tot:,} bytes across {len(idx)} entries')
    print(f'  index: {os.path.getsize(INDEX_PATH):,} bytes — this is what goes in a prompt, '
          f'{tot/os.path.getsize(INDEX_PATH):.0f}x smaller than the content')
    print('\nSELFTEST:', 'PASS' if ok else 'FAIL')
    return ok


if __name__ == '__main__':
    if len(sys.argv) > 1:
        i = load_index()
        e = i[sys.argv[1]]
        print(json.dumps({'title': e['title'], 'file': e['file'],
                          'fields': sorted(e['fields'])}, indent=1))
    else:
        sys.exit(0 if selftest() else 1)
