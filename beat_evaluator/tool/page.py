"""
A BRIEF BECOMES A PAGE A WRITER CAN READ — markdown in, HTML out, nothing retyped.

The first two briefs were turned into pages by hand-editing HTML, which is slow and is how a
writer's own quoted line acquires a stray character. This does the conversion mechanically from
`brief_<CODE>.md` and checks the result before writing it: every section heading in the markdown
must appear in the page, or it refuses.

The shell (fonts, palette, the note to the writer) lives in page_shell.html with a <!--BODY-->
marker. Style changes go there; this file only ever fills the marker.

    python3 page.py SHLOK01 [out.html]
"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHELL = os.path.join(HERE, 'page_shell.html')

SUB = ('Read in seven parts, in the order they matter — what you built, your hook and what it '
       'does, how the arc moves beat by beat, what is working, what is going wrong, where you '
       'hand over, and what it all rests on.')


def esc(t):
    t = html.escape(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<em>\1</em>', t)
    t = re.sub(r'`([^`]+?)`', r'<code>\1</code>', t)
    return t


def to_html(md):
    lines = md.splitlines()
    if lines and lines[0].startswith('# Brief'):
        lines = lines[1:]
    out, buf = [], []
    inlist = scene = False

    def flush():
        if buf:
            out.append('<p>' + '<br>'.join(esc(b) for b in buf) + '</p>')
            buf.clear()

    def close_list():
        nonlocal inlist
        if inlist:
            out.append('</ul>')
            inlist = False

    def close_scene():
        nonlocal scene
        if scene:
            out.append('</div>')
            scene = False

    for ln in lines:
        s = ln.rstrip()
        if s.startswith('> '):
            flush(); close_list()
            if not scene:
                out.append('<div class="scene">'); scene = True
            out.append('<blockquote>' + esc(s[2:]) + '</blockquote>')
            continue
        close_scene()
        if not s.strip():
            flush(); close_list(); continue
        if s.startswith('#### ') or s.startswith('### '):
            flush(); close_list()
            out.append('<h4>' + esc(s.split(' ', 1)[1]) + '</h4>')
        elif s.startswith('## '):
            flush(); close_list(); out.append('<h3>' + esc(s[3:]) + '</h3>')
        elif s.startswith('# '):
            flush(); close_list(); out.append('<h2>' + esc(s[2:]) + '</h2>')
        elif s.strip() in ('---', '***', '___'):
            flush(); close_list(); out.append('<hr>')
        elif re.match(r'^\s*(?:[-*+]|\d+\.) ', s):
            flush()
            if not inlist:
                out.append('<ul>'); inlist = True
            out.append('<li>' + esc(re.sub(r'^\s*(?:[-*+]|\d+\.) ', '', s)) + '</li>')
        elif inlist and s.startswith('  '):
            out[-1] = out[-1][:-5] + ' ' + esc(s.strip()) + '</li>'
        else:
            close_list(); buf.append(s)
    flush(); close_list(); close_scene()
    return '\n'.join(out)


def main():
    code = sys.argv[1]
    md = open(os.path.join(HERE, f'brief_{code}.md'), encoding='utf-8').read()
    who = code.rstrip('0123456789').title()
    body = to_html(md)

    # VERIFY BEFORE WRITING. A section silently lost in conversion is a section the writer never
    # reads, and nothing downstream would notice.
    heads = re.findall(r'^# (.+)$', md, re.M)
    lost = [h for h in heads if not h.startswith('Brief for the writer')
            and esc(h) not in body]
    if lost:
        sys.exit(f'these sections did not survive conversion: {lost}')

    page = open(SHELL, encoding='utf-8').read()
    page = re.sub(r'<title>.*?</title>', f'<title>TAB Q1 Brief — {who}</title>', page, 1, re.S)
    page = page.replace('<!--BODY-->',
                        '<div class="wrap">\n<header class="mast">\n'
                        '<p class="kicker">The Alpha’s Bride · beat evaluator</p>\n'
                        f'<h1>TAB Q1</h1>\n<p class="sub">{who}’s beats. {SUB}</p>\n'
                        '</header>\n<main>\n' + body + '\n</main>')
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, f'page_{code}.html')
    open(out, 'w', encoding='utf-8').write(page)
    print(f'  {len(heads) - 1} sections · {len(page):,} chars · {out}')


if __name__ == '__main__':
    main()
