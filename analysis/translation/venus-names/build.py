"""Reproduce the historical name register and local browser crops. No MS 408 files."""
import argparse
import csv
import hashlib
from functools import lru_cache
from html import escape as h
import io
from pathlib import Path
import re
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HI = ROOT / "analysis/herbal-index"
VEN = ROOT / "analysis/north-italy/herbals"
REG = ROOT / "analysis/claim-review/sources"
PLANTS = {2:"vervain", 6:"herb Paris", 7:"water lily", 18:"yarrow", 31:"thistle", 45:"teasel", 59:"maidenhair fern", 63:"polypody"}

def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def loc(path, line=""):
    return "../../../" + str(path.relative_to(ROOT)) + (f"#L{line}" if line else "")

def sheet(data):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=data[0].keys(), lineterminator="\n", delimiter="\t")
    writer.writeheader()
    writer.writerows(data)
    return out.getvalue()

@lru_cache(None)
def verify(path, expect):
    with path.open("rb") as f:
        actual = hashlib.file_digest(f, "sha256").hexdigest()
    assert actual == expect, (path, actual)

def sources():
    base = {r["id"]:r for r in rows(HI / "plants.tsv")}
    meta = {r["id"]:r for r in rows(HI / "sources.tsv")}
    marciana = {r["path"]:(i,r) for i,r in enumerate(rows(VEN / "sources.tsv"), 2)}
    for key in dict.fromkeys(r["key"] for r in rows(HERE / "readings.tsv")):
        if key.startswith("marciana-"):
            scan = key.split("-")[-1]
            rel = f"originals/marciana/{scan}.jpg"
            i,src = marciana[rel]
            image = VEN / rel
            original = loc(image)
            link = loc(VEN / "sources.tsv", i)
            title, date = [base["marciana-0275"][k] for k in ("title","date")]
            version = src["version_or_scope"]
            folio = "f. " + version.split("Carta: ")[1] + ", scan " + scan
            inst, retrieval, url, sha = [src[k] for k in ("author_institution","retrieved_utc","url","sha256")]
        else:
            rec,src = base[key],meta[key]
            image = ROOT / rec["image"]
            original = "../../../" + src["original"]
            link = "../../../" + src["register"]
            title, date, folio = [rec[k] for k in ("title","date","location")]
            inst, retrieval, version, url, sha = [src[k] for k in ("institution_or_author","retrieved","version_or_location","url","sha256")]
        verify(HERE / original.split("#")[0], sha)
        register, n = link.split("#L")
        assert sha in (HERE / register).read_text().splitlines()[int(n)-1], link
        with Image.open(image) as im:
            w,hgt=im.size
        yield key, dict(title=title, date=date, location=folio, image=loc(image), width=w, height=hgt,
                        view_sha256=hashlib.sha256(image.read_bytes()).hexdigest(), original=original,
                        url=url, institution=inst, retrieved=retrieval, version=version, sha256=sha, register=link)

def secondary():
    for src, line, lines, use in (
        ("a-09",15,"pp. 10–11, nos. 35, 36 and 42","Fischer reads Auslasser and expands the first word on 130r."),
        ("a-09",16,"L578–595, 619–624, 1298–1301","Text extraction of the preceding PDF. Fischer’s identification in no. 180 is not a Venus caption."),
        ("a-02",6,"L7066–7077, 16175–16176, 18137, 20223–20224","Mowat, Alphita. Leads for the disputed teasel/thistle name, vervain and yarrow."),
        ("a-02",12,"L14577–14582, 15265–15273, 15861–15863, 15944–15946, 16646–16648","Fischer, 1929. Leads for yarrow, teasel, water lily, Paris and vervain."),
        ("commonness-a-02",2,"L7832–7836, 7892–7893","Spuria Macri in Choulant. Cacabus est Veneris and the editor’s note."),
    ):
        register = REG / f"SOURCES-{src}.tsv"
        r = rows(register)[line-2]
        path,url,author,date,sha = list(r.values())[:5]
        if src == "a-09" and line == 16:
            url = rows(register)[13]["url"]
        verify(ROOT / path,sha)
        yield dict(local=loc(ROOT / path),url=url,author=author,retrieved=date,sha256=sha,
                   register=loc(register,line),position=lines,use=use)

