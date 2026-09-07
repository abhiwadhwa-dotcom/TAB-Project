"""
WHAT COUNTS AS A QUOTE, AND WHETHER IT IS ONE — shared by the writing step and the audit, so the
two can never disagree about what a drifted quote is.

Written as a rule first (system_prompt.md, `## QUOTING`). Measured on the next brief: 4 of 32
quotes still drifted — a pronoun swapped for a name, a full stop turned into a dash, a quote
extended past where the corpus ends, a question composed outright. Each one reads, in the
sentence, like ordinary sentence-fitting. So quoting stops being something the model is asked to
do and becomes something the tool counts: written, checked, and handed back to be fixed.
"""
import re

# Conventional re-styling that is NOT an alteration: curly/straight marks, dash width, an
# ellipsis character, and a quote nested inside a quote being re-marked. Levelled on both sides.
_SWAP = {'’': "'", '‘': "'", '“': '"', '”': '"', '—': '-', '–': '-', '…': '...'}


def norm(t):
    for a, b in _SWAP.items():
        t = t.replace(a, b)
    t = t.replace('"', '').replace("'", '')
    return re.sub(r'\s+', ' ', t).strip().lower()


def extract(text, floor=25):
    """Quoted runs, paired by alternation.

    NOT by a regex per quote style. The first version used one, so on a brief mixing straight and
    curly marks it matched the prose BETWEEN one quote's close and the next one's open and
    reported 48 fabrications where there were seven.
    """
    parts = text.replace('“', '"').replace('”', '"').split('"')
    out = [p for i, p in enumerate(parts) if i % 2 == 1]
    return [q for q in dict.fromkeys(out) if len(norm(q)) >= floor]


def is_verbatim(q, big):
    """`big` is the normalised haystack. An ellipsis joins runs that must each be exact."""
    n = norm(q).strip(' .,;:!?-')
    if len(n) < 25 or n in big:
        return True
    if '...' in n:
        # Fragments are held to a LOWER floor than whole quotes. At the same floor, `A... B` let
        # a short paraphrased half through untested — the selftest caught exactly that, with a
        # 23-character fragment passing as "too short to judge".
        return all(len(p.strip()) < 12 or p.strip() in big for p in n.split('...'))
    return False


def haystack(*sources):
    return norm('\n'.join(s for s in sources if s))


def drifted(text, big, floor=25):
    """The quoted runs in `text` that are not copies of anything in `big`."""
    return [q for q in extract(text, floor) if not is_verbatim(q, big)]


def selftest():
    """Controls. If these do not hold, no count this module produces means anything."""
    probe = 'He said “alpha of the north” and prose between, then "a second quoted run" ends.'
    got = extract(probe, floor=10)
    assert got == ['alpha of the north', 'a second quoted run'], got

    big = haystack('He saw through every single one. Then it hits Damon like wildfire tonight.')
    assert is_verbatim('He saw through every single one', big)
    assert not is_verbatim('seen through every single one, and he knew it then', big)
    assert not is_verbatim('it hits him like wildfire tonight, all at once', big)
    assert is_verbatim('He saw through every single one... it hits Damon like wildfire', big)
    assert not is_verbatim('He saw through every one... it hits Damon like wildfire tonight', big)
    # a nested quote re-styled is not an alteration
    big2 = haystack('the question is "when will the suffering stop?" — not "what IS she?"')
    assert is_verbatim("the question is 'when will the suffering stop?' - not 'what IS she?'", big2)
    return True


if __name__ == '__main__':
    print('quotes.py controls pass:', selftest())
