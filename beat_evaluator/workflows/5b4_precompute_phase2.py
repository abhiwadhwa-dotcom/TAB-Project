#!/usr/bin/env python3
"""
5B-4 Phase 2 pre-computation script.

For each cluster in the Phase 1 cluster maps, builds one consolidated input file:
  beat_evaluator/data/5b4_{base}_{cluster_id}_input.json

Each input file contains:
  - Cluster metadata (id, name, ps_structurally_sound, failure_rule_violated)
  - Per-script data: full PS moves with verbatim_text + listener_state + question fields
  - Per-script: CPI, winner/loser label, beat1 data
  - Opening stage LISTENER ARC sections from winner_templates.md (all templates for base)

Agents read one file, use 1-2 Read calls, leaving ~18 tool calls for analysis and writing.
"""

import json
import os
import re

BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PS_DIR      = os.path.join(BASE_DIR, 'data', 'ps_extractions')
BT_DIR      = os.path.join(BASE_DIR, 'data', 'beat_tables')
INV_PATH    = os.path.join(BASE_DIR, 'data', 'inventory.json')
OUT_DIR     = os.path.join(BASE_DIR, 'data')
WINTPL_PATH = os.path.join(BASE_DIR, 'model', 'winner_templates.md')

ROF_CLUSTER_MAP  = os.path.join(OUT_DIR, '5b4_rof_cluster_map.json')
FITP_CLUSTER_MAP = os.path.join(OUT_DIR, '5b4_fitp_cluster_map.json')

ROF_INPUT   = os.path.join(OUT_DIR, '5b4_rof_agent_input.json')
FITP_INPUT  = os.path.join(OUT_DIR, '5b4_fitp_agent_input.json')


def load_json(path):
    with open(path) as f:
        return json.load(f)


def build_cpi_label_map():
    """Build code -> {cpi, label} from both agent input files."""
    result = {}
    for path in [ROF_INPUT, FITP_INPUT]:
        if not os.path.exists(path):
            continue
        data = load_json(path)
        for r in data.get('records', []):
            result[r['code']] = {
                'cpi':   r.get('cpi'),
                'label': r.get('label'),
                'base':  r.get('base'),
            }
    return result


def load_ps_full(code):
    """Load full PS extraction for a script — all moves with all fields."""
    path = os.path.join(PS_DIR, f'{code}.json')
    if not os.path.exists(path):
        return None
    data = load_json(path)
    moves = []
    for m in data.get('moves', []):
        moves.append({
            'move_number':        m.get('move_number'),
            'verbatim_text':      m.get('verbatim_text', ''),
            'psychological_move': m.get('psychological_move', ''),
            'pov':                m.get('pov', ''),
            'question':           m.get('question', ''),
            'listener_state':     m.get('listener_state', ''),
        })
    return {
        'code':       data.get('code', code),
        'base':       data.get('base', ''),
        'ps_source':  data.get('ps_source', ''),
        'move_count': len(moves),
        'moves':      moves,
    }


def load_beat1(code):
    """Load beat 1 data from beat table."""
    path = os.path.join(BT_DIR, f'{code}.json')
    if not os.path.exists(path):
        return {}
    data = load_json(path)
    beats = data.get('beats', [])
    if not beats:
        return {}
    b1 = beats[0]
    return {
        'what_happens':      b1.get('what_happens', ''),
        'underlying_emotion': b1.get('underlying_emotion', ''),
        'listener_state':    b1.get('listener_state', ''),
    }


