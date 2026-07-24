#!/usr/bin/env python3
"""
tools/rework_diagnostic.py — TAB Rework Diagnostic Tool (Mode A: Brief)

Three-phase workflow:
  Phase 1 — 9 lens-reader agents run in parallel, text-first (no metrics)
  Phase 2 — Discriminant gate (pure Python) + LLM synthesis with metrics
  Phase 3 — Writer-facing brief in plain creative language

Usage:
  # Corpus script — body, metrics, and gates auto-loaded from CSVs:
  python tools/rework_diagnostic.py --script_code RCPI5761

  # New script — provide script text file, specify base and family:
  python tools/rework_diagnostic.py --script_file path/script.txt --base_id fitp --q1_family Cinderluna

  # New script, unknown family — Agent-L11 will attempt detection:
  python tools/rework_diagnostic.py --script_file path/script.txt --base_id fitp

  # Write output to a file:
  python tools/rework_diagnostic.py --script_code RCPI5761 --output out.txt

Environment variable required: ANTHROPIC_API_KEY
"""

import os, sys, csv, json, argparse, re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from openai import OpenAI

# ── Configuration ──────────────────────────────────────────────────────────────

ROOT = Path(__file__).parent.parent.parent  # diagnostic/tools/ -> diagnostic/ -> TAB-Project/
MADEYE_BASE_URL = "https://madeye.internal.pocketfm.org/v1"
PHASE1_MODEL    = "claude-haiku-4-5"   # Mechanical lens reads — Haiku sufficient
SYNTHESIS_MODEL = "claude-sonnet-5"    # Phase 2 synthesis + Phase 3 writer brief
_USER_EMAIL     = "abhi.wadhwa@pocketfm.com"  # Required on every Madeye call


def _client():
    return OpenAI(api_key=os.environ.get("MADEYE_API_KEY", ""), base_url=MADEYE_BASE_URL)

CHAR_COUNT_THRESHOLD = 10    # > 10 named characters → Tier 4 flag
Q1_PROP_HIGH         = 0.40  # Q1 > 40% of total → over-long
Q1_PROP_LOW          = 0.10  # Q1 < 10% of total → too thin

# ── Data loaders ───────────────────────────────────────────────────────────────

