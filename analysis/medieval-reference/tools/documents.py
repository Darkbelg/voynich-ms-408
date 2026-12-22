"""Render the notes locally without editing the saved markdown."""
import html, re
from PIL import Image
import os
from pathlib import Path
from urllib.parse import urlsplit,unquote,quote
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "guide"

def active_pages():
    # Keep unselected case folders and unrelated reader drafts out of the edition.
    active={row.split("\t")[0] for row in (ROOT/"tools/guide.tsv").read_text().splitlines()[1:]}
    for f in ROOT.rglob("*.md"):
        parts=f.relative_to(ROOT).parts
        if "originals" in parts or (parts[0]=="cases" and parts[1] not in active):
            continue
        if parts[0]=="readers" and f.name.startswith(("check-paduan","degree-")):
            continue
        yield f

def windows(content):
    """Expand ordinary links with an xywh fragment into locally zoomed image windows."""
    def window(match):
        src,x,y,w,h,caption=match.groups()
        x,y,w,h=map(int,(x,y,w,h))
        with Image.open(OUT/src) as im:
            W,H=im.size
        if not (x>=0 and y>=0 and w>0 and h>0 and x+w<=W and y+h<=H):
            raise ValueError(match.group())
        return (f'<a class="detail" href="{src}" aria-label="{caption}">'
                f'<span style="display:block;position:relative;overflow:hidden;aspect-ratio:{w}/{h}">'
                f'<img alt="{caption}" src="{src}" style="position:absolute;max-width:none;width:{100*W/w}%;left:{-100*x/w}%;top:{-100*y/h}%"></span>'
                f'<small>{caption}</small></a>')
    return re.sub(r'<a href="([.\w/-]+[.]jpg)#xywh=(\d+),(\d+),(\d+),(\d+)">([^<>]+)</a>',window,content)

def generate():
    OUT.mkdir(exist_ok=True)
    md=MarkdownIt("commonmark",{"html":False}).enable("table")
    pages={f.resolve():OUT/("--".join(f.relative_to(ROOT).with_suffix(".html").parts))
           for f in active_pages()}
    def rewrite(nodes,f):
        for t in nodes:
            if t.children:
                rewrite(t.children,f)
            for attr in ("href","src"):
                ref=t.attrGet(attr)
                if not ref:
                    continue
                parts=urlsplit(ref)
                if parts.scheme or not parts.path:
                    continue
                p=(f.parent/unquote(parts.path)).resolve()
                if not (p.exists() or p in pages.values()):
                    raise ValueError((f,ref))
                dest=quote(os.path.relpath(pages.get(p,p),OUT))
                t.attrSet(attr,dest+("?"+parts.query if parts.query else "")+("#"+parts.fragment if parts.fragment else ""))
    for source,file in pages.items():
        raw=source.read_text(encoding="utf-8")
        tokens=md.parse(raw)
        rewrite(tokens,source)
        title=html.escape(raw.splitlines()[0].lstrip("# ").strip())
        page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>"""+title+"""</title><style>
*{box-sizing:border-box}body{margin:0;color:#1f302f;background:#fbfaf6;font:18px/1.6 Georgia,serif}
nav{display:flex;flex-wrap:wrap;gap:12px 25px;background:#123d3c;padding:18px max(5%,(100vw - 920px)/2);font:15px system-ui}
nav a{color:white}main{max-width:980px;padding:20px 28px 80px;margin:auto;overflow-wrap:anywhere}
a{color:#165c5a;text-underline-offset:3px}h1,h2,h3{font-weight:normal;line-height:1.13}h1{font-size:clamp(2rem,4vw,2.7rem)}h2{border-top:1px solid #d8d6ca;padding-top:18px;color:#8d3c24;margin-top:1.4em}
th,td{font:15px/1.5 system-ui;text-align:left;border-bottom:1px solid #d8d6ca;vertical-align:top;padding:9px 14px 9px 0}th{font-weight:600}table{border-collapse:collapse;display:block;overflow:auto}td{min-width:110px}
.detail{display:block;text-decoration:none}.detail small{display:block;background:#f0eee6;padding:8px 12px;font:14px/1.45 system-ui}.detail:hover small{text-decoration:underline}img{max-width:100%;height:auto}pre,blockquote{padding:16px;margin:12px 0;background:#f0eee6;border-left:3px solid #a0431e;overflow:auto}code{font:15px/1.65 monospace;background:#f0eee6}li{margin:8px 0}
</style><nav><a href="../index.html">← Reader</a><a href="README.html">Study guide</a><a href="FERTILITY.html">Fertility study</a><a href="MOON.html">Moon and zodiac</a><a href="METHODOLOGY.html">Method</a><a href='"""+quote(os.path.relpath(source,OUT))+"""'>Original notes</a></nav><main>"""
        corrections={"cases/occitan/notes.md":"Correction to the heart comparison. Only 27r has the full phrase about veins. The symbol has other continuations on 28r and 29v.",
                     "cases/english/notes.md":"The reader extends the 4r view down to y4760 to include a descender.",
                     "cases/french/notes.md":"The reader extends the 10rb view down to y4720 to include a descender.",
                     "cases/german/notes.md":"Additional readers have since checked 14r, 15v, 16rb and 17v. On 15v the second eye complaint probably reads fließende.",
                     "cases/baths/notes.md":"Correction to the index. The last number under Sudori reads XXVI. The earlier reading of XXXVI is withdrawn. The reviewed translation of Bath I leaves the scope of absque liquore open."}
        correction=corrections.get(source.relative_to(ROOT).as_posix())
        if correction:
            page+='<blockquote>'+correction+' <a href="METHODOLOGY.html">See review decisions</a>.</blockquote>'
        page+=windows(md.renderer.render(tokens,md.options,{}))+"</main></html>"
        file.write_text(page,encoding="utf-8")
    print(len(pages),"offline essays and reader reports rendered")
if __name__=="__main__":
    generate()
