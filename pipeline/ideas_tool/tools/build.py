"""Build a show's ideas-tool knowledge files (I01–I05) from their sources.

Usage: python3 pipeline/ideas_tool/tools/build.py <show folder> ["Show title" "Protagonist" "Source show"]
Reads <show>/ideas/tool/doors_method.md, <show>/ideas/raw_ideas.md, <show>/ideas/sources/*.md,
<show>/knowledge/09_opening_shapes.md, <show>/ideas/tried_map.md, <show>/story_bible/story_bible.md,
and, where present, <show>/borrowing/arc_verdicts/. Writes I01–I05 into <show>/ideas/tool/.
Re-run after any source changes, then re-upload the changed files.
"""
import glob, os, re, sys

S = os.path.abspath(sys.argv[1]) + '/'
TITLE, HER, SRC = (sys.argv[2:5] + ['', 'the protagonist', 'a source show'][len(sys.argv[2:5]):])[:3]
OUT = S + 'ideas/tool/'
rd = lambda p: open(S + p).read() if os.path.exists(S + p) else ''
DOORS = [('show', 'From the show itself'), ('tellings', 'Ways of telling, swapped'),
         ('arcs_unborrowed', f"From {SRC}'s unborrowed arcs"), ('tab_unborrowed', f"From {SRC}'s unborrowed arcs"),
         ('near_misses', 'From near-miss promos'), ('competitors', "From competitors' ads")]
head = lambda t: t.split('\n## Ideas', 1)[0].split('\n', 1)[1] if '\n## Ideas' in t else ''

# I03 — the shapes as feelings: status, paragraph, each stage's listener and protagonist lines, the turn
s = rd('knowledge/09_opening_shapes.md')
out = ['# Shape feelings' + (f' — {TITLE}' if TITLE else ''), '',
       f"The shapes this show's openings can follow, as what the listener and {HER} feel at each stage and where the turn falls. A new premise can ride one of these shapes with new material, or follow a shape of its own. The full shapes, with their example paths, sit with the Beat Evaluator.", '']
for sec in re.split(r'\n(?=## \d+\. )', s)[1:]:
    out += [sec.split('\n')[0], '']
    m = re.search(r'\*\*Status\.\*\*\s*(.*?)(?<=\.)\s', sec, re.S)
    if m: out += ['**Status.** ' + m.group(1).strip().strip('*'), '']
    m = re.search(r'\*\*The shape\.\*\*(.*?)\n\n', sec, re.S)
    if m: out += ['**The shape.**' + re.sub(r'\s*\n\s*', ' ', m.group(1)), '']
    stages = sec.split('### Stages', 1)[1].split('### The turn', 1)[0] if '### Stages' in sec else ''
    for st in re.split(r'\n(?=#### )', stages)[1:]:
        out.append(st.split('\n')[0].replace('####', '###'))
        for lab in re.findall(r'^- \*([^*]+)\* —', st, re.M)[:2]:   # the listener line and the protagonist line
            m = re.search(r'- \*' + re.escape(lab) + r'\* —(.*?)(?=\n- \*|\Z)', st, re.S)
            out.append(f'- *{lab}* —' + re.sub(r'\s*\n\s*', ' ', m.group(1)).rstrip())
        out.append('')
    m = re.search(r'### The turn\s*\n\n(.*?)\n\n', sec, re.S)
    if m: out += ['### The turn', re.sub(r'\s*\n\s*', ' ', m.group(1)), '']
    out += ['---', '']
open(OUT + 'I03_shape_feelings.md', 'w').write('\n'.join(out))

# I02 — the idea bank: the index, then every idea in full, by door
bank = [rd('ideas/raw_ideas.md').replace('# Raw ideas', '# Idea bank', 1), '', '---', '', '# The ideas in full', '']
for f, name in DOORS:
    t = rd(f'ideas/sources/{f}.md')
    if not t: continue
    ideas = t.split('\n## Ideas', 1)[1] if '\n## Ideas' in t else '\n'.join(re.split(r'\n(?=### [A-Z]+-\d)', t)[1:])
    bank += [f'## {name}', '', ideas.strip(), '']
open(OUT + 'I02_idea_bank.md', 'w').write('\n'.join(bank))

# I01 — the doors: the method, then each door's reference lists
def dropped_arcs():
    parts = []
    for f in sorted(glob.glob(S + 'borrowing/arc_verdicts/batch_*.md')):
        for sec in re.split(r'\n(?=### `)', open(f).read())[1:]:
            if re.search(r'\*\*Verdict: drop', sec):
                parts.append('\n' + sec.strip().replace('\n### ', '\n#### '))
    return '\n'.join(parts)
doors = rd('ideas/tool/doors_method.md') + '\n\n---\n\n# Reference for the doors\n'
if rd('ideas/sources/tellings.md'):
    doors += '\n## Ways of telling and situations, as listed from the tried promos\n' + head(rd('ideas/sources/tellings.md')).replace('\n## ', '\n### ')
summ = rd('borrowing/arc_verdicts/SUMMARY.md')
if summ:
    doors += f"\n\n## {SRC}'s arcs, and why some were not borrowed\n" + summ.split('\n', 1)[1].replace('\n## ', '\n### ')
    doors += '\n\n## The arcs not borrowed, each with what it depends on and why it was set aside\n' + dropped_arcs()
if rd('ideas/sources/near_misses.md'):
    doors += '\n\n## The near-miss promos\n' + head(rd('ideas/sources/near_misses.md')).replace('\n### ', '\n#### ').replace('\n## ', '\n### ')
if rd('ideas/sources/competitors.md'):
    doors += "\n\n## Competitors' ads kept\n" + head(rd('ideas/sources/competitors.md')).replace('\n## ', '\n### ')
open(OUT + 'I01_doors.md', 'w').write(doors)

# I04, I05 — copies
open(OUT + 'I04_tried_map.md', 'w').write(rd('ideas/tried_map.md'))
open(OUT + 'I05_story_bible.md', 'w').write(rd('story_bible/story_bible.md'))
for f in ['I01_doors.md', 'I02_idea_bank.md', 'I03_shape_feelings.md', 'I04_tried_map.md', 'I05_story_bible.md']:
    print(f, len(open(OUT + f).read().split()), 'words')
