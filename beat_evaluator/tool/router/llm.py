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

def ask(system, user, max_tokens=900, model=None, retries=3, timeout=None):
    """One call. Returns (text, usage). Retries on transient failure.

    NOTE: this endpoint rejects `temperature` ("deprecated for this model"), so the
    classifier cannot be pinned to 0. Answer variation between runs is expected and
    MUST be measured - see the 3-run stability check in score.py.
    """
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