def load_csv_row(filepath, key_col, key_val):
    """Return the first CSV row where key_col == key_val, or {}."""
    with open(filepath, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row.get(key_col, "").strip() == key_val.strip():
                return dict(row)
    return {}

def load_model_file(name):
    return (ROOT / "diagnostic" / "model" / name).read_text(encoding="utf-8")

def extract_lens_section(text, lens_numbers):
    """Pull ## LENS N blocks from lens_rules.md for the given lens numbers."""
    chunks = []
    for n in lens_numbers:
        m = re.search(
            rf"(## LENS {n} —.*?)(?=\n## LENS \d+|## REMOVED|\Z)",
            text, re.DOTALL
        )
        if m:
            chunks.append(m.group(0).strip())
    return "\n\n---\n\n".join(chunks)

def get_corpus_data(script_code):
    """Load body, metrics, gates, and status for a corpus script."""
    status  = load_csv_row(ROOT / "data" / "status.csv", "script_code", script_code)
    metrics = load_csv_row(ROOT / "diagnostic" / "data" / "TAB_Layer1_Verdicts.csv", "Script Code", script_code)
    script_row = load_csv_row(
        ROOT / "diagnostic" / "data" / "TAB_Phase2_259_Scripts__Scripts.csv", "Script Code", script_code
    )
    return {
        "status":      status,
        "metrics":     metrics,
        "script_body": script_row.get("Script Body", ""),
        "winning_ps":  script_row.get("Winning PS Text", ""),
    }

# ── Dry-run helper: reconstruct gate inputs from status.csv coded fields ───────

def reconstruct_p1_from_status(status, total_word_count=0):
    """
    Build Phase 1 discriminant fields from status.csv coded values.
    Used by --dry_run to bypass Phase 1 LLM agents entirely.
    Only populates the fields the discriminant gate reads; other agents are stubs.
    """
    q1_wc = int(status.get("q1_word_count") or 0)
    q1_prop = (q1_wc / total_word_count) if total_word_count > 0 else 0.0

    return {
        "l4": {
            "flags": [],
            "cliffhanger_verbatim": "(coded — not reconstructed in dry run)",
            "cliffhanger_type":    status.get("cliffhanger_type", "") or "",
            "l4_break_point":      status.get("l4_break_point", "none") or "none",
        },
        "l6": {
            "flags": [],
            "pov_anchor":            status.get("pov_anchor", "") or "",
            "narration_person_shift":status.get("narration_person_shift", "stable") or "stable",
            "irony_direction":       status.get("irony_direction", "") or "",
        },
        "l7": {
            "flags": [],
            "suffering_type":          status.get("suffering_type", "") or "",
            "damon_appearance_timing": status.get("damon_appearance_timing", "") or "",
        },
        "l11": {
            "flags": [],
            "q1_architecture_verdict": status.get("q1_architecture_verdict", "insufficient_data") or "insufficient_data",
        },
        "l2l3": {
            "flags": [],
            "named_character_count": int(status.get("named_character_count") or 0),
            "q1_word_count":         q1_wc,
            "total_word_count":      total_word_count,
            "q1_proportion":         round(q1_prop, 3),
        },
        # Stubs — gate doesn't read these
        "l1": {"flags": []}, "l5": {"flags": []},
        "l9": {"flags": []}, "l10": {"flags": []},
    }


def format_dry_run_report(script_code, status, metrics, p1, gate, base_id, q1_family, confidence):
    """Print a readable dry-run report: inputs → gate flags → verdict."""
    sep  = "━" * 50
    thin = "─" * 50

    lines = [
        "",
        sep,
        f"DRY RUN — DISCRIMINANT GATE ONLY (no API calls)",
        sep,
        f"Script : {script_code}",
        f"Base   : {base_id}  |  Q1 Family: {q1_family}  |  Confidence: {confidence}",
    ]

    if metrics:
        lines.append(
            f"CPI    : ${metrics.get('CPI','N/A')}  |  "
            f"Spend: ${metrics.get('Spend','N/A')}  |  "
            f"Installs: {metrics.get('Installs','N/A')}"
        )

    # Inputs the gate actually reads
    lines += [
        "",
        "── Gate Inputs (from status.csv) " + "─" * 17,
        f"  q1_architecture_verdict : {p1['l11']['q1_architecture_verdict']}",
        f"  l4_break_point          : {p1['l4']['l4_break_point']}",
        f"  cliffhanger_type        : {p1['l4']['cliffhanger_type']}",
        f"  pov_anchor              : {p1['l6']['pov_anchor']}",
        f"  narration_person_shift  : {p1['l6']['narration_person_shift']}",
        f"  irony_direction         : {p1['l6']['irony_direction']}",
        f"  suffering_type          : {p1['l7']['suffering_type']}",
        f"  damon_appearance_timing : {p1['l7']['damon_appearance_timing']}",
        f"  named_character_count   : {p1['l2l3']['named_character_count']}",
        f"  q1_word_count           : {p1['l2l3']['q1_word_count']}  "
        f"/ total {p1['l2l3']['total_word_count']}  "
        f"→ q1_proportion {p1['l2l3']['q1_proportion']:.2f}",
    ]

    # Gate result
    lines += ["", "── Gate Flags " + "─" * 36]

    if gate.get("stop"):
        lines.append(f"  STOP — {gate.get('verdict')}  |  {gate.get('reason','')}")
    else:
        flags = gate.get("gate_flags", [])
        if not flags:
            lines.append("  (none — script passes all discriminant checks)")
        else:
            for i, f in enumerate(flags, 1):
                tier = {
                    "to_extract_routing": "INFO",
                    "base_mismatch": "Tier 1",
                    "chain_break": "Tier 1",
                    "split_pov": "Tier 1",
                    "repetitive_suffering": "Tier 1",
                    "damon_late": "Tier 2",
                    "narration_person_shift": "Tier 3",
                    "magic_mirror_comfort_irony": "Tier 3",
                    "character_economy_tier4": "Tier 4",
                    "q1_overlong_tier4": "Tier 4",
                    "q1_too_thin_tier4": "Tier 4",
                }.get(f["type"], "?")
                conf = f.get("confidence", "")
                conf_str = f"  [{conf}]" if conf else ""
                lines.append(f"  [{i}] {tier} — {f['type']}{conf_str}")
                lines.append(f"       {f.get('note') or f.get('break_point','') or ''}")

    # Verdict
    verdict = gate.get("verdict") if gate.get("stop") else "(needs Phase 2 LLM synthesis — run without --dry_run)"
    lines += [
        "",
        "── Verdict " + "─" * 38,
        f"  {verdict}",
        "",
        sep,
        "Dry run complete. Phase 1 (LLM), Phase 2 synthesis, and Phase 3 were skipped.",
        "Remove --dry_run to get the full writer-facing brief (requires ANTHROPIC_API_KEY).",
        sep,
        "",
    ]

    return "\n".join(lines)


# ── Phase 1 tool schemas ───────────────────────────────────────────────────────

_FLAGS_SCHEMA = {
    "type": "array",
    "description": "All findings for this lens. Empty array if no flags raised.",
    "items": {
        "type": "object",
        "properties": {
            "sub_lens":      {"type": "string", "description": "e.g. L1-A, L6-H"},
            "flag_text":     {"type": "string", "description": "Plain statement of the finding"},
            "evidence_quote":{"type": "string", "description": "Exact verbatim quote from the script"},
            "confidence":    {"type": "string", "enum": ["HIGH", "MEDIUM", "UNCERTAIN"]},
        },
        "required": ["sub_lens", "flag_text", "evidence_quote", "confidence"],
    },
}

def _make_tool(name, description, extra_props=None, extra_required=None):
    props    = {"flags": _FLAGS_SCHEMA}
    required = ["flags"]
    if extra_props:
        props.update(extra_props)
    if extra_required:
        required += extra_required
    return [{"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": props, "required": required},
    }}]

