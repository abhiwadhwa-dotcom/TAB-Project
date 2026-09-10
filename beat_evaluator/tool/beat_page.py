"""
A BEAT TABLE AS A PAGE — the three columns, as the tool holds them.

What happens is the writer's own words, moved across byte for byte by ingest.py. The two state
columns are the tool's reading of each beat, derived one beat at a time and never filled in where
a beat does not support one: an unread cell says UNREADABLE rather than guessing, and the page
shows that plainly, because a beat the tool could not read is a beat no finding may rest on.

    python3 beat_page.py CODE [out.html]
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHELL = os.path.join(HERE, 'page_shell.html')
BT = os.path.join(HERE, '..', 'data', 'beat_tables')

EXTRA = """
<style>
.bt{width:100%;border-collapse:collapse;margin:22px 0;font-size:14px}
.bt th{text-align:left;font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.09em;
 text-transform:uppercase;color:var(--ink-3);font-weight:500;padding:0 14px 8px 0;
 border-bottom:1px solid var(--rule-2);vertical-align:bottom}
.bt td{padding:15px 14px 15px 0;border-bottom:1px solid var(--rule);vertical-align:top;
 color:var(--ink-2);line-height:1.55}
.bt td.n{width:34px;font-family:"IBM Plex Mono",monospace;color:var(--brass);font-weight:500;
 padding-right:6px}
.bt td.w{width:42%;color:var(--ink)}
.bt tr:last-child td{border-bottom:none}
.slug{display:block;font-family:"IBM Plex Mono",monospace;font-size:10.5px;color:var(--ink-3);
 letter-spacing:.03em;margin-bottom:7px;text-transform:uppercase}
.unread{color:var(--change);font-family:"IBM Plex Mono",monospace;font-size:11.5px}
.psbox{background:var(--sunk);border-left:3px solid var(--brass);border-radius:0 3px 3px 0;
 padding:17px 21px;margin:14px 0 26px;font-family:Newsreader,Georgia,serif;font-size:1.02rem;
 color:var(--ink-2)}
.wrapscroll{overflow-x:auto}
</style>
"""


def esc(t):
    return html.escape(t or '')


def main():
    code = sys.argv[1]
    d = json.load(open(os.path.join(BT, f'{code}.json'), encoding='utf-8'))
    beats = d['beats']
    rows = []
    for i, b in enumerate(beats, 1):
        what = (b.get('what_happens') or '').strip()
        slug = ''
        m = re.match(r'\s*\[([^\]]{3,160})\]\s*(.*)', what, re.S)
        if m:
            slug, what = m.group(1), m.group(2).strip()
        def cell(v):
            v = (v or '').strip()
            if not v or v.upper().startswith('UNREADABLE'):
                return ('<span class="unread">UNREADABLE — this beat does not support a '
                        'reading, and none was invented</span>')
            return esc(v)
        rows.append(
            f'<tr><td class="n">{i}</td>'
            f'<td class="w">{"<span class=slug>" + esc(slug) + "</span>" if slug else ""}'
            f'{esc(what)}</td>'
            f'<td>{cell(b.get("underlying_emotion"))}</td>'
            f'<td>{cell(b.get("listener_state"))}</td></tr>')

    unread = sum(1 for b in beats
                 if not (b.get('underlying_emotion') or '').strip()
                 or (b.get('underlying_emotion') or '').upper().startswith('UNREADABLE'))
    page = open(SHELL, encoding='utf-8').read()
    page = re.sub(r'<title>.*?</title>', f'<title>Beat Table — {code}</title>', page, 1, re.S)
    ps = (d.get('ps') or '').strip()
    body = (
        '<div class="wrap">\n<header class="mast">\n'
        '<p class="kicker">The Alpha’s Bride · beat table</p>\n'
        f'<h1>{esc(code)}</h1>\n'
        f'<p class="sub">{len(beats)} beats, handing into the '
        f'{"Ring of Fire" if d.get("base") == "rof" else "Forever in the Past"} base. '
        'The first column is the writer’s own words, unaltered. The other two are the tool’s '
        'reading of each beat, taken one beat at a time.</p>\n</header>\n<main>\n'
        + (f'<h2>The PS this arrives from</h2>\n<div class="psbox">{esc(ps)}</div>\n' if ps else '')
        + '<h2>The beats</h2>\n<div class="wrapscroll"><table class="bt">'
        '<tr><th></th><th>What happens</th><th>What the character feels</th>'
        '<th>What the listener feels</th></tr>\n' + '\n'.join(rows) + '</table></div>\n'
        + (f'<p><strong>{unread} of {len(beats)} beats</strong> carry no character reading — '
           'the beat does not put anyone’s interior on the page, so none was invented and no '
           'finding rests on it.</p>\n' if unread else '')
        + '</main>')
    page = page.replace('</style>', '</style>' + EXTRA, 1).replace('<!--BODY-->', body)
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, f'beats_{code}.html')
    open(out, 'w', encoding='utf-8').write(page)
    print(f'  {len(beats)} beats · {unread} unread · {len(page):,} chars · {out}')


if __name__ == '__main__':
    main()
