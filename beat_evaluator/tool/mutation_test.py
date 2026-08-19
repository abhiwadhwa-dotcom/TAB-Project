#!/usr/bin/env python3
"""
Beat Evaluator — mutation tester for verify.py.

verify.py checks the prompt and knowledge base. THIS checks verify.py.

A check that cannot fail is worse than no check: it reads PASS forever while
guarding nothing, and "63/63 passed" becomes reassuring noise. That is not
hypothetical — the first gate-verdict invariant check (2026-08-19) looked
correct and had no teeth, because the string it searched for also appeared in
cross-references elsewhere in the prompt. Deleting the entire section it was
meant to guard did not trip it. It was found by this method and by nothing else.

How it works: it reads verify.py's own source with `ast`, extracts the literal
string each check searches the prompt for, breaks that string one at a time in
a throwaway copy of the prompt, and confirms the matching check flips to FAIL.

Self-maintaining by design — add a check to verify.py and it is picked up here
automatically. Checks it CANNOT derive a mutation for are listed explicitly at
the end rather than passed over, so the coverage gap stays visible.

    python3 beat_evaluator/tool/mutation_test.py

Exit 0 = every derivable check has teeth. Exit 1 = at least one does not.

SAFE: the live prompt is never written to. Mutations happen in a temp tree with
the knowledge base symlinked in.
"""
import ast, os, shutil, subprocess, sys, tempfile

ROOT   = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TOOL   = os.path.join(ROOT, 'beat_evaluator', 'tool')
KB     = os.path.join(ROOT, 'beat_evaluator', 'model', 'knowledge_base')
VERIFY = os.path.join(TOOL, 'verify.py')
PROMPT = os.path.join(TOOL, 'system_prompt.md')
SENTINEL = 'ZZ_MUTATED_ZZ'


def markers_from_source():
    """Extract (check_name, prompt_literal) from every check() call we can read.

    Returns (derivable, undecidable) where undecidable holds (name, why) so the
    coverage gap is reported rather than silently dropped.
    """
    tree = ast.parse(open(VERIFY).read())
    derivable, undecidable = [], []

    def literals_against_P(node):
        """Every string literal this expression searches for inside P."""
        found = []
        for sub in ast.walk(node):
            # '<literal>' in P
            if (isinstance(sub, ast.Compare) and len(sub.ops) == 1
                    and isinstance(sub.ops[0], ast.In)
                    and isinstance(sub.left, ast.Constant)
                    and isinstance(sub.left.value, str)
                    and isinstance(sub.comparators[0], ast.Name)
                    and sub.comparators[0].id in ('P', 'BOTH', 'SPEC')):
                found.append(sub.left.value)
            # all(k in P for k in ('a', 'b')) — mutating any one must trip it
            elif isinstance(sub, ast.Tuple):
                vals = [e.value for e in sub.elts
                        if isinstance(e, ast.Constant) and isinstance(e.value, str)]
                if vals and any(
                    isinstance(a, ast.Compare) and isinstance(a.ops[0], ast.In)
                    and isinstance(a.comparators[0], ast.Name) and a.comparators[0].id in ('P', 'BOTH', 'SPEC')
                    for a in ast.walk(node) if isinstance(a, ast.Compare) and a.ops
                ):
                    found.extend(vals)
        return found

    # The `invariants` dict is checked in a loop whose check name is an f-string,
    # so the generic walk below cannot see it. That is not a corner case: the one
    # toothless check ever found lived exactly here. Derive it explicitly.
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        if not any(isinstance(t, ast.Name) and t.id == 'invariants' for t in node.targets):
            continue
        if not isinstance(node.value, ast.Dict):
            continue
        for k, v in zip(node.value.keys, node.value.values):
            if (isinstance(k, ast.Constant) and isinstance(k.value, str)
                    and isinstance(v, ast.Constant) and isinstance(v.value, str)):
                derivable.append((f'invariant: {v.value}', k.value))

    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == 'check' and len(node.args) >= 2):
            continue
        name_node = node.args[0]
        if not (isinstance(name_node, ast.Constant) and isinstance(name_node.value, str)):
            src = ast.unparse(name_node)
            if 'invariant' not in src:   # invariants are derived from the dict above
                undecidable.append((f'<runtime name: {src}>',
                                    'check name is built at runtime'))
            continue
        name = name_node.value
        lits = literals_against_P(node.args[1])
        if lits:
            derivable.append((name, lits[0]))
        else:
            undecidable.append((name, 'not a literal prompt-string check'))
    return derivable, undecidable


