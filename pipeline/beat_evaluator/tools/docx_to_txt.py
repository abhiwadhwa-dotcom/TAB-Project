"""Turn a Word file (.docx) into plain text, one paragraph per line.
Usage: python3 docx_to_txt.py <in.docx> <out.txt>"""
import re, sys, zipfile
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
src, out = sys.argv[1], sys.argv[2]
root = ET.fromstring(zipfile.ZipFile(src).read('word/document.xml'))
lines = []
for p in root.iter(W + 'p'):
    parts = []
    for el in p.iter():
        if el.tag == W + 't':
            parts.append(el.text or '')
        elif el.tag == W + 'tab':
            parts.append('\t')
        elif el.tag in (W + 'br', W + 'cr'):
            parts.append('\n')
    lines.append(''.join(parts))
text = '\n'.join(lines)
text = re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'
open(out, 'w', encoding='utf-8').write(text)
print(f'{out}: {len(text)} characters, {len(lines)} paragraphs')