def render():
    refs=dict(sources())
    full=[]
    cards=[]
    for i,r in enumerate(rows(HERE / "readings.tsv"),1):
        assert len(r)==7 and all(r.values())
        num,key=int(r["number"]),r["key"]
        s=refs[key]
        a,b,c,d=map(int,r["xyxy"].split(","))
        assert 0<=a<c<=s["width"] and 0<=b<d<=s["height"], (key,r["xyxy"])
        w,ht=c-a,d-b
        img=s["image"]
        style=f"width:{100*s['width']/w:.6f}%;left:{-100*a/w:.6f}%;top:{-100*b/ht:.6f}%"
        picture=(f'<a href="{img}" class="crop" style="aspect-ratio:{w}/{ht};max-width:{min(680,int(w*6),int(w*410/ht))}px">'
                 f'<img src="{img}" style="{style}" alt="{h(r["reading"])}"></a>')
        name=f'{num} · {PLANTS[num]} · {r["role"]}'
        cards.append(f'''<article id="r{i}">
<h2><a href="#r{i}">{i:02}</a> &nbsp;{name}</h2>
<p>{h(s["title"])} · {h(s["date"])} · {h(s["location"])}</p>{picture}
<p class="words">{h(r["reading"])}</p><p>{h(r["expansion_or_sense"])}</p>
<p>{h(r["comment"])}</p>
<small><a href="{h(img)}">Full local image</a> at {r["xyxy"]} · <a href="{h(s["original"])}">Local source</a> · <a href="{h(s["url"])}">Original</a> · <a href="{h(s["register"])}">Register</a></small>
</article>''')
        full.append(dict(id=i,**r,**s))
    html='''<!doctype html><html lang="en"><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Venus in herbal names</title><style>
body{max-width:84rem;padding:1.5rem;margin:auto;background:#f8f6ef;color:#2d2722;font:1rem/1.45 system-ui}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(32rem,100%),1fr));gap:1.5rem}
article{padding:1rem;background:white;border-top:solid 3px #8f4728}article:target{outline:2px solid #953819}
h1,.words{font-family:Georgia,serif}.words{font-size:1.45rem;color:#70331e;margin-bottom:0}p{margin:.5rem 0}
a{color:#235864}h2{font-size:1.05rem;margin:.2rem 0}.crop{display:block;position:relative;overflow:hidden;width:100%;margin:1rem 0}
img{position:absolute;height:auto;max-width:none}small{color:#554944}
</style><h1>Venus in herbal names</h1>
<p>Inspect the historical witnesses for plants 2, 6, 59 and the two reserves. Select an image to open its entire page.
Parentheses or brackets show editorial supplies. A question mark flags an uncertain reading.</p>
<p><a href="README.md">Findings</a> · <a href="witnesses.tsv">Table and sources</a> · <a href="#r22">Yarrow</a> · <a href="#r25">Water lily</a></p>
<main>'''+"\n".join(cards)+"</main></html>\n"
    yield "witnesses.tsv",sheet(full)
    yield "editions.tsv",sheet(list(secondary()))
    yield "index.html",html

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    opts=parser.parse_args()
    for path, data in render():
        if opts.check:
            assert (HERE / path).read_text()==data, path
        else:
            (HERE / path).write_text(data)
        print(path,len(data.encode()),"bytes")
    if opts.check:
        for path,pattern in (("index.html",r'(?:src|href)="([^"]+)"'),("README.md",r"\]\(([^)]+)\)")):
            links={u.split("#")[0] for u in re.findall(pattern,(HERE / path).read_text()) if not u.startswith(("https://","#"))}
            assert all((HERE / u).is_file() for u in links),[u for u in links if not (HERE / u).is_file()]
            print(path,len(links),"local links checked")
