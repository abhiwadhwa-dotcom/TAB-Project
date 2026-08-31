"""
Systematic audit of BOTH template files - every template, every field.

The recheck only tested the 8 cells the router happens to ask about. If the cause is
"written from some scripts and never read back against all of them", it will show as a
pattern across every field. Four mechanical checks, no model, no judgement:

  A. SELF-CONTRADICTING BEAT LABEL - a field whose name says one beat/stage while its own
     text cites a different beat number. (This is how FITP T3 was caught.)
  B. COVERAGE - what fraction of a template's own scripts each field actually cites.
     A field describing 6 scripts while naming 2 is generalising from a subset.
  C. BEAT OUT OF RANGE - a cited beat number higher than that script's beat count.
  D. FOREIGN SCRIPT - a field citing a script that is not in this template's roster.
"""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.join(HERE, "../../model/knowledge_base")
BT = os.path.join(HERE, "../../data/beat_tables")

CODE = re.compile(r'\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b')
BEATN = re.compile(r'\bbeats?\s+(\d{1,2})\b', re.I)

def beat_counts():
    n = {}
    for f in os.listdir(BT):
        if f.endswith(".json"):
            n[f[:-5]] = len(json.load(open(os.path.join(BT, f)))["beats"])
    return n

def split_templates(path, kind):
    t = open(path).read()
    if kind == "rof":
        idx = [(m.start(), m.group(1)) for m in re.finditer(r'^Template ([A-G]) — ', t, re.M)]
        end = t.find("## APPENDIX: ROF TEMPLATE ROUTER")
    else:
        idx = [(m.start(), m.group(1)) for m in re.finditer(r'^## (FITP-T\d)', t, re.M)]
        end = t.find("## STANDALONE OBSERVED VARIANTS")
    out = {}
    for i, (s, name) in enumerate(idx):
        out[name] = t[s: idx[i+1][0] if i+1 < len(idx) else end]
    return out

# Field headings appear in four shapes in this corpus: NAME:, **NAME:**, **NAME**:, and
# plain-text NAME:. An earlier version required the colon OUTSIDE the asterisks and so
# matched none of the FITP fields - it reported 0 label-vs-citation conflicts while the
# known FITP T3 case sat in the file. Check A now asserts that case before reporting.
FIELD = re.compile(r'^\s*(?:\*\*)?([A-Z][A-Za-z0-9 \-/&\']{4,70}?)(?:\*\*)?\s*:\s*(?:\*\*)?\s*(.*)$', re.M)

# Fields that are SUPPOSED to name one or two scripts. Excluded from the coverage check -
# a "CANONICAL EXEMPLAR" naming one exemplar is correct, not a gap.
BY_DESIGN_SINGLE = {"CANONICAL EXEMPLAR", "SUPPORTING SCRIPTS", "Distinct concepts",
                    "Scripts in this template", "PS patterns present", "For PS scripts"}

def fields(body):
    """Return [(field_name, field_text)] - text runs to the next field or blank-line block."""
    ms = list(FIELD.finditer(body))
    out = []
    for i, m in enumerate(ms):
        seg = body[m.end(): ms[i+1].start() if i+1 < len(ms) else len(body)]
        out.append((m.group(1).strip(), (m.group(2) + "\n" + seg)[:4000]))
    return out

def audit():
    bc = beat_counts()
    findings = collections.defaultdict(list)
    for kind, path in (("rof", "rof_winner_templates.md"), ("fitp", "fitp_winner_templates.md")):
        prof = json.load(open(os.path.join(HERE, f"profiles_{kind}.json")))["templates"]
        for tname, body in split_templates(os.path.join(KB, path), kind).items():
            # profiles_fitp.json keys its shapes "T3"; the file heads them "FITP-T3". An
            # earlier version did not map between them, so `roster` came back empty and the
            # ENTIRE FITP file was skipped by every check - which is why it reported zero
            # FITP findings rather than an error. The control assertion below now catches this.
            key = tname.replace("Template ", "").replace("FITP-", "")
            roster = set(prof.get(key, {}).get("scripts", []))
            if not roster: continue
            for fname, ftext in fields(body):
                cited = set(CODE.findall(ftext))
                beats = [int(x) for x in BEATN.findall(ftext)]
                # A - label says a beat, text cites a different one
                lab = re.search(r'beat\s+(\d+)', fname, re.I)
                if lab and beats:
                    other = [b for b in beats if b != int(lab.group(1))]
                    if other and int(lab.group(1)) not in beats:
                        findings["A_label_vs_citation"].append(
                            (kind, key, fname, f"field says beat {lab.group(1)}, text cites beat(s) {sorted(set(other))}"))
                # B - coverage
                inr = cited & roster
                if (fname not in BY_DESIGN_SINGLE and not CODE.fullmatch(fname)
                        and len(roster) >= 3 and inr and len(inr) < len(roster) / 2):
                    findings["B_low_coverage"].append(
                        (kind, key, fname, f"cites {len(inr)} of {len(roster)} scripts: {sorted(inr)}"))
                # C - beat out of range
                # C is only trustworthy where the field cites exactly ONE script. Where a field
                # names three scripts and one beat number, this code would otherwise attribute
                # that number to all three and manufacture findings. It also cannot tell the
                # document's own beat numbering from the beat table's segmentation, so every
                # hit here is a LEAD TO CHECK BY HAND, never a confirmed error.
                if len(inr) == 1:
                    c = next(iter(inr))
                    if c in bc:
                        over = [b for b in beats if b > bc[c]]
                        if over:
                            findings["C_beat_out_of_range"].append(
                                (kind, key, fname, f"{c} has {bc[c]} beats, text cites beat {max(over)}"))
                # D - foreign script
                foreign = cited - roster
                if foreign:
                    findings["D_foreign_script"].append(
                        (kind, key, fname, f"cites {sorted(foreign)} which are not in this shape's roster"))
    return findings

if __name__ == "__main__":
    f = audit()
    # CONTROL. FITP T3's beat-1 field cites beat 5 in its own sentence; it was verified by
    # hand. If check A cannot find it, check A is broken and its count means nothing.
    ctrl = [r for r in f.get("A_label_vs_citation", []) if r[1] == "T3" and r[0] == "fitp"]
    print("CONTROL - does check A find the hand-verified FITP T3 case?  " +
          ("YES: " + ctrl[0][3] if ctrl else "NO -> CHECK A IS BROKEN, ITS COUNT IS MEANINGLESS"))
    T = {"A_label_vs_citation": "A. FIELD LABEL CONTRADICTS ITS OWN CITATION",
         "B_low_coverage": "B. FIELD DESCRIBES THE SHAPE BUT CITES UNDER HALF ITS SCRIPTS",
         "C_beat_out_of_range": "C. CITED BEAT EXCEEDS THAT SCRIPT'S BEAT COUNT (single-script fields only; LEADS, not confirmed errors - the document may use its own numbering)",
         "D_foreign_script": "D. FIELD CITES A SCRIPT NOT IN THIS SHAPE'S ROSTER"}
    for k, title in T.items():
        rows = f.get(k, [])
        print(f"\n{'='*100}\n{title}   -   {len(rows)} found")
        for kind, t, fn, why in rows[:26]:
            print(f"  {kind:4s} {t:4s} {fn[:38]:40s} {why[:70]}")
        if len(rows) > 26: print(f"  ... and {len(rows)-26} more")
    json.dump({k: v for k, v in f.items()}, open(os.path.join(HERE, "audit_templates.json"), "w"), indent=1)
