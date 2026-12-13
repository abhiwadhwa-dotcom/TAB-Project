"""Builds the ideas tool's generated knowledge files from their sources. Re-run after any source changes."""
import re, os
B = os.path.dirname(os.path.abspath(__file__)) + '/../../'
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
rd = lambda p: open(B + p).read()

# I03 — the shapes as feelings, stage by stage (no example paths, paths, checklists or faults)
s = rd('knowledge/09_opening_shapes.md')
out = ["# Shape feelings — Bride of a Dragon",
       "",
       "The shapes this show's openings can follow, as what the listener and Isobel feel at each stage and where the turn falls. A new premise can ride one of these shapes with new material, or follow a shape of its own. The full shapes, with their example paths, sit with the Beat Evaluator.",
       ""]
for sec in re.split(r'\n(?=## \d\. )', s)[1:]:
    title = sec.split('\n')[0]
    out.append(title.replace('## ', '## ', 1)); out.append('')
    m = re.search(r'\*\*Status\.\*\*\s*(.*?)(?<=\.)\s', sec, re.S)
    if m: out += ['**Status.** ' + m.group(1).strip().strip('*'), '']
    m = re.search(r'\*\*The shape\.\*\*(.*?)\n\n', sec, re.S)
    if m: out += ['**The shape.**' + re.sub(r'\s*\n\s*', ' ', m.group(1)), '']
    stages = sec.split('### Stages', 1)[1].split('### The turn', 1)[0] if '### Stages' in sec else ''
    for st in re.split(r'\n(?=#### )', stages)[1:]:
        out.append(st.split('\n')[0].replace('####', '###'))
        for lab in ['The listener', 'Isobel']:
            m = re.search(r'- \*' + lab + r'\* —(.*?)(?=\n- \*|\Z)', st, re.S)
            if m: out.append(f'- *{lab}* —' + re.sub(r'\s*\n\s*', ' ', m.group(1)).rstrip())
        out.append('')
    m = re.search(r'### The turn\s*\n\n(.*?)\n\n', sec, re.S)
    if m: out += ['### The turn', re.sub(r'\s*\n\s*', ' ', m.group(1)), '']
    out.append('---'); out.append('')
open(OUT + 'I03_shape_feelings.md', 'w').write('\n'.join(out))

# I02 — the idea bank: the index, then every idea in full
bank = [rd('ideas/raw_ideas.md').replace('# Raw ideas — Bride of a Dragon', '# Idea bank — Bride of a Dragon', 1), '', '---', '', '# The ideas in full', '']
for f, name in [('show', 'From the show itself'), ('tab_unborrowed', "From TAB's unborrowed arcs"), ('tellings', 'Ways of telling, swapped'), ('near_misses', 'From near-miss promos'), ('competitors', "From competitors' ads")]:
    t = rd(f'ideas/sources/{f}.md')
    ideas = t.split('\n## Ideas', 1)[1] if '\n## Ideas' in t else '\n'.join(re.split(r'\n(?=### [A-Z]+-\d)', t)[1:])
    bank += [f'## {name}', '', ideas.strip(), '']
open(OUT + 'I02_idea_bank.md', 'w').write('\n'.join(bank))


def dropped_arcs():
    import glob
    parts = []
    for f in sorted(glob.glob(B + 'borrowing/arc_verdicts/batch_*.md')):
        for sec in re.split(r'\n(?=### `)', open(f).read())[1:]:
            if re.search(r'\*\*Verdict: drop', sec):
                parts.append('\n' + sec.strip().replace('\n### ', '\n#### ').replace('### `', '### `', 1))
    return '\n'.join(parts)

# I01 — the doors: hand-written method + the source lists the helpers built
doors = open(OUT + 'doors_method.md').read()
tell = rd('ideas/sources/tellings.md'); tell_lists = tell.split('\n## Ideas', 1)[0].split('\n', 1)[1]
comp = rd('ideas/sources/competitors.md'); comp_lists = comp.split('\n## Ideas', 1)[0].split('\n', 1)[1]
near = rd('ideas/sources/near_misses.md'); near_lists = near.split('\n## Ideas', 1)[0].split('\n', 1)[1]
tabsum = rd('borrowing/arc_verdicts/SUMMARY.md').split('\n', 1)[1]
doors += '\n\n---\n\n# Reference for the doors\n\n## Ways of telling and situations, as listed from the tried promos\n' + tell_lists.replace('\n## ', '\n### ') \
      + "\n\n## TAB's arcs, and why eleven were not borrowed\n" + tabsum.replace('\n## ', '\n### ') \
      + "\n\n## The eleven arcs not borrowed, each with what it depends on and why it was set aside\n" + dropped_arcs() \
      + '\n\n## The near-miss promos\n' + near_lists.replace('\n### ', '\n#### ').replace('\n## ', '\n### ') \
      + "\n\n## Competitors' ads kept\n" + comp_lists.replace('\n## ', '\n### ')
open(OUT + 'I01_doors.md', 'w').write(doors)

# I04, I05 — copies
open(OUT + 'I04_tried_map.md', 'w').write(rd('ideas/tried_map.md'))
open(OUT + 'I05_story_bible.md', 'w').write(rd('story_bible/story_bible.md'))
for f in ['I01_doors.md', 'I02_idea_bank.md', 'I03_shape_feelings.md', 'I04_tried_map.md', 'I05_story_bible.md']:
    print(f, len(open(OUT + f).read().split()), 'words')