AGENT_TOOLS = {
    "l1": _make_tool("record_l1_findings", "Lens 1 — PS Science findings"),

    "l2l3": _make_tool("record_l2l3_findings", "Lenses 2+3 — Q1 Architecture + Base Compat findings",
        extra_props={
            "named_character_count": {"type": "integer", "description": "Distinct named characters in the full script"},
            "q1_word_count":  {"type": "integer",  "description": "Estimated Q1 section word count"},
            "total_word_count":{"type": "integer", "description": "Estimated total script word count"},
            "q1_proportion":  {"type": "number",   "description": "q1_word_count / total_word_count"},
        },
        extra_required=["named_character_count", "q1_word_count", "total_word_count", "q1_proportion"]),

    "l4": _make_tool("record_l4_findings", "Lens 4 — PS × Q1 × Cliffhanger Chain findings",
        extra_props={
            "cliffhanger_verbatim": {"type": "string", "description": "Final 2 lines of script quoted verbatim"},
            "cliffhanger_type": {
                "type": "string",
                "enum": ["tension_injection", "soft_handextend", "soft_anticipation", "other"],
            },
            "l4_break_point": {
                "type": "string",
                "enum": ["none", "ps", "q1", "cliffhanger", "execution_diffuse",
                         "ps+q1", "q1+cliffhanger", "ps+cliffhanger"],
            },
        },
        extra_required=["cliffhanger_verbatim", "cliffhanger_type", "l4_break_point"]),

    "l5": _make_tool("record_l5_findings", "Lens 5 — Question Architecture findings"),

    "l6": _make_tool("record_l6_findings", "Lens 6 — POV & Narration Mechanics findings",
        extra_props={
            "pov_anchor": {
                "type": "string", "enum": ["talia_suffering", "damon_dominant", "split_pov"],
            },
            "narration_person_shift": {
                "type": "string", "enum": ["stable", "q1_to_base_shift", "dual_pov", "unclear"],
            },
            "irony_direction": {
                "type": "string", "enum": ["dread", "comfort", "mixed"],
            },
        },
        extra_required=["pov_anchor", "narration_person_shift", "irony_direction"]),

    "l7": _make_tool("record_l7_findings", "Lens 7 — Emotional Beat Sequencing findings",
        extra_props={
            "suffering_type": {
                "type": "string", "enum": ["escalating", "repetitive", "to_extract"],
            },
            "damon_appearance_timing": {
                "type": "string",
                "description": "early = <20% mark, on_time = 20-35%, late = >35%",
                "enum": ["early", "on_time", "late", "to_extract"],
            },
        },
        extra_required=["suffering_type", "damon_appearance_timing"]),

    "l9":  _make_tool("record_l9_findings",  "Lens 9 — Opening Device findings"),
    "l10": _make_tool("record_l10_findings", "Lens 10 — Winner vs Loser PS findings"),

    "l11": _make_tool("record_l11_findings", "Lens 11 — Q1 Architecture vs Base findings",
        extra_props={
            "q1_architecture_verdict": {
                "type": "string",
                "enum": ["terminal", "base_mismatch", "viable", "insufficient_data", "to_extract"],
            },
            "q1_family_detected": {
                "type": "string",
                "description": "Best-match family when input q1_family='unknown'; 'family_unrecognized' if none",
            },
        },
        extra_required=["q1_architecture_verdict"]),
}

# ── Phase 1: single agent runner ───────────────────────────────────────────────

_LENS_NUMBERS = {
    "l1": [1], "l2l3": [2, 3], "l4": [4], "l5": [5],
    "l6": [6], "l7": [7],  "l9": [9], "l10": [10], "l11": [11],
}