def extract_opening_stage_listener_arc(wintpl_text, base):
    """
    Extract Opening Stage LISTENER ARC (Entry + Progression + Exit) for each
    template in the given base ('rof' or 'fitp').

    Returns a list of dicts:
      { template_id, template_name, listener_entry, listener_progression, listener_exit }
    """
    results = []

    if base == 'rof':
        # ROF templates: "Template X — Name" headers
        template_pattern = re.compile(
            r'^(Template [A-Z]+ —.+?)$', re.MULTILINE
        )
        section_end_pattern = re.compile(
            r'^(## FITP|^Template [A-Z]+ —)', re.MULTILINE
        )
    else:
        # FITP templates: "## FITP-TX: Name" headers
        template_pattern = re.compile(
            r'^(## FITP-T\d+:.+?)$', re.MULTILINE
        )
        section_end_pattern = re.compile(
            r'^(## FITP-T\d+:|^---\s*$)', re.MULTILINE
        )

    # Find all template start positions
    headers = list(template_pattern.finditer(wintpl_text))

    for i, header in enumerate(headers):
        tpl_line = header.group(1).strip()

        # For ROF: extract "Template X" as id and the rest as name
        if base == 'rof':
            m = re.match(r'(Template [A-Z]+) — (.+)', tpl_line)
            if m:
                tpl_id   = m.group(1)
                tpl_name = m.group(2)
            else:
                tpl_id   = tpl_line
                tpl_name = tpl_line
        else:
            m = re.match(r'## (FITP-T\d+): (.+)', tpl_line)
            if m:
                tpl_id   = m.group(1)
                tpl_name = m.group(2)
            else:
                tpl_id   = tpl_line
                tpl_name = tpl_line

        # Get the text for this template (up to next template or end of base section)
        start = header.start()
        end   = headers[i + 1].start() if i + 1 < len(headers) else len(wintpl_text)
        tpl_text = wintpl_text[start:end]

        # Find the Opening Stage section
        # ROF format: "Opening Stage:" | FITP format: "#### Opening Stage (...)"
        opening_match = re.search(r'Opening Stage', tpl_text)
        if not opening_match:
            continue

        # Get text from Opening Stage to Midpoint Stage
        opening_start = opening_match.start()
        midpoint_match = re.search(r'Midpoint Stage', tpl_text[opening_start:])
        if midpoint_match:
            opening_text = tpl_text[opening_start: opening_start + midpoint_match.start()]
        else:
            opening_text = tpl_text[opening_start:]

        # Extract LISTENER ARC section within Opening Stage
        # ROF: "LISTENER ARC:" | FITP: "**LISTENER ARC:**"
        listener_match = re.search(r'\*{0,2}LISTENER ARC:\*{0,2}', opening_text)
        if not listener_match:
            continue

        listener_text = opening_text[listener_match.start():]

        # Extract Entry, Progression, Exit
        entry_text       = _extract_arc_field(listener_text, 'Entry')
        progression_text = _extract_arc_field(listener_text, 'Progression')
        exit_text        = _extract_arc_field(listener_text, 'Exit')

        results.append({
            'template_id':           tpl_id,
            'template_name':         tpl_name,
            'listener_arc_entry':    entry_text,
            'listener_arc_progression': progression_text,
            'listener_arc_exit':     exit_text,
        })

    return results


def _extract_arc_field(text, field_name):
    """Extract a named field (Entry / Progression / Exit) from LISTENER ARC text.
    Handles both ROF (indented '  Entry:') and FITP (unindented 'Entry:') formats.
    """
    pattern = re.compile(
        rf'\b{field_name}:\s*(.*?)(?=\n\s*(?:Entry|Progression|Exit):|WHY THIS|\*{{0,2}}WHY THIS|ILLUSTRATIVE|STAGE TRANS|\Z)',
        re.DOTALL
    )
    m = pattern.search(text)
    if m:
        return m.group(1).strip()
    return ''


