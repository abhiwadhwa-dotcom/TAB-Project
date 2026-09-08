"""
WHICH parts of the knowledge base does this submission need?

Four questions, asked independently of one another:

    1. which arc are they building?       -> one arc entry
    2. what is going wrong, and where?    -> zero or more failure entries
    3. where do they hand over?           -> one handover entry
    4. does the hook hold?                -> zero or more hook entries

INDEPENDENT IS THE POINT. The previous design chained them: an arc was only looked up if the
beats passed, and a failure only if they did not. So a writer whose arc was broken was never
told what they had been reaching for - the single most useful thing you can tell them - and a
passing arc was never checked for a defect it might still carry. Here each question runs on its
own and each may answer "cannot tell" without silencing the other three.

NARROW ON THE DETECTION FIELD ONLY. To choose among 29 failure patterns the reader is shown
each one's EARLY WARNING SIGNAL and nothing else - about 5,000 tokens for a base. The full
entries are fetched afterwards, for the two or three that fired. Measured against the 530,000
tokens of handing over the whole knowledge base.

EVERY ANSWER CARRIES A QUOTE, AND THE QUOTE IS CHECKED. A selection is accepted only with a
verbatim line from a numbered beat, and that line is then matched against the submission by
plain text search - no model in the checking. Measured on a 15-quote sample: 2 were not in the
script at all. Without this check those two would have looked like the best-evidenced answers
on the page.

    python3 pick.py <SCRIPT_CODE>        run the four questions against a cached beat table
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
from concurrent.futures import ThreadPoolExecutor as _TPE
import kb
import llm

MAX_CALLS_PER_QUESTION = 2      # one attempt plus one retry. Never an open loop.

# Which field a candidate is NARROWED on, and which fields are FETCHED once it is chosen.
# Read from the index at run time; a name absent from an entry raises rather than degrading.
# WHICH FIELDS ARE OPENED — DERIVED FROM THE CORPUS, NOT LISTED HERE.
#
# These lists used to be hand-written by me, and measured 2026-09-06 that left over a million
# characters of the knowledge base never opened by any question: the handover entries' own
# diagnostic test, the failure entries' character and listener state chains, every stage's
# illustrative paths, almost all of the hook craft. Material written to be delivered, never read.
#
# `architecture.md` §4F already gives every field a ROLE and a DESTINATION. fieldroutes.py reads
# that table, so the routing has one home instead of two. The selective design is unchanged -
# only the entries a diagnosis actually names are opened - but WITHIN an opened entry the writer
# now gets what the corpus says they should get.
import fieldroutes

NARROW_FIELD = {
    'failure':  ['EARLY WARNING SIGNAL'],
    'handover': ['MERGE VARIANT SELECTION'],
    'ps_win':   ['DETECTION SIGNALS'],
    'ps_fail':  ['EARLY WARNING SIGNAL'],
}


def _deliver(kind, with_fix=True):
    """What §4F routes to the writer for this kind of entry.

    ROLE-AWARE, because 4F is: a `prescribe` field is material for building a fix. On an arc
    with nothing wrong there is no fix to attach it to, and carrying every worked example and
    every way-it-breaks sub-block would triple the brief to no purpose. So when there is no
    fix, only the `diagnose` fields come through — which is 4F's own wording, that prescribe
    fields "change destination; they are not dropped"."""
    if with_fix:
        return fieldroutes.deliver(kind)
    diag = set(fieldroutes.diagnose(kind))
    # IDENTITY IS NOT A FIX. These name the shape and the script it is built from, so a writer
    # with nothing wrong can still be told what they have written and which script to go and
    # read. They were classed as prescribe material and vanished from every clean arc — measured
    # on Shlok's Attic, which matched a shape cleanly and was never told the script behind it.
    diag |= {'CANONICAL EXEMPLAR', 'PREAMBLE'}
    return sorted(f for f in fieldroutes.deliver(kind) if f in diag)


DELIVER_FIELDS = {k: _deliver(k) for k in ('failure', 'handover', 'ps_win', 'ps_fail', 'arc')}
DELIVER_NO_FIX = {k: _deliver(k, with_fix=False)
                  for k in ('failure', 'handover', 'ps_win', 'ps_fail', 'arc')}

# What a SHORTLISTED shape contributes: enough for the writer to recognise which one is theirs,
# and nothing more. Two shapes' full requirements would ask them to reconcile two specifications
# instead of answering one question.
SHORTLIST_FIELDS = ['CANONICAL EXEMPLAR', 'PREAMBLE', 'WHAT THIS TEMPLATE ACHIEVES',
                    'UNDERLYING MECHANISM']


def check_fields():
    """Every field this module names must exist in EVERY entry of that kind. Run before any
    call is made - a name that has drifted should be a loud error at startup, not a thinner
    prompt at run time. This check is why the hook-failure entries' different field names were
    found before a run rather than after one."""
    idx = kb.load_index()
    bad = []
    for kind, names in list(NARROW_FIELD.items()):
        ents = [v for v in idx.values() if v['kind'] == kind and v.get('status') != 'unresolved']
        for e in ents:
            if not any(n in e['fields'] for n in names):
                bad.append(f'{kind}: no narrowing field {names} in "{e["title"][:40]}"')
    for kind, names in DELIVER_FIELDS.items():
        ents = [v for v in idx.values() if v['kind'] == kind and v.get('status') != 'unresolved']
        universal = set.intersection(*[set(e['fields']) for e in ents]) if ents else set()
        for n in names:
            # a delivery field may be optional (a stage that one arc does not have), but a name
            # that exists in NO entry of the kind is a typo, not an option
            if not any(n in e['fields'] for e in ents):
                bad.append(f'{kind}: delivery field "{n}" exists in no entry')
    return bad


# THE HOOK'S TEXT LIVES IN THE SCRIPT DOCUMENT, NOT IN THE BEAT TABLE.
#
# The beat tables record the hook's LABEL — 'PS 1', 'PS 3' — not its words. Measured 2026-09-06
# across five real briefs: this question was being handed the string 'PS 1' and asked whether the
# hook holds, so it could never answer. One of the four questions was dead on every cached script
# and nobody had noticed, because "no hook pattern matched" reads like a finding rather than a
# failure to look.
#
# The words are in the cached script document, marked `[PS 1:]`. Reading them from there is also
# the project's standing rule: take the number from the data, then read the text at that number
# in the document — never a stored copy of it.
SCRIPT_CACHE = os.path.join(HERE, '..', 'data', 'script_cache')


def hook_text(code, label):
    """The words of the hook named by `label` ('PS 3'), read from the script document.

    Returns (text, note). A missing document or a missing block returns no text and a note
    saying which, so a brief reports the gap instead of assessing a label as if it were prose."""
    if not (label or '').strip():
        return None, 'no hook recorded for this script'
    if label.strip().lower() in ('base', 'none', 'n/a'):
        return None, 'no hook was used - the ad runs straight from the base script'
    # A WRITER PASTES THE HOOK, NOT ITS NUMBER. The cached scripts record 'PS 3' because that is
    # how the data was filed, but the first real submission arrived with the hook's own words in
    # the field — which is better, and the obvious thing to do. Prose in this field IS the hook.
    if len(label.strip()) > 80:
        return label.strip(), ''
    m = re.search(r'(\d+)', label)
    if not m:
        return None, f'the hook is recorded as {label!r}, which names no number'
    n = m.group(1)
    path = os.path.join(SCRIPT_CACHE, f'{code}.txt')
    if not os.path.exists(path):
        return None, (f'the hook is recorded as {label}, but this script\'s document is not '
                      f'cached, so its words could not be read')
    doc = open(path, encoding='utf-8', errors='replace').read()
    # Four marker shapes are in use across the cached documents — measured, not guessed:
    # `**\[PS 3:\]**`, `**PS 3:**`, `**PS3:**`, `**PS3**`. Matching only one of them is how
    # two of five scripts reported their hook 'missing' when it was there.
    # Five marker shapes are in use across the cached documents — measured, not guessed:
    #   **\[PS 3:\]**   **PS 3:**   **PS3:**   **PS3**   and bare `PS 3:` at line start.
    # Matching only the first is how two of five scripts reported their hook 'missing'.
    mark = r'^\s*(?:\*\*)?\\?\[?PS\s*%s\s*:?\\?\]?(?:\*\*)?\s*$'
    start = re.search(mark % n, doc, re.M)
    if not start:
        return None, f'{label} is named in the data but no {label} block is in the document'
    rest = doc[start.end():]
    # The block ends at the next hook OR at the script body — the last hook has no hook after it,
    # and taking a fixed number of characters swallowed 6,000 of script as if it were the hook.
    nxt = re.search(mark % r'\d+' + r'|^\s*(?:\*\*)?\\?\[?(?:BASE|Q1|EXT\.|INT\.)', rest, re.M)
    if not nxt:
        # No next hook and no script-body marker, so the block's end cannot be located. Taking a
        # fixed number of characters here handed 4,000 characters of SCRIPT BODY to the hook
        # question as if it were the hook. Say so instead: a hook is a few hundred words.
        return None, (f'{label} was found but its end could not be located in the document, so '
                      f'its text could not be read cleanly')
    body = rest[:nxt.start()].strip()
    if len(body) < 60:
        return None, f'the {label} block in the document is empty'
    if len(body) > 3000:
        return None, (f'the {label} block reads as {len(body):,} characters, which is script '
                      f'rather than a hook — not used')
    return body, ''


def quote_in(text, quote):
    """Mechanical check. A quote that is not in the submission is a fabrication."""
    if not quote or quote.strip().lower() in ('absent', 'none', '-', ''):
        return None
    # Collapse whitespace on BOTH sides. Stripping punctuation to spaces leaves 'anna,  the'
    # as 'anna  the' in the haystack while the needle is rebuilt with single spaces, so a
    # genuine quote could never match. That bug made real quotes look fabricated.
    norm = lambda s: ' '.join(re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split())
    hay, words = norm(text), norm(quote).split()
    if len(words) < 4:
        return None
    for n in range(min(8, len(words)), 3, -1):
        if ' '.join(words[:n]) in hay:
            return True
    return False


def candidates(kind, base):
    """Entries of one kind for one base, with the field they are narrowed on."""
    out = []
    idx = kb.load_index()
    for eid, e in sorted(idx.items()):
        if e['kind'] != kind or e.get('status') == 'unresolved':
            continue
        if e['base'] not in (base, 'both'):
            continue
        f = next((f for f in NARROW_FIELD[kind] if f in e['fields']), None)
        if f is None:
            raise KeyError(f'{eid} has no narrowing field {NARROW_FIELD[kind]}; '
                           f'has {sorted(e["fields"])}')
        out.append((eid, f))
    return out


SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio drama, and a numbered list of "
 "TESTS. Each test describes how to recognise one specific thing in a beat plan.\n\n"
 "Apply every test to this beat plan. Report only what is present.\n\n"
 "Rules:\n"
 "- Answer yes only if you can quote a line from a numbered beat that shows it. No quote "
 "means the answer is no.\n"
 "- The quote must be copied VERBATIM from the beat plan. Never paraphrase, never compose.\n"
 "- Most tests will be no. Answering yes to many is a sign you are matching subject matter "
 "rather than applying the test.\n"
 "- Judge only what the test asks. Do not judge whether the writing is good.\n"
 "- Reply with ONE LINE PER TEST and nothing else, exactly:\n"
 "  <number> | yes|no | <beat number or 0> | <verbatim quote, or the word absent>")


def _apply_tests(beats_text, cands, caller, system=None):
    """Ask which of the candidate tests fire. Returns {entry_id: evidence} for the yes answers."""
    blocks = []
    for i, (eid, field) in enumerate(cands, 1):
        blocks.append(f'{i}. {kb.fetch(eid, [field], caller=caller)}')
    user = beats_text + '\n\nTESTS:\n' + '\n\n'.join(blocks) + '\n\nApply every test.'
    txt = None
    for _ in range(MAX_CALLS_PER_QUESTION):
        try:
            # 16000, not 1500. The reader spends most of its output allowance reasoning before
            # it writes a line, so a small cap returns an EMPTY completion with finish_reason
            # 'length' - which reads as "the model refused" and is really "it never got to
            # speak". Measured: 13 tests need ~1,600 tokens of visible output and far more
            # behind it; at 2,000 the reply was empty, at 12,000 it was complete.
            txt, _u = llm.ask(system or SYSTEM, user, max_tokens=16000, retries=3)
            break
        except Exception:
            continue
    if txt is None:
        return None, 'the reader did not answer within the call limit'
    fired = {}
    for line in txt.splitlines():
        if '|' not in line:
            continue
        f = [x.strip() for x in line.split('|')]
        m = re.match(r'\s*(\d+)', f[0])
        if not m or len(f) < 4 or f[1].lower() != 'yes':
            continue
        i = int(m.group(1))
        if not 1 <= i <= len(cands):
            continue
        eid = cands[i - 1][0]
        fired[eid] = dict(beat=f[2], quote=f[3][:200],
                          quote_verified=quote_in(beats_text, f[3]))
    return fired, None


# The failure reading does not repeat itself. Measured 2026-09-06: of 12 scripts read twice,
# only 4 returned the same number of findings; on one script a single read found one problem
# and the next found three, from identical beats. The endpoint offers no determinism control
# (see llm.ask). Asking one pattern per call was tested as the cure and is NOT one - it was
# just as unstable, so batching was never the cause.
#
# What IS stable is what survives repetition. On the script measured, one pattern fired on
# every one of six reads across both methods while the rest came and went. So the reading is
# repeated and only unanimous findings are reported. The ones that came and went are not
# discarded silently - they are returned as `unstable`, because "this may be here" is a true
# thing to know and a fabricated certainty is not.
# ONE READ. Repeating three times and keeping only unanimous findings was built and tested on
# 8 winners and 8 losers, and it made things WORSE - winners accused 69%->62%, but losers caught
# 100%->75% and the right pattern found 16/16 -> 6/8, with two losers returning nothing. A clean
# signal would have survived repetition; this one did not. Asking one pattern per call was also
# tested and was exactly as unstable, so batching was never the cause. Both dead ends are
# recorded here so nobody rebuilds them.
FAILURE_REPEATS = 1

# HOW MANY FIRED, NOT WHETHER ANY FIRED. Every one of the 28 patterns was audited individually
# across 40 scripts (pattern_audit.py). Two things came out of it:
#
#   1. NO PATTERN IS A BIG FALSE-POSITIVE SOURCE. The worst fires on 4 of 11 winners. The
#      per-pattern counts are far too small to condemn any single test - most are 0/9 against
#      1/7 - so retiring patterns is NOT the fix, and none were retired.
#   2. THE COUNT SEPARATES CLEANLY, where presence does not:
#
#             fired    winners        losers
#             1+       13/20  65%     19/20  95%      <- reporting on presence accuses two
#             2+        5/20  25%     14/20  70%         thirds of good scripts
#             3+        0/20   0%      6/20  30%      <- no winner in the sample reached three
#
# So a single firing is not a finding - it is the noise floor. Two is a finding worth the
# writer's judgement. Three is confident: no winning script in the sample ever reached it.
REPORT_FLOOR = 2      # below this, findings are returned as `weak`, not as findings
CONFIDENT_AT = 3      # at or above this, no winner in the audit sample was ever accused


# ONE READING PER TEST — used ONLY by the mistakes step. `_apply_tests` above is shared with the
# handover and hook steps, which are working and are deliberately left alone.
#
# MEASURED 2026-09-07, five runs of one submission's beats, thirteen tests:
#   asking all thirteen in one call  -> three different answers, nothing fired in every run,
#                                       agreement 0%. A separate rebuild found three at once.
#   asking each test on its own      -> the same single answer five times, agreement 100%.
# A reader given thirteen tests and a beat plan spreads its attention across them, and which
# tests get read carefully changes every run. Given one test it reads it properly.
#
# THE BAR IS UNCHANGED AT TWO, and re-measured against this reader rather than assumed: on six
# winners and six losers a single firing hit BOTH at 67%, so one firing is still the noise floor
# and the bar is still doing real work. The stability fix does not license lowering it.
#
# The same prompt rules as SYSTEM above, narrowed to one test: a verbatim quote or the answer is
# no, judge only what the test asks, never judge the writing.
ONE_TEST_SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio drama, and ONE TEST describing "
 "how to recognise one specific thing in a beat plan.\n\n"
 "Apply the test to this beat plan. Report only what is present.\n\n"
 "Rules:\n"
 "- Answer yes only if you can quote a line from a numbered beat that shows it. No quote means "
 "the answer is no.\n"
 "- The quote must be copied VERBATIM from the beat plan. Never paraphrase, never compose.\n"
 "- A test that nearly fits is a no. Matching the subject matter is not applying the test.\n"
 "- Judge only what the test asks. Do not judge whether the writing is good.\n"
 "- Reply with ONE LINE and nothing else, exactly:\n"
 "  yes|no | <beat number or 0> | <verbatim quote, or the word absent>")


def _apply_one_by_one(beats_text, cands, caller):
    """Same contract as `_apply_tests` — returns ({entry_id: evidence}, error) — one call per test.

    A test whose own call fails is treated as NOT FIRED and named in the error, never silently
    dropped: a mistake that could not be read is not a mistake that is absent.
    """
    def run(pair):
        eid, field = pair
        body = kb.fetch(eid, [field], caller=caller)
        for _ in range(MAX_CALLS_PER_QUESTION):
            try:
                txt, _u = llm.ask(ONE_TEST_SYSTEM,
                                  f'{beats_text}\n\nTEST:\n{body}\n\nApply this test.',
                                  max_tokens=4000, retries=3)
                break
            except Exception:
                txt = None
        if txt is None:
            return eid, None
        line = next((l for l in txt.splitlines() if '|' in l), '')
        f = [x.strip() for x in line.split('|')]
        if len(f) < 3 or f[0].lower() != 'yes':
            return eid, False
        return eid, dict(beat=f[1], quote=f[2][:200],
                         quote_verified=quote_in(beats_text, f[2]))

    fired, unread = {}, []
    with _TPE(max_workers=7) as ex:
        for eid, got in ex.map(run, cands):
            if got is None:
                unread.append(eid)
            elif got:
                fired[eid] = got
    if len(unread) == len(cands):
        return None, 'the reader did not answer on any test'
    # A PARTIAL FAILURE MUST NOT VOID THE WHOLE RUN. select_failures discards any run that comes
    # back with an error, so returning one here for a single unreadable test would throw away
    # twelve good readings — the opposite of what one-call-per-test is for. The unread tests are
    # reported on screen and counted as not fired, which is what they are: unread, not absent.
    if unread:
        print(f'    {len(unread)} of {len(cands)} mistake tests could not be read '
              f'— counted as not fired: {[u.split(":")[-1] for u in unread]}', flush=True)
    return fired, None


def select_failures(beats_text, base, repeats=FAILURE_REPEATS):
    cands = candidates('failure', base)
    runs, evid, errs = [], {}, 0
    for _ in range(max(1, repeats)):
        fired, err = _apply_one_by_one(beats_text, cands, 'select_failures')
        if err:
            errs += 1
            continue
        good = {k: v for k, v in fired.items() if v['quote_verified'] is True}
        runs.append(set(good))
        for k, v in good.items():
            evid.setdefault(k, v)
    if not runs:
        return dict(question='what is going wrong', answer=None, uncertain=True,
                    reason='the reader did not answer on any repeat', repeats=repeats)

    everywhere = set.intersection(*runs)
    sometimes = set().union(*runs) - everywhere
    n = len(everywhere)
    reported = sorted(everywhere) if n >= REPORT_FLOOR else []
    weak = [] if n >= REPORT_FLOOR else sorted(everywhere)
    return dict(question='what is going wrong',
                answer=reported,
                evidence={k: evid[k] for k in reported},
                weak=weak,
                weak_evidence={k: evid[k] for k in weak},
                confident=n >= CONFIDENT_AT,
                fired_count=n,
                unstable=sorted(sometimes),
                unstable_evidence={k: evid[k] for k in sometimes},
                repeats=len(runs), failed_repeats=errs,
                uncertain=not reported,
                reason=('nothing fired' if not (everywhere or sometimes) else
                        f'only {n} pattern fired — re-measured against this reader, a single '
                        f'firing hits winning scripts and losing scripts at the SAME rate, so it '
                        f'is the noise floor and is reported as weak rather than as a finding'
                        if n and n < REPORT_FLOOR else ''),
                candidates_considered=len(cands))


HANDOVER_SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio drama. It ENDS where the story "
 "hands over to an existing base episode. Below are the possible handover points, each with the "
 "corpus text describing when a beat plan is arriving at that one.\n\n"
 "THE HANDOVER SCENE ITSELF IS NOT IN THESE BEATS - it is what comes next. Do not look for it. "
 "Judge only which handover these beats are ARRIVING AT, from where and how they end.\n\n"
 "Rules:\n"
 "- Choose exactly ONE, unless the ending genuinely fits none, or genuinely fits more than one.\n"
 "- Quote VERBATIM from the final beats the line that shows where the plan is heading.\n"
 "- Reply with ONE LINE PER OPTION and nothing else, exactly:\n"
 "  <number> | yes|no | <beat number or 0> | <verbatim quote, or the word absent>")


def select_handover(beats_text, base):
    cands = candidates('handover', base)
    fired, err = _apply_tests(beats_text, cands, 'select_handover', system=HANDOVER_SYSTEM)
    if err:
        return dict(question='where they hand over', answer=None, uncertain=True, reason=err)
    good = {k: v for k, v in fired.items() if v['quote_verified'] is True}
    dropped = sorted(k for k, v in fired.items() if v['quote_verified'] is False)
    # exactly one handover is expected; more than one is a real ambiguity, not a pick-the-first
    return dict(question='where they hand over',
                answer=sorted(good) if len(good) == 1 else None,
                candidates=sorted(good) if len(good) > 1 else None,
                evidence=good, uncertain=len(good) != 1,
                dropped_unverified_quote=dropped,
                reason=(('no handover scene matched' if not dropped else
                         f'matched {len(dropped)} but the quote was not in the beats')
                        if not good else
                        f'{len(good)} handover scenes matched; the beats do not settle which'
                        if len(good) > 1 else ''),
                candidates_considered=len(cands))


def select_hook(ps_label, base, code=None):
    """`ps_label` is what the beat table records ('PS 3', 'Base'). The WORDS come from the
    script document — see hook_text. Passing the label straight through is what made this
    question unanswerable on every cached script."""
    ps_text, note = hook_text(code, ps_label) if code else (None, 'no script code given')
    if ps_text is None:
        return dict(question='does the hook hold', answer=[], uncertain=False,
                    reason=note, candidates_considered=0)
    if not (ps_text or '').strip():
        return dict(question='does the hook hold', answer=[], uncertain=False,
                    reason='no hook submitted', candidates_considered=0)
    cands = candidates('ps_win', base) + candidates('ps_fail', base)
    fired, err = _apply_tests(ps_text, cands, 'select_hook')
    if err:
        return dict(question='does the hook hold', answer=None, uncertain=True, reason=err)
    good = {k: v for k, v in fired.items() if v['quote_verified'] is True}
    return dict(question='does the hook hold', answer=sorted(good), evidence=good,
                uncertain=not good, reason='' if good else 'no hook pattern matched',
                candidates_considered=len(cands))


def select_arc(code, base, beats_text=None):
    """The arc question is answered by the shape router, which needs no knowledge-base text.

    It returns four kinds of answer and all four are honest: a shape, two shapes too close to
    call, an arc unlike anything in the corpus, or not enough in the beats to say. Only the
    first names an entry to fetch; the rest say so rather than guessing, and the other three
    questions run regardless."""
    try:
        import classify as _cl
        import distprofiles as _dp
        answers, evidence = _cl.classify(base, beats_text, code=code)
    except Exception as e:
        return dict(question='which arc they are building', answer=None, uncertain=True,
                    reason=f'router unavailable: {type(e).__name__}: {e}'[:160])

    # Scored by what each shape's OWN MEMBERS answered, not by a single matching label —
    # see distprofiles.py. Abhi's call 2026-09-06, against my position that the corpus was
    # simply too thin: 41% -> 60% -> 72% correct on the known set, and the three shape pairs
    # that nothing could separate now separate by 0.23, 0.38 and 0.46.
    r = _dp.route_arc(base, answers)
    v = r['verdict']
    if v == 'routed':
        eid = f'arc:{base}:{r["template"]}'
        if eid not in kb.load_index():
            return dict(question='which arc they are building', answer=None, uncertain=True,
                        reason=f'router named {r["template"]}, which is not an indexed entry')
        # `ranked` from distprofiles is a list of (shape, score) tuples, not the dicts the old
        # profile router returned. Reading it as dicts crashed EVERY cleanly-routed script, and
        # was missed because the one arc tested after the change came back ambiguous and took
        # the branch below. Any test of a new router must exercise all of its exits.
        ranked = r.get('ranked') or []
        runner = ranked[1][0] if len(ranked) > 1 else None
        return dict(question='which arc they are building', answer=[eid], uncertain=False,
                    reason='', router=v, confidence=r.get('confidence'),
                    runner_up=runner,
                    scores={sh: round(sc, 2) for sh, sc in ranked[:3]},
                    # HOW WELL IT ACTUALLY FITS, AND WHERE IT DOES NOT. An arc the corpus has
                    # never seen still matches something — measured, nothing in 58 scripts ever
                    # scored low enough to be called novel, and a deliberately new test arc
                    # scored 0.65. So the tool cannot tell a writer their arc is new, and a
                    # threshold for it cannot be calibrated without novel examples to calibrate
                    # on. What it CAN do is stop hiding the strength of the match and name the
                    # points of departure, which are true either way.
                    strength=_dp.strength(base, answers),
                    differs_from_shape=_dp.differences(base, answers, r['template']),
                    evidence=evidence)
    if v == 'ambiguous':
        return dict(question='which arc they are building', answer=None, uncertain=True,
                    candidates=[f'arc:{base}:{c}' for c in r['candidates']], router=v,
                    strength=_dp.strength(base, answers),
                    differs_from_shape=_dp.differences(base, answers, r['candidates'][0]),
                    reason=r.get('reason', 'two shapes too close to call')[:200],
                    separating_questions=r.get('separating_questions'))
    return dict(question='which arc they are building', answer=None, uncertain=True,
                router=v, reason=r.get('reason', v),
                nearest=(f'arc:{base}:{r["nearest"]}' if r.get('nearest') else None))


# THE BASE SCENE ITSELF — the text the writer is handing into.
#
# The routing table says of the handover entry's own base description: "never quoted; base text
# comes from base_verbatim_extracts.md". So the corpus explicitly points at 13 verbatim base
# scenes as the thing to show — 20,905 characters of the actual scene each Q1 leads into — and
# the tool delivered none of it. A writer being told "your beats must arrive here" and never
# shown what "here" is has been asked to aim at something they cannot see.
#
# The match is by name, not by guess: every base scene's title carries its entry point, and the
# handover entries carry the same words. A handover with no matching scene is reported, never
# paired with a near-miss.
def base_scene_for(handover_eid):
    """The verbatim base scene a handover leads into — ONLY when the corpus says so plainly.

    Returns (entry_id, '') or (None, why-not). It refuses on anything less than a clear match,
    and the refusal is the point: a first attempt by title overlap paired the TOWEL DELIVERY
    handover with the NORA SCENE / MARCY HUMILIATION base text, because both mention Marcy.
    Showing a writer the wrong scene to aim at is worse than showing none, so ambiguity returns
    nothing and says why.

    THE MAPPING IS NOT IN THE CORPUS. Handover entries name base codes loosely - one lists four,
    two name none - so there is no exact link to read. Until somebody who knows the base states
    it, only unambiguous matches are delivered.
    """
    idx = kb.load_index()
    h = idx.get(handover_eid)
    if not h:
        return None, 'no such handover entry'

    # CONFIRMED BY ABHI, 2026-09-07, reading the base scenes side by side. These three could not
    # be resolved from the corpus and are not inference: he named each one. The towel delivery is
    # the instructive case — its handover is 'Towel Delivery Entry (Talia Finds Marcy with
    # Damon)', and the FINDING is ROF-E; ROF-D is the errand assignment, which is the last beat
    # the WRITER must deliver, not the first thing the base gives back. My title-overlap guess
    # had paired it with the Nora scene instead, because both mention Marcy.
    for needle, scene_title in (('Kitchen Entry', 'ROF-A'),
                                ('Towel Delivery Entry', 'ROF-E'),
                                ('Hospital Entry', 'FITP-Hospital')):
        if h['title'].startswith(needle):
            hit = [e for e, v in idx.items()
                   if v['kind'] == 'base_scene' and v['title'].startswith(scene_title)]
            if len(hit) == 1:
                return hit[0], ''
            return None, f'{scene_title} is named for this handover but not found in the corpus'

    import re as _re
    title = h['title']
    codes = set(_re.findall(r'\b((?:ROF|FITP)-[A-Za-z]{1,10})\b', title))
    scenes = {eid: v for eid, v in idx.items()
              if v['kind'] == 'base_scene'
              and v['title'].upper().startswith(h['base'].upper())}

    # 1. the handover's OWN TITLE carries a base code, and exactly one scene has it
    for c in codes:
        hit = [e for e, v in scenes.items()
               if _re.match(rf'{_re.escape(c)}\b', v['title'], _re.I)]
        if len(hit) == 1:
            return hit[0], ''

    # 2. the distinctive words of the two titles agree strongly and uniquely
    stop = {'entry', 'base', 'scene', 'with', 'from', 'that', 'this', 'talia', 'marcy',
            'damon', 'finds', 'post', 'the'}
    def words(t):
        return {w for w in _re.findall(r'[a-z]+', t.lower()) if len(w) > 3 and w not in stop}
    want = words(title)
    scored = sorted(((len(want & words(v['title'])), e) for e, v in scenes.items()), reverse=True)
    if scored and scored[0][0] >= 2 and (len(scored) == 1 or scored[0][0] > scored[1][0]):
        return scored[0][1], ''
    return None, ('the corpus does not say which base scene this handover leads into — '
                  'no scene is shown rather than the wrong one')


def fetch_plan(selections):
    """Turn the four answers into the exact list of (entry, fields) to hand the writer step.

    An entry that FIRED has a fix to build, so it carries its prescribe material. The arc entry
    carries prescribe material only when something is actually wrong — otherwise the brief
    would haul every worked example and every way-it-breaks block for an arc with no fix."""
    plan = []
    idx = kb.load_index()
    anything_wrong = any(sel.get('answer') for sel in selections
                         if sel.get('question') == 'what is going wrong')
    for sel in selections:
        for eid in (sel.get('answer') or []):
            if eid not in idx:
                continue
            kind = idx[eid]['kind']
            has_fix = True if kind != 'arc' else anything_wrong
            src = DELIVER_FIELDS if has_fix else DELIVER_NO_FIX
            want = [f for f in src.get(kind, []) if f in idx[eid]['fields']]
            plan.append((eid, want or sorted(idx[eid]['fields'])))
            # and the actual base scene it leads into, so the writer can see what they aim at
            if kind == 'handover':
                scene, _why = base_scene_for(eid)
                if scene:
                    plan.append((scene, sorted(idx[scene]['fields'])))

        # A SHORTLIST IS AN ANSWER, AND IT WAS BEING THROWN AWAY. When two shapes sit too close
        # to name, the tool knows BOTH candidates and knows which questions separate them - and
        # the writer was told none of it: measured on RCPI1937, whose brief mentioned neither
        # candidate. Both now come through, but only their MECHANISM, not their full fix
        # material: the writer is being asked which of two arcs they are building, not handed
        # two sets of requirements to reconcile.
        for eid in (sel.get('candidates') or []):
            if eid not in idx or idx[eid]['kind'] != 'arc':
                continue
            want = [f for f in SHORTLIST_FIELDS if f in idx[eid]['fields']]
            if want:
                plan.append((eid, want))
    return plan


def main(code, base=None):
    import beatsource
    d = beatsource.load(code)
    base = base or d.get('base', 'rof')
    base = 'fitp' if 'fitp' in str(base).lower() else 'rof'
    beats = beatsource.render(code, 'pick')
    ps = (d.get('ps') or '') if isinstance(d.get('ps'), str) else ''

    sels = [select_arc(code, base, beats), select_failures(beats, base),
            select_handover(beats, base), select_hook(ps, base, code)]

    print(f'\nSUBMISSION {code} — base {base.upper()}, {len(d["beats"])} beats\n')
    for s in sels:
        mark = '?' if s.get('uncertain') else '+'
        print(f'  {mark} {s["question"]:<30} ', end='')
        if s.get('answer'):
            print(', '.join(a.split(':')[-1] for a in s['answer']))
        elif not s.get('uncertain'):
            print(f'nothing to look up — {s.get("reason","")}')
        else:
            print(f'CANNOT TELL — {s.get("reason","")}')
        if s.get('unstable'):
            print(f'      came and went across repeats, not reported as findings: '
                  f'{[x.split(":")[-1] for x in s["unstable"]]}')
        if s.get('dropped_unverified_quote'):
            print(f'      dropped, quote not in the beats: '
                  f'{[x.split(":")[-1] for x in s["dropped_unverified_quote"]]}')

    plan = fetch_plan(sels)
    total = sum(len(kb.fetch(e, f, caller='fetch_plan')) for e, f in plan)
    whole = sum(os.path.getsize(os.path.join(kb.KB, f)) for f in os.listdir(kb.KB)
                if f.endswith('.md') and f not in kb.EXCLUDE)
    print(f'\n  entries to hand the writer step: {len(plan)}')
    for e, f in plan:
        print(f'      {e}  ({len(f)} fields)')
    print(f'\n  context for the writing step : {total:,} chars (~{total//4:,} tokens)')
    print(f'  whole knowledge base         : {whole:,} chars (~{whole//4:,} tokens)')
    if total:
        print(f'  reduction                    : {whole/total:.0f}x')
    json.dump(dict(code=code, base=base, selections=sels,
                   plan=[[e, f] for e, f in plan]),
              open(os.path.join(HERE, f'select_{code}.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