def main():
    if not os.path.isdir(KB):
        sys.exit(f'knowledge base not found: {KB}')

    derivable, undecidable = markers_from_source()
    if not derivable:
        sys.exit('derived no mutations — has verify.py\'s check() signature changed?')

    tmp = tempfile.mkdtemp(prefix='be_mutation_')
    try:
        os.makedirs(os.path.join(tmp, 'beat_evaluator', 'model'))
        os.makedirs(os.path.join(tmp, 'beat_evaluator', 'tool'))
        tmp_kb = os.path.join(tmp, 'beat_evaluator', 'model', 'knowledge_base')
        shutil.copytree(KB, tmp_kb)   # copied, not symlinked: rules now also live in tool_spec.md
        tmp_spec = os.path.join(tmp_kb, 'tool_spec.md')
        spec_pristine = open(tmp_spec).read() if os.path.exists(tmp_spec) else ''
        shutil.copy(VERIFY, os.path.join(tmp, 'beat_evaluator', 'tool', 'verify.py'))
        tmp_verify = os.path.join(tmp, 'beat_evaluator', 'tool', 'verify.py')
        tmp_prompt = os.path.join(tmp, 'beat_evaluator', 'tool', 'system_prompt.md')
        pristine = open(PROMPT).read()

        print('\n' + '=' * 78)
        print('MUTATION TEST — does each verify.py check have teeth?'.center(78))
        print('=' * 78)

        toothless, missing_anchor = [], []
        w = max(len(n) for n, _ in derivable)
        for name, marker in derivable:
            in_prompt, in_spec = marker in pristine, marker in spec_pristine
            if not (in_prompt or in_spec):
                missing_anchor.append((name, marker))
                print(f'  n/a   {name:<{w}}  marker absent from prompt AND spec — check already FAILS')
                continue
            # break the marker wherever it actually lives; restore the other file each round
            open(tmp_prompt, 'w').write(pristine.replace(marker, SENTINEL) if in_prompt else pristine)
            if spec_pristine:
                open(tmp_spec, 'w').write(spec_pristine.replace(marker, SENTINEL) if in_spec else spec_pristine)
            out = subprocess.run([sys.executable, tmp_verify],
                                 capture_output=True, text=True).stdout
            caught = any(l.strip().startswith('FAIL') and name in l
                         for l in out.split('\n'))
            print(f'  {"teeth " if caught else "NONE  "}{name:<{w}}  '
                  f'{"" if caught else "still PASSES with its rule broken"}')
            if not caught:
                toothless.append(name)

        print('-' * 78)
        print(f'  {len(derivable) - len(toothless) - len(missing_anchor)}'
              f'/{len(derivable) - len(missing_anchor)} derivable checks have teeth')

        if undecidable:
            print(f'\n  NOT COVERED BY THIS TEST — {len(undecidable)} checks '
                  f'(these read the knowledge base or compute a count,\n'
                  f'  so breaking a prompt string cannot test them; they are not failures):')
            for name, why in sorted(set(undecidable)):
                print(f'    · {name}  —  {why}')

        if missing_anchor:
            print('\n  MARKER NOT IN PROMPT — the check should already be failing:')
            for name, marker in missing_anchor:
                print(f'    · {name}  —  {marker[:60]!r}')

        if toothless:
            print(f'\n  ACTION REQUIRED — {len(toothless)} check(s) guard nothing:')
            for name in toothless:
                print(f'    · {name}')
            print('\n  Fix: make the marker unique to the thing it guards. A string that')
            print('  also appears in cross-references survives deletion of its section.')
        print('=' * 78 + '\n')
        return 1 if (toothless or missing_anchor) else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