def _run_one_agent(agent_key, script_body, base_id, q1_family, lens_rules, extra_ctx=""):
    client    = _client()
    section   = extract_lens_section(lens_rules, _LENS_NUMBERS[agent_key])
    tool_name = AGENT_TOOLS[agent_key][0]["function"]["name"]

    system = (
        "You are a TAB promotional script analyst applying specific lens rules.\n"
        "CRITICAL: Do NOT reference any performance metrics while writing findings.\n"
        "Text-first analysis only. Every evidence_quote must be verbatim from the script.\n"
        "Only raise flags the rules explicitly define — do not invent new ones."
    )
    ctx_block = f"ADDITIONAL CONTEXT:\n{extra_ctx}\n\n" if extra_ctx else ""
    user = (
        f"LENS RULES:\n{section}\n\n"
        f"{ctx_block}"
        f"---\nBase: {base_id} | Q1 Family: {q1_family}\n\n"
        f"SCRIPT BODY:\n{script_body}\n\n"
        f"---\nApply the rules above. Use {tool_name} to record your findings.\n"
        "For L4: quote the final 2 lines verbatim before classifying the cliffhanger."
    )

    resp = client.chat.completions.create(
        model=PHASE1_MODEL, max_tokens=4096,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
        tools=AGENT_TOOLS[agent_key],
        tool_choice="required",
        extra_body={"metadata": {"user_email": _USER_EMAIL}},
    )
    tool_calls = resp.choices[0].message.tool_calls
    if tool_calls:
        return {agent_key: json.loads(tool_calls[0].function.arguments)}
    return {agent_key: {"flags": [], "_error": "No tool_call returned"}}


def run_phase1(script_body, base_id, q1_family, lens_rules, q1_arch_map, ps_gallery):
    """Run all 9 Phase 1 agents in parallel. Return combined dict."""
    extra = {
        "l2l3": f"Q1 Architecture Map (abbreviated):\n{q1_arch_map[:3000]}",
        "l10":  f"PS Gallery (winning examples by family):\n{ps_gallery[:2000]}",
        "l11":  f"Q1 Architecture Map (full — authoritative for terminal/base_mismatch):\n{q1_arch_map}",
    }
    results = {}
    with ThreadPoolExecutor(max_workers=9) as ex:
        futs = {
            ex.submit(_run_one_agent, k, script_body, base_id, q1_family,
                      lens_rules, extra.get(k, "")): k
            for k in AGENT_TOOLS
        }
        for fut in as_completed(futs):
            k = futs[fut]
            try:
                results.update(fut.result())
                print(f"  ✓ {k.upper()}", file=sys.stderr)
            except Exception as e:
                results[k] = {"flags": [], "_error": str(e)}
                print(f"  ✗ {k.upper()}: {e}", file=sys.stderr)
    return results


# ── Phase 2 Step 0: Discriminant Gate (pure Python) ───────────────────────────

