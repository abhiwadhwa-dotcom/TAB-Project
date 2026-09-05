"""
Blind shape classifier.

Answers the routing questions from a beat plan ALONE. It never sees the profile
matrix, the template names, the exemplar script codes, or the provenance notes -
because those would tell it the answer. Blindness is asserted in code below, not
merely intended: if a template name ever leaks into the prompt, this raises.
"""
import json, os, re, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import llm
import beatsource

SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio-drama episode and answer "
 "factual questions about its construction. You are NOT judging quality - never say whether "
 "the arc is good, strong, weak or effective. Answer only what is observably in the beats.\n\n"
 "Rules:\n"
 "- Choose exactly one option per question, copied verbatim from that question's option list.\n"
 "- If the beats genuinely do not settle a question, answer \"unknown\". Do not guess. "
 "\"unknown\" is a correct and useful answer.\n"
 "- Cite the beat number that decided each answer. Use 0 if no single beat decided it.\n"
 "- Reply with ONE LINE PER QUESTION and nothing else. No preamble, no JSON, no markdown.\n"
 "- Each line is exactly:  <question_id> | <answer> | <beat number> | <reason, max 12 words>\n"
 "- Never use the | character inside the reason."
)

def _questions(base):
    q = json.load(open(os.path.join(HERE, f"questions_{base}.json")))
    # STRIP provenance - derived_from / decisive_for / resolves_pair name templates.
    return [{"id": x["id"], "text": x["text"], "options": x["options"]} for x in q["questions"]]

LEAK = re.compile(r'\bTemplate\s+[A-G]\b|\bFITP-T\d\b|\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b')

def build_prompt(base, beats, code=None):
    qs = _questions(base)
    # Full read enforced: beatsource.render raises if any beat or column would be dropped.
    body = beatsource.render(code, "classify") if code else None
    # The rendered header names the script, which trips the blindness check below on EVERY real
    # submission - the check and the renderer were built a fortnight apart and never met. Scrub
    # script codes from the body rather than exempting it: a reader that can name the script can
    # recall its shape, which is exactly what blindness is for.
    if body:
        body = re.sub(r"\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b", "this submission", body)
    lines = [f"BASE: {base.upper()}", ""]
    if body:
        lines.append(body)
    else:
        raise AssertionError("classify requires a script code so the full read can be verified")
    lines += ["", "QUESTIONS:"]
    for q in qs:
        lines.append(f"- id: {q['id']}")
        lines.append(f"  question: {q['text']}")
        lines.append(f"  options: {q['options'] + ['unknown']}")
    lines += ["", "Reply with exactly %d lines, one per question id above, in this form:" % len(qs),
              "question_id | answer | beat_number | short reason"]
    p = "\n".join(lines)
    leaked = LEAK.findall(p)
    if leaked:
        raise AssertionError(f"BLINDNESS VIOLATION - prompt names {set(leaked)}")
    return p, qs

CACHE = os.path.join(HERE, "answer_cache")

def classify(base, beats, max_tokens=1400, code=None, run=0, use_cache=True):
    """Classification is the expensive step; scoring is free. Cache keyed on the
    prompt's own hash, so any question edit invalidates the entry automatically."""
    prompt, qs = build_prompt(base, beats, code)
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(f"{code}|{run}|{prompt}".encode()).hexdigest()[:16]
    cf = os.path.join(CACHE, f"{key}.json")
    if use_cache and os.path.exists(cf):
        c = json.load(open(cf))
        return c["answers"], c["evidence"]
    txt, _ = llm.ask(SYSTEM, prompt, max_tokens=max_tokens)
    raw = {}
    for line in txt.splitlines():
        if "|" not in line: continue
        parts = [x.strip() for x in line.split("|")]
        qid = parts[0].lstrip("-* ").strip("`")
        if len(parts) >= 2:
            beat = None
            if len(parts) >= 3:
                m = re.search(r"\d+", parts[2])
                beat = int(m.group()) if m else None
            raw[qid] = {"answer": parts[1], "beat": beat,
                        "why": parts[3] if len(parts) > 3 else ""}
    answers, evidence = {}, {}
    valid = {q["id"]: set(q["options"]) | {"unknown"} for q in qs}
    for q in qs:
        v = raw.get(q["id"])
        a = (v or {}).get("answer") if isinstance(v, dict) else v
        if a not in valid[q["id"]]:
            a = "unknown"
        answers[q["id"]] = a
        if isinstance(v, dict):
            evidence[q["id"]] = {"beat": v.get("beat"), "why": v.get("why")}
    json.dump({"code": code, "run": run, "answers": answers, "evidence": evidence,
               "raw": raw}, open(cf, "w"), indent=1)
    return answers, evidence

def load_beats(code):
    d = json.load(open(os.path.join(HERE, "../../data/beat_tables", code + ".json")))
    return d["beats"], d.get("base")
