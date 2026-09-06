"""Thin client for the Madeye OpenAI-compatible endpoint. Reads .env; never hardcodes the key."""
import os, json, time
from openai import OpenAI

ROOT = "/Users/abhiwadhwa/Documents/TAB-Project"

def _env():
    e = {}
    with open(os.path.join(ROOT, ".env")) as f:
        for l in f:
            if "=" in l and not l.strip().startswith("#"):
                k, v = l.strip().split("=", 1)
                e[k] = v
    return e

E = _env()
_client = OpenAI(base_url=E["MADEYE_BASE_URL"], api_key=E["MADEYE_API_KEY"], timeout=120)
COST = {"in": 3.0/1_000_000, "out": 15.0/1_000_000}   # sonnet, USD per token
_spend = {"in": 0, "out": 0}

class SeedIsIgnored(RuntimeError):
    """Raised if anyone passes `seed`. See NO DETERMINISM CONTROL below."""


def ask(system, user, max_tokens=900, model=None, retries=3, timeout=None, **kw):
    """One call. Returns (text, usage). Retries on transient failure.

    NO DETERMINISM CONTROL EXISTS ON THIS ENDPOINT. Measured 2026-09-06, all three:

        temperature  REJECTED  (400 from the upstream model)
        top_p        REJECTED  (400 from the upstream model)
        seed         ACCEPTED AND IGNORED

    The third is the dangerous one. `seed=42` is accepted without complaint and returns a
    DIFFERENT answer each time - measured directly, same prompt, same seed, two different
    replies. Code that sets a seed therefore looks reproducible and is not, and a stability
    figure taken from it would be fiction. Passing `seed` raises here rather than lying.

    Answer variation between runs is real and must be handled STRUCTURALLY - by asking a
    simpler question, or by asking more than once and keeping only what agrees - never by a
    parameter. Measured cost of ignoring this: of 12 scripts read twice by the failure step,
    only 4 returned the same number of findings.
    """
    if 'seed' in kw:
        raise SeedIsIgnored(
            'seed is accepted by this endpoint and has no effect - measured 2026-09-06. '
            'Do not use it to make a run reproducible; repeat the call and keep what agrees.')
    if kw:
        raise TypeError(f'unexpected argument(s): {sorted(kw)}')

    # A BIGGER OUTPUT ALLOWANCE IS NOT A FIX AND IS USUALLY A HARM. Measured 2026-09-06 on one
    # identical prompt: max_tokens=8,000 finished in 59s using 4,552 output tokens;
    # max_tokens=64,000 finished the SAME job in 976s - sixteen times slower, no more content.
    # Given room to reason this model uses it, and the longer a call runs the more often it
    # comes back empty. An "escalate the allowance on finish_reason=length" fix was written and
    # is WITHDRAWN on that measurement: it made a transient failure more likely, not less.
    #
    # Empty completions are a frequent transient here regardless of prompt - 12 of 20 and 8 of
    # 20 calls on unrelated work the same day, and one brief that failed three times running
    # then succeeded unchanged. RETRY is the remedy. Set max_tokens to what the output actually
    # needs and no more.
    last = None
    for a in range(retries):
        try:
            # A long prompt with a large output allowance can exceed the client's default
            # 120s and fail as a read timeout AFTER the model has done the work. Callers that
            # send a big prompt pass their own.
            cl = _client.with_options(timeout=timeout) if timeout else _client
            r = cl.chat.completions.create(
                model=model or E["MADEYE_MODEL"],
                messages=[{"role": "system", "content": system},
                          {"role": "user", "content": user}],
                max_tokens=max_tokens,
                extra_body={"metadata": {"user_email": E["MADEYE_USER_EMAIL"]}})
            _spend["in"] += r.usage.prompt_tokens
            _spend["out"] += r.usage.completion_tokens
            txt = r.choices[0].message.content
            if not txt:
                # Empty completion: seen on 2 of 58 scripts in the first full run. It is a
                # transient endpoint result, not a refusal - retrying returns normal output.
                raise RuntimeError(f"empty completion (finish_reason={r.choices[0].finish_reason})")
            return txt, r.usage
        except Exception as e:
            last = e
            time.sleep(2 * (a + 1))
    raise last

def spend_usd():
    return _spend["in"]*COST["in"] + _spend["out"]*COST["out"]

def spend_report():
    return (f"in={_spend['in']:,} out={_spend['out']:,} tok  ~${spend_usd():.2f}")

def parse_json(text):
    """Models wrap JSON in prose or fences. Pull the first object out."""
    t = text.strip()
    if "```" in t:
        t = t.split("```")[1]
        if t.startswith("json"): t = t[4:]
    i, j = t.find("{"), t.rfind("}")
    if i < 0 or j < 0: raise ValueError(f"no JSON object in: {text[:200]}")
    return json.loads(t[i:j+1])