def run_discriminant_gate(p1, base_id, q1_family, confidence):
    """
    Apply tiered discriminant checks from discriminant_model.md §7.
    Returns dict with gate_flags, is_to_extract, stop (bool), and optional verdict/reason.
    """
    gate_flags = []

    # Step 1 — confidence short-circuit (should have been caught before Phase 1,
    #           but guard here too in case confidence was unknown at start)
    if str(confidence).strip().lower() == "low":
        return {"verdict": "INCONCLUSIVE (low_confidence)", "stop": True,
                "reason": "Spend < $150 — metrics are not reliable. Re-test at higher spend."}

    l11  = p1.get("l11",  {})
    l4   = p1.get("l4",   {})
    l6   = p1.get("l6",   {})
    l7   = p1.get("l7",   {})
    l2l3 = p1.get("l2l3", {})

    q1v          = l11.get("q1_architecture_verdict", "insufficient_data")
    is_to_extract = (q1v == "to_extract")

    # Step 2 — to_extract routing note
    if is_to_extract:
        gate_flags.append({
            "type": "to_extract_routing",
            "note": ("ROF extraction script — Tier 2 Damon-timing check and Tier 3 "
                     "family-specific discriminants are not applicable. Tier 1 only."),
        })

    # Step 3 — terminal KILL short-circuit
    if q1v == "terminal":
        return {"verdict": "KILL", "stop": True,
                "reason": "Q1 concept not viable on any tested base (L11-C terminal diagnosis)."}

    if q1v == "base_mismatch":
        gate_flags.append({
            "type": "base_mismatch", "confidence": "HIGH",
            "note": "Q1 placed on incompatible base. Check q1_architecture_map.md for the viable base.",
        })

    # Step 4 — PS × Q1 × Cliffhanger chain break (skip for to_extract: L4 not applicable)
    l4_break = l4.get("l4_break_point", "none") or "none"
    if l4_break not in ("none", "to_extract", "") and not is_to_extract:
        gate_flags.append({
            "type": "chain_break", "break_point": l4_break, "confidence": "HIGH",
            "cliffhanger_verbatim": l4.get("cliffhanger_verbatim", ""),
            "cliffhanger_type":     l4.get("cliffhanger_type", ""),
        })

    # Step 5 — split POV (Tier 1, zero false positives)
    if l6.get("pov_anchor") == "split_pov":
        gate_flags.append({
            "type": "split_pov", "confidence": "HIGH",
            "note": "Tier 1 kill flag — zero false positives in corpus.",
        })

    # Step 6 — repetitive suffering (Tier 1, zero false positives)
    if l7.get("suffering_type") == "repetitive":
        gate_flags.append({
            "type": "repetitive_suffering", "confidence": "HIGH",
            "note": "Tier 1 kill flag — zero false positives in corpus.",
        })

    # Step 7 — Damon timing, base-conditioned, skip for to_extract
    if not is_to_extract:
        damon_t = l7.get("damon_appearance_timing", "")
        if damon_t == "late":
            if base_id in ("fitp", "rof"):
                gate_flags.append({
                    "type": "damon_late", "confidence": "HIGH",
                    "note": f"Late Damon on {base_id} — Tier 2 (95% precision on fitp/rof). Not flagged on extended_rof.",
                })
            # extended_rof: structurally expected, no flag

    # Step 8 — narration-person, family-conditioned Tier 3
    tier3 = {"Damon's Attic", "Wolfering Heights", "Damon's Dream"}
    if q1_family in tier3:
        ns = l6.get("narration_person_shift", "stable") or "stable"
        if ns not in ("stable", ""):
            gate_flags.append({
                "type": "narration_person_shift", "value": ns, "confidence": "HIGH",
                "note": ("Confirmed signal N=3 distinct Q1 concepts. Predicts CTRxCTI FAIL. "
                         "Does NOT guarantee CPI failure — RCPI3962 is a CPI inversion with this flag firing."),
            })

    # Step 9 — Magic Mirror irony (Tier 3, provisional)
    if q1_family == "Magic Mirror" and l6.get("irony_direction") == "comfort":
        gate_flags.append({
            "type": "magic_mirror_comfort_irony", "confidence": "LOW",
            "note": ("Provisional, N=1 loser, confounded by script length in RCPI4013. "
                     "Supporting evidence only — not a standalone verdict driver."),
        })

    # Tier 4 — character economy / Q1 length (from Agent-L2L3 structured outputs)
    try:
        char_count = int(l2l3.get("named_character_count") or 0)
    except (TypeError, ValueError):
        char_count = 0
    try:
        q1_prop = float(l2l3.get("q1_proportion") or 0)
    except (TypeError, ValueError):
        q1_prop = 0.0

    if char_count > CHAR_COUNT_THRESHOLD:
        gate_flags.append({
            "type": "character_economy_tier4", "value": char_count, "confidence": "MEDIUM",
            "note": (f"{char_count} named characters — above threshold of {CHAR_COUNT_THRESHOLD}. "
                     "Canonical case: RCPI4832 (14 chars, Q1 overload)."),
        })
    # Q1 proportion only meaningful for scripts with a discrete Q1 section
    if not is_to_extract and q1_prop > 0:
        if q1_prop > Q1_PROP_HIGH:
            gate_flags.append({
                "type": "q1_overlong_tier4", "value": round(q1_prop, 2), "confidence": "MEDIUM",
                "note": f"Q1 is {round(q1_prop*100)}% of total — above the 40% ceiling.",
            })
        elif q1_prop < Q1_PROP_LOW:
            gate_flags.append({
                "type": "q1_too_thin_tier4", "value": round(q1_prop, 2), "confidence": "MEDIUM",
                "note": f"Q1 is {round(q1_prop*100)}% of total — below the 10% minimum.",
            })

    return {"gate_flags": gate_flags, "is_to_extract": is_to_extract, "stop": False,
            "q1_arch_verdict": q1v}


# ── Phase 2 Steps 1-4: LLM Synthesis ──────────────────────────────────────────