def build_cluster_input(cluster, cpi_label_map, opening_arc_sections):
    """
    Build the full input dict for one Phase 2 cluster agent.
    """
    scripts = []
    missing = []

    for code in cluster['member_codes']:
        meta = cpi_label_map.get(code, {})
        ps   = load_ps_full(code)
        bt1  = load_beat1(code)

        if ps is None:
            missing.append({'code': code, 'reason': 'ps_extraction_not_found'})
            continue

        scripts.append({
            'code':         code,
            'cpi':          meta.get('cpi'),
            'label':        meta.get('label'),
            'ps':           ps,
            'beat1':        bt1,
        })

    return {
        'cluster_id':           cluster['cluster_id'],
        'cluster_name':         cluster['cluster_name'],
        'base':                 cluster.get('base', ''),
        'ps_structurally_sound': cluster['ps_structurally_sound'],
        'failure_rule_violated': cluster.get('failure_rule_violated', ''),
        'brief_note':           cluster.get('brief_note', ''),
        'member_count':         len(cluster['member_codes']),
        'scripts':              scripts,
        'missing_scripts':      missing,
        'q1_opening_stage_arcs': opening_arc_sections,
        'five_rules': [
            'Drop inside, not outside — First line drops listener mid-thought / mid-scene, not establishing context from outside.',
            'Deepen, don\'t explain — Setup makes the gap MORE impossible — never starts bridging toward resolution.',
            'Open and maintain — Central question opens in move 1, stays open at Q1 entry. Never answered inside the PS.',
            'Watch-for final line — Last line installs a specific moment to watch for — not a declaration, not a rhetorical question.',
            'The gap rule (overarching) — PS is setup half; Q1 is payoff half. Closing the gap inside the PS is the root cause of every failure type.',
        ],
        'format_reminder': {
            'rules_in_entries': 'Reference rules by description only — never by rule number. Embed in WRITING GUIDANCE (winner patterns) and THE FIX (failure signatures). Everywhere else: listener-experience language.',
            'winner_pattern_fields': [
                'WHAT THIS PATTERN IS', 'FIRST LINE TYPE', 'HOW IT BUILDS',
                'FINAL LINE DELIVERY', 'PS EXIT STATE', 'Q1 COMPATIBILITY (OPENING STAGE)',
                'CHARACTER ENTRY STATE COMPATIBLE', 'BASE ALIGNMENT',
                'WHY THIS PATTERN WORKS', 'WRITING GUIDANCE', 'LOSING CONTRAST', 'EXEMPLAR SCRIPTS',
            ],
            'failure_signature_fields': [
                'WHAT THIS FAILURE IS', 'EARLY WARNING SIGNAL', 'WHICH MOVE BREAKS IT',
                'WRONG EXIT STATE DELIVERED', 'Q1 OPENING STAGE DAMAGE', 'BASE MISALIGNMENT',
                'THE FIX', 'CHARACTER STATE IMPLIED AT Q1 ENTRY', 'SCRIPTS + EVIDENCE', 'RELATED FAILURES',
            ],
        },
    }


def main():
    print('\n=== 5B-4 Phase 2 pre-computation ===\n')

    cpi_label_map = build_cpi_label_map()
    wintpl_text   = open(WINTPL_PATH).read()

    rof_opening_arcs  = extract_opening_stage_listener_arc(wintpl_text, 'rof')
    fitp_opening_arcs = extract_opening_stage_listener_arc(wintpl_text, 'fitp')

    print(f'ROF Opening stage arcs extracted: {len(rof_opening_arcs)} templates')
    for t in rof_opening_arcs:
        preview = t['listener_arc_exit'][:80].replace('\n', ' ')
        print(f'  {t["template_id"]}: exit preview — {preview}...')

    print(f'\nFITP Opening stage arcs extracted: {len(fitp_opening_arcs)} templates')
    for t in fitp_opening_arcs:
        preview = t['listener_arc_exit'][:80].replace('\n', ' ')
        print(f'  {t["template_id"]}: exit preview — {preview}...')

    total_written = 0

    for base, map_path, opening_arcs in [
        ('rof',  ROF_CLUSTER_MAP,  rof_opening_arcs),
        ('fitp', FITP_CLUSTER_MAP, fitp_opening_arcs),
    ]:
        cluster_map = load_json(map_path)
        clusters    = cluster_map.get('clusters', [])

        print(f'\n{base.upper()} — {len(clusters)} clusters:')

        for cluster in clusters:
            cluster['base'] = base
            data = build_cluster_input(cluster, cpi_label_map, opening_arcs)

            out_path = os.path.join(OUT_DIR, f'5b4_{base}_{cluster["cluster_id"]}_input.json')
            with open(out_path, 'w') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            n_scripts  = len(data['scripts'])
            n_winners  = sum(1 for s in data['scripts'] if s['label'] == 'winner')
            n_losers   = sum(1 for s in data['scripts'] if s['label'] == 'loser')
            n_missing  = len(data['missing_scripts'])
            sound_flag = '✓ sound' if data['ps_structurally_sound'] else '✗ PS failure'
            size_kb    = os.path.getsize(out_path) // 1024

            print(f'  {cluster["cluster_id"]} ({cluster["cluster_name"]}): '
                  f'{n_scripts} scripts ({n_winners}W / {n_losers}L) | '
                  f'{sound_flag} | {size_kb}KB | {n_missing} missing')
            if n_missing:
                for m in data['missing_scripts']:
                    print(f'    MISSING: {m["code"]} — {m["reason"]}')

            total_written += 1

    print(f'\nDone. {total_written} cluster input files written to beat_evaluator/data/')
    print('Review file sizes and missing counts before launching Phase 2 workflow.')


if __name__ == '__main__':
    main()
