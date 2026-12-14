#!/usr/bin/env python3
"""Build the single-file pages from src/.

    python3 tools/build.py            build every page
    python3 tools/build.py --check    report pages whose built copy is out of date

Each src/<path>.html becomes <path>.html with src/core.js inlined and the shared
page shell (src/shell-head.html, src/shell-tail.html: mobile layout and keypad) added.
A page can take marked parts of a neighbouring page with /*<include other.html shared:name>*/.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'
TAG = '<script src="core.js"></script>'

INC = re.compile(r'/\*<include ([\w.-]+) (shared:\w+)>\*/')

def include(page, s):
    """/*<include other.html shared:name>*/ is replaced by the text between /*<shared:name ...>*/ and /*</shared:name>*/
    in other.html (same folder), so two pages can be built from one copy of the drawing code."""
    def sub(m):
        src = (page.parent / m.group(1)).read_text(encoding='utf-8')
        a = re.search(r'/\*<' + m.group(2) + r'[^>]*>.*?\*/', src, re.S)
        b = src.find('/*</' + m.group(2) + '>*/')
        if not a or b < 0:
            raise SystemExit(f'{page}: no {m.group(2)} in {m.group(1)}')
        return src[a.end():b]
    return INC.sub(sub, s)

def build(page, core, head, tail):
    s = include(page, page.read_text(encoding='utf-8'))
    if TAG not in s or '</head><body>' not in s or '</body></html>' not in s:
        raise SystemExit(f'{page}: not a figure page (missing core.js tag or page skeleton)')
    # the wobble and colour controls are hidden by each page's own CSS, so the hidden attribute is dropped
    c = core.replace('<div class="ctl" hidden><label for="wb">', '<div class="ctl"><label for="wb">')
    c = c.replace('<div class="ctl" hidden><label>Colour</label>', '<div class="ctl"><label>Colour</label>')
    s = s.replace('</head><body>', head + '</head><body>', 1)
    s = s.replace(TAG, '<script>\n' + c + '\n</script>', 1)
    i = s.rindex('</body></html>')
    return s[:i] + tail + s[i:]

def main():
    check = '--check' in sys.argv
    core = (SRC / 'core.js').read_text(encoding='utf-8')
    head = (SRC / 'shell-head.html').read_text(encoding='utf-8')
    tail = (SRC / 'shell-tail.html').read_text(encoding='utf-8')
    stale = 0
    for page in sorted(SRC.rglob('*.html')):
        if page.name.startswith('shell-'):
            continue
        out = ROOT / page.relative_to(SRC)
        new = build(page, core, head, tail)
        old = out.read_text(encoding='utf-8') if out.exists() else None
        if new == old:
            continue
        stale += 1
        if check:
            print('out of date:', out.relative_to(ROOT))
        else:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(new, encoding='utf-8')
            print('built:', out.relative_to(ROOT))
    if not stale:
        print('all pages up to date')
    sys.exit(1 if check and stale else 0)

if __name__ == '__main__':
    main()