def run_phase2_synthesis(p1, gate, metrics, gates, base_id, q1_family, discriminant_model):
    client = _client()

    metrics_block = ""
    if metrics:
        metrics_block = f"""
PERFORMANCE METRICS:
CPI ${metrics.get('CPI','N/A')} | Spend ${metrics.get('Spend','N/A')} | Installs {metrics.get('Installs','N/A')} | Confidence {metrics.get('Confidence','N/A')}
3Sec {metrics.get('3Sec','N/A')} ({gates.get('v_3sec','N/A')}) | ThruPlay {metrics.get('ThruPlay','N/A')} ({gates.get('v_tp','N/A')}) | 25/TP {metrics.get('25/TP','N/A')} ({gates.get('v_25tp','N/A')})
CTRxCTI {metrics.get('CTRxCTI','N/A')} ({gates.get('v_ctrxcti','N/A')}) | OCC {metrics.get('OCC','N/A')} ({gates.get('v_occ','N/A')})
V_Q1 {gates.get('v_q1','N/A')} | V_Comp {gates.get('v_comp','N/A')}
Comp025_Imp {metrics.get('Comp025_Imp','N/A')} | Comp_Imp {metrics.get('Comp_Imp','N/A')}
Q1_benchmark {metrics.get('Q1_benchmark','N/A')} | Comp_benchmark {metrics.get('Comp_benchmark','N/A')}
"""

    system = (
        "You are a TAB script diagnostic synthesist. Combine Phase 1 lens findings, discriminant "
        "gate results, and performance metrics into a prioritised verdict.\n\n"
        "RULES:\n"
        "- For each lens with a registered metric: state CONFIRMS or CONTRADICTS. State mismatches plainly.\n"
        "- Lens→metric mapping: L1→ThruPlay, L2→25/TP, L3→CTRxCTI (clean regime only), "
        "L4→CTRxCTI, L5→Comp_Imp+CTRxCTI, L6→CTRxCTI+Carry, L7→Comp_Imp, L9→3Sec, L11→CPI.\n"
        "- CTRxCTI is ONLY evidence when ALL 7 gates pass (clean regime). Outside that regime, note but don't use.\n"
        "- Short scripts (V_Q1=NA) are always outside the clean regime.\n"
        "- Verdict rubric: WINNER (all gates PASS + winning lever profile) | "
        "REWORK (v_ctrxcti FAIL in clean regime) | "
        "SCALE-WATCH (v_ctrxcti PASS but retention FAIL; OR CPI elevated vs family; OR CPI inversion) | "
        "KILL (L11-C terminal or base_mismatch with no viable alternative) | "
        "INCONCLUSIVE (Low confidence — already handled before this step).\n"
        "- Group flags that share a root cause. State the root cause, not each flag separately."
    )

    user = (
        f"BASE: {base_id} | Q1 FAMILY: {q1_family}\n"
        f"{metrics_block}\n"
        f"DISCRIMINANT GATE FLAGS:\n{json.dumps(gate.get('gate_flags',[]), indent=2)}\n\n"
        f"PHASE 1 LENS FINDINGS:\n{json.dumps(p1, indent=2)}\n\n"
        f"DISCRIMINANT MODEL (Tier structure reference):\n{discriminant_model[:2000]}\n\n"
        "TASKS:\n"
        "1. For each lens: state whether its metric CONFIRMS or CONTRADICTS the textual finding.\n"
        "2. Rank all active flags by severity: Tier 1 (kill flags) → Tier 2 → Tier 3 → Tier 4.\n"
        "3. Group flags sharing a root cause and name the root cause.\n"
        "4. Assign verdict + cite which lenses drove it.\n"
        "5. For SCALE-WATCH: specify which retention gate fails and which lens explains it."
    )

    resp = client.chat.completions.create(
        model=SYNTHESIS_MODEL, max_tokens=6000,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
        extra_body={"metadata": {"user_email": _USER_EMAIL}},
    )
    return resp.choices[0].message.content


# ── Phase 3: Writer-Facing Brief ───────────────────────────────────────────────

