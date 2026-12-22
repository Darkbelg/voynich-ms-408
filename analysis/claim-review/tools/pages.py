"""Readable HTML next to each main Markdown file. Run: uv run -q --with markdown python3 tools/pages.py"""
import markdown, re, html, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]
L = ['REPORT.md', 'README.md', *[str(p.relative_to(A)) for d in ('colour', 'results', 'results/passages', 'results/commonness', 'own-look', 'design') for p in sorted((A / d).glob('*.md'))]]
CSS = ':root{--b:#f7f5f0;--i:#22201c;--l:#ddd7ca;--a:#2f5d62;--c:#fff}@media(prefers-color-scheme:dark){:root{--b:#1b1a18;--i:#ece7dc;--l:#3c3933;--a:#8fc1c6;--c:#262421}}body{margin:0 auto;max-width:900px;padding:24px;background:var(--b);color:var(--i);font:17px/1.6 system-ui,sans-serif;overflow-wrap:anywhere}a{color:var(--a)}table{border-collapse:collapse;font-size:.9rem;display:block;overflow-x:auto}td,th{border:1px solid var(--l);padding:5px 9px;text-align:left;vertical-align:top;overflow-wrap:normal}img{max-width:100%;height:auto;background:var(--c);border-radius:4px}blockquote{border-left:3px solid var(--l);margin-left:0;padding-left:16px}code{font-size:.88em}h1{line-height:1.2}'
made = {p for p in L if (A / p).exists()}
selected = set(sys.argv[1:]) or made
if selected - made: raise ValueError(selected - made)
for p in sorted(selected):
    t = (A / p).read_text(); b = markdown.markdown(t, extensions=['tables', 'fenced_code', 'sane_lists', 'toc'], tab_length=2)
    def fix(m):
        u = m[1]; base = (A / p).parent
        if re.match(r'https?:|#', u): return m[0]
        f, _, h = u.partition('#'); q = (base / f).resolve()
        try: r = str(q.relative_to(A))
        except ValueError: return m[0]
        return f'href="{f[:-3]}.html{"#" + h if h else ""}"' if r in made and f.endswith('.md') else m[0]
    b = re.sub(r'href="([^"]+)"', fix, b); h = re.search(r'^# (.+)', t, re.M)
    (A / p).with_suffix('.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(re.sub(r"[`*]", "", h[1]) if h else p)}</title><style>{CSS}</style><body>{b}</body></html>\n')
print(len(selected), 'pages')