def run_phase3_resolution(phase2, p1, gate, script_body, base_id, q1_family, q1_arch_map, metrics=None, confidence=""):
    client = _client()

    # Collect all evidence quotes from Phase 1 for WHERE IN YOUR SCRIPT sections
    all_flags = []
    for agent_data in p1.values():
        all_flags.extend(agent_data.get("flags", []))
    evidence = json.dumps(all_flags, indent=2)

    system = (
        "You are generating writer-facing feedback for a TAB promotional script writer.\n\n"
        "STRICT RULES — NEVER BREAK THESE:\n"
        "- No lens codes (L1-A, L6-H, etc.) in output\n"
        "- No gate codes (v_ctrxcti, v_comp, v_q1, etc.) in output\n"
        "- No technical terms (split_pov, irony_direction, cliffhanger_type, etc.) in output\n"
        "- Every finding MUST have all four parts: WHAT'S WRONG / WHERE IN YOUR SCRIPT / WHY IT FAILS / FIX\n"
        "- WHERE IN YOUR SCRIPT must quote exact verbatim lines from the script — no paraphrase\n"
        "- Most severe finding first\n"
        "- Fix confidence must be stated: HIGH (global rule, zero exceptions) / "
        "MEDIUM (pattern across 3+ families) / LOW (provisional, one family only)"
    )

    user = (
        f"PHASE 2 SYNTHESIS (technical, do not show this directly):\n{phase2}\n\n"
        f"PHASE 1 EVIDENCE QUOTES (use for WHERE IN YOUR SCRIPT):\n{evidence}\n\n"
        f"SCRIPT BODY (for additional quote extraction):\n{script_body[:10000]}\n\n"
        f"BASE: {base_id} | Q1 FAMILY: {q1_family}\n"
        f"CPI: ${metrics.get('CPI','N/A') if metrics else 'N/A'} | "
        f"Spend: ${metrics.get('Spend','N/A') if metrics else 'N/A'} | "
        f"Installs: {metrics.get('Installs','N/A') if metrics else 'N/A'} | "
        f"Confidence: {confidence or 'N/A'}\n\n"
        f"Q1 ARCHITECTURE MAP (cite natural experiments for Level 1 prescriptions):\n{q1_arch_map[:2500]}\n\n"
        "Generate the Mode A brief using this EXACT format:\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "VERDICT: [WINNER / REWORK / SCALE-WATCH / KILL / INCONCLUSIVE]\n"
        "CPI: $X.XX | Spend: $XXX | Installs: N\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "For each finding (most severe first):\n\n"
        "━━━ FINDING [N] ━━━\n\n"
        "WHAT'S WRONG:\n  [Plain language — no jargon, no technical codes]\n\n"
        "WHERE IN YOUR SCRIPT:\n"
        "  ┌─ [Location — e.g. 'Lines 1–15 (opening)' or 'The first Damon-Talia exchange']:\n"
        "  │  \"[Exact verbatim quote from script]\"\n"
        "  [Add second quote if pattern repeats, with location]\n\n"
        "WHY IT FAILS:\n  [One sentence grounded in corpus evidence — plain language]\n\n"
        "FIX:\n  [Specific, actionable creative instruction]\n\n"
        "Fix confidence: [HIGH / MEDIUM / LOW — one of these three only]\n\n"
        "---\n\n"
        "If SCALE-WATCH, append after findings:\n\n"
        "━━━ SCALE-WATCH NOTE ━━━\n"
        "Conversion: Working — listeners who finish are installing.\n"
        "Retention leak: [plain language description]\n"
        "Fix: [specific retention-side fix]\n"
        "Urgency: Fix this to improve volume, not to rescue a broken script.\n\n"
        "If KILL, replace findings with:\n\n"
        "━━━ KILL ━━━\n"
        "This concept doesn't work as an ad on any tested base.\n\n"
        "WHERE THE CONCEPT FAILS:\n"
        "  ┌─ The core premise:\n"
        "  │  \"[Quote the Q1 opening that establishes the failing concept]\"\n\n"
        "[Plain explanation of why the premise has no corpus wins]\n\n"
        "A targeted rewrite won't reach CPI target. Start with a new concept.\n\n"
        "If WINNER, state what is working and why, then add any SCALE-WATCH notes if CPI is elevated."
    )

    resp = client.chat.completions.create(
        model=SYNTHESIS_MODEL, max_tokens=8000,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
        extra_body={"metadata": {"user_email": _USER_EMAIL}},
    )
    return resp.choices[0].message.content


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description="TAB Rework Diagnostic — Mode A (Brief)")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--script_code", help="Corpus script code e.g. RCPI5761 (auto-loads body + metrics)")
    src.add_argument("--script_file", help="Path to a text file containing the script body")

    p.add_argument("--base_id", choices=["fitp", "rof", "extended_rof"],
                   help="Base the script is on (auto-loaded for corpus scripts)")
    p.add_argument("--q1_family", default="unknown",
                   help="Q1 family name or 'unknown' for auto-detection (default: unknown)")
    p.add_argument("--confidence", choices=["Low", "Medium", "High"],
                   help="Override confidence level (auto-loaded for corpus scripts)")
    p.add_argument("--output", help="Write brief to this file instead of stdout")
    p.add_argument("--dry_run", action="store_true",
                   help="Gate-only mode: reconstruct Phase 1 from status.csv, run discriminant "
                        "gate, print results — no API calls, no ANTHROPIC_API_KEY needed. "
                        "Corpus --script_code only.")
    args = p.parse_args()

    if not args.dry_run and not os.environ.get("MADEYE_API_KEY"):
        sys.exit("ERROR: MADEYE_API_KEY environment variable is not set.\n"
                 "       Run: export MADEYE_API_KEY='sk-...'  (from your Madeye Slack message)")

    # ── Load inputs ────────────────────────────────────────────────────────────
    print("Loading data...", file=sys.stderr)

    script_body = ""
    metrics     = {}
    gates       = {}
    confidence  = args.confidence or "Medium"

    if args.script_code:
        corpus = get_corpus_data(args.script_code)
        script_body = corpus["script_body"]
        if not script_body.strip():
            sys.exit(f"ERROR: Script body for {args.script_code} not found in scripts CSV.")

        metrics = corpus["metrics"]
        status  = corpus["status"]
        gates   = {k: status.get(k, "N/A") for k in
                   ["v_3sec","v_tp","v_25tp","v_ctrxcti","v_occ","v_q1","v_comp"]}

        if not args.confidence:
            confidence = status.get("confidence") or metrics.get("Confidence") or "Medium"
        if args.q1_family == "unknown" and status.get("q1_family"):
            args.q1_family = status["q1_family"]
        if not args.base_id and status.get("base_id"):
            args.base_id = status["base_id"]

    else:
        script_body = Path(args.script_file).read_text(encoding="utf-8")

    if not script_body.strip() and not args.dry_run:
        sys.exit("ERROR: Script body is empty.")

    if not args.base_id:
        sys.exit("ERROR: --base_id is required for new scripts (not in corpus).")

    # ── Dry-run path (no API) ──────────────────────────────────────────────────
    if args.dry_run:
        if not args.script_code:
            sys.exit("ERROR: --dry_run requires --script_code (corpus scripts only).")
        if not status:
            sys.exit(f"ERROR: {args.script_code} not found in status.csv.")

        total_wc = 0
        try:
            total_wc = int(load_csv_row(
                ROOT / "diagnostic" / "data" / "TAB_Phase2_259_Scripts__Scripts.csv",
                "Script Code", args.script_code
            ).get("Word Count") or 0)
        except Exception:
            pass

        p1_mock = reconstruct_p1_from_status(status, total_wc)
        gate    = run_discriminant_gate(p1_mock, args.base_id, args.q1_family, confidence)
        report  = format_dry_run_report(
            args.script_code, status, metrics, p1_mock, gate,
            args.base_id, args.q1_family, confidence
        )
        _output(report, args.output)
        return

    # ── Load model files ───────────────────────────────────────────────────────
    lens_rules       = load_model_file("lens_rules.md")
    q1_arch_map      = load_model_file("q1_architecture_map.md")
    ps_gallery       = load_model_file("ps_gallery.md")
    discriminant_md  = load_model_file("discriminant_model.md")

    # ── Confidence short-circuit (before Phase 1 to save cost) ────────────────
    if str(confidence).strip().lower() == "low":
        brief = (
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "VERDICT: INCONCLUSIVE (low_confidence)\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Spend is below $150. Metric data is not reliable enough to support any verdict.\n"
            "Run at higher spend before diagnosing this script.\n"
        )
        _output(brief, args.output)
        return

    # ── Phase 1 ────────────────────────────────────────────────────────────────
    print(f"\nPhase 1 — 9 lens agents running in parallel...", file=sys.stderr)
    p1 = run_phase1(script_body, args.base_id, args.q1_family,
                    lens_rules, q1_arch_map, ps_gallery)

    # Pick up family if detected
    if args.q1_family == "unknown":
        detected = p1.get("l11", {}).get("q1_family_detected", "")
        if detected and detected != "family_unrecognized":
            print(f"  Family detected by L11: {detected}", file=sys.stderr)
            args.q1_family = detected

    # ── Phase 2 Step 0: discriminant gate ──────────────────────────────────────
    print("\nPhase 2 — Discriminant gate...", file=sys.stderr)
    gate = run_discriminant_gate(p1, args.base_id, args.q1_family, confidence)

    if gate.get("stop"):
        verdict = gate.get("verdict", "KILL")
        reason  = gate.get("reason", "")
        brief   = (
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"VERDICT: {verdict}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"{reason}\n"
        )
        if verdict == "KILL":
            brief += (
                "\nThis concept doesn't work as an ad on any tested base.\n"
                "A targeted rewrite won't reach CPI target. Start with a new concept.\n"
            )
        _output(brief, args.output)
        return

    # ── Phase 2 Steps 1-4: LLM synthesis ──────────────────────────────────────
    print("Phase 2 — LLM synthesis...", file=sys.stderr)
    synthesis = run_phase2_synthesis(
        p1, gate, metrics, gates, args.base_id, args.q1_family, discriminant_md
    )

    # ── Phase 3: writer-facing brief ───────────────────────────────────────────
    print("Phase 3 — Writer-facing brief...", file=sys.stderr)
    brief = run_phase3_resolution(
        synthesis, p1, gate, script_body, args.base_id, args.q1_family, q1_arch_map,
        metrics=metrics, confidence=confidence
    )

    print("\n" + "─" * 50, file=sys.stderr)
    _output(brief, args.output)


def _output(text, filepath):
    if filepath:
        Path(filepath).write_text(text, encoding="utf-8")
        print(f"Output written to: {filepath}", file=sys.stderr)
    else:
        print(text)


if __name__ == "__main__":
    main()
