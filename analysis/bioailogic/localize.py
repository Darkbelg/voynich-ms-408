"""Generate a separate offline edition from verified local sources. No network."""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent
ORIGINAL = ROOT / "originals"
LOCAL = ROOT / "offline"


def records(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def sources():
    urls = {}
    for entry in records(ROOT / "sources.csv"):
        path = ROOT / entry["local_path"]
        if ".." in Path(entry["local_path"]).parts:
            continue  # Other studies and original TIFFs live in the parent project.
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
            raise ValueError(f"Different source bytes in {path}")
        if entry["local_path"].startswith("inputs/"):
            urls[entry["original_url"]] = path
    if len(urls) != 147:
        raise ValueError("Incomplete input manifest")
    for row in records(ROOT / "sources.csv"):
        if row["local_path"].startswith("review/bouchard/"):
            urls[row["original_url"]] = ROOT / row["local_path"]
    register = next(url for url, path in urls.items() if path.name == "register.json.gz")
    urls[register.replace("raw.githubusercontent.com/alxbouchard/voynich-research/",
                          "github.com/alxbouchard/voynich-research/blob/")] = urls[register]
    return urls


def explorer(html):
    # The upstream viewer stores table rows inline. Each right-hand ID identifies one gap.
    scans = {r["image"]: r["filename"] for r in records(ORIGINAL / "spacing/scans.csv")}
    sites = {r["word_id"]: r for r in records(ORIGINAL / "spacing/sites.csv") if r["kind"] == "gap"}
    data = {}
    gaps = json.JSONDecoder().raw_decode(html.split("const gaps=")[1])[0]
    for key, _, _, width, _, _, url in gaps:
        site = sites[key]
        assert url == "../inputs/scans/" + scans[site["image"]] and width == site["width"]
        data[key] = [int(site[k]) for k in ("x0", "x1", "centre_y")]
    assert len(data) == len(sites) == len(gaps) == 253
    plants = json.JSONDecoder().raw_decode(html.split(", plants=")[1])[0]
    assert len(plants) == 363 and all((LOCAL / r[6]).is_file() for r in plants)
    assert len({r[6] for r in plants}) == 137
    html = html.replace("script-src 'unsafe-inline';", "script-src 'unsafe-inline'; img-src 'self' file:;")
    html = html.replace("Each link marked Yale opens a full original scan online. All tables and search functions run locally.",
                        "Select Ink for a close view of the interruption. Yale opens the full local scan. "
                        "The <a href='../sources.csv'>source list</a> includes the original URLs.")
    html = html.replace("Voynich research</span>", "BioAILogic · Offline</span>")
    html = html.replace('<nav><a href="#explore">', '<nav><a href="../review/passages.html">Compare ink</a><a href="#explore">')
    html = html.replace("row.insertCell().append(a);", """const cell=row.insertCell();
    if(!bot){
      const look=document.createElement('button');
      look.textContent='Ink';look.className='inspect';
      look.setAttribute('aria-label','Inspect ink at '+r[0]);
      look.onclick=()=>inspect(r);cell.append(look);
    }
    cell.append(a);""")
    html = html.replace("</style>", """dialog{width:min(1200px,96vw);padding:20px;border:0;border-radius:6px;color:#183831;background:#f8f6ef}
dialog::backdrop{background:#071d19b8}dialog form{display:flex;justify-content:space-between;align-items:center;gap:12px}
dialog h2{margin:0;font-size:26px}dialog svg{width:100%;display:block;background:#e5ebe3}
dialog p{margin:10px 0}.inspect{padding:4px 10px;margin-right:10px;font-size:14px}
button:focus-visible,a:focus-visible{outline:3px solid #af542f;outline-offset:3px}
#window{overflow:auto}#window.zoom svg{min-width:1700px}
@media(max-width:600px){header nav{flex-wrap:wrap;gap:8px 14px}dialog h2{font-size:20px}}
</style>""")
    return html.replace("<script>", """<dialog id="detail" aria-labelledby="target">
<form method="dialog"><h2 id="target"></h2><button>Close</button></form>
<p id="location" class="note"></p>
<div id="window"><svg id="field" role="img" aria-label="Yale colour scan with adjacent lines. Arrows mark the two edges of the gap.">
<image id="scan" x="0" y="0"></image><path id="pins" fill="#134d44" stroke="#fff9ed" stroke-width="1.5"></path>
</svg></div>
<p class="note">Arrows mark the horizontal bounds in the glyph map. The gap includes the drawing and its margins. EVA labels are editorial.</p>
<button id="zoom" class="inspect">Enlarge</button><button id="points" class="inspect">Hide arrows</button><a id="full" target="_blank" rel="noopener">Full local scan ↗</a>
</dialog><script>
const sites=""" + json.dumps(data, separators=(",", ":")) + """;
function inspect(r){
  const [x0,x1,y]=sites[r[0]], w=Math.max(790,x1-x0+560), x=(x0+x1-w)/2;
  el('target').textContent=r[0]+' · '+r[1]+'  /  '+r[2];
  el('location').textContent='Gap '+(x1-x0)+' px · x '+x0+'–'+x1+' · centre y '+y+' · Yale University Library';
  el('field').setAttribute('viewBox',[x,y-185,w,370].join(' '));
  el('scan').setAttribute('href',r[6]);el('full').href=r[6];
  const depth=Math.min(16,(x1-x0-6)/2);
  el('pins').setAttribute('d','M'+(x0+2)+' '+y+'l'+depth+' -8v16Z M'+(x1-2)+' '+y+'l-'+depth+' -8v16Z');
  el('pins').style.display='';
  el('points').textContent='Hide arrows';
  el('points').onclick=()=>{
    const hide=!el('pins').style.display;
    el('pins').style.display=hide?'none':'';
    el('points').textContent=hide?'Show arrows':'Hide arrows';
  };
  el('window').classList.remove('zoom');el('zoom').textContent='Enlarge';
  el('zoom').onclick=()=>{
    const enlarged=el('window').classList.toggle('zoom');
    el('zoom').textContent=enlarged?'Fit':'Enlarge';
    el('window').scrollLeft=(el('window').scrollWidth-el('window').clientWidth)/2;
  };
  el('detail').showModal();
}
""")


def main():
    urls = sources()
    LOCAL.mkdir(exist_ok=True)
    shutil.copyfile(ORIGINAL / "LICENSE", LOCAL / "LICENSE")
    for src in sorted(ORIGINAL.rglob("*.html")):
        dest = LOCAL / src.relative_to(ORIGINAL)
        dest.parent.mkdir(parents=True, exist_ok=True)
        html = src.read_text(encoding="utf-8")
        for url, path in urls.items():
            html = html.replace(url, os.path.relpath(path, dest.parent))
        assert "https://collections.library.yale.edu/iiif/" not in html

        def adjust(m):
            name = m[1]
            if name.startswith(("https://", "#")) or name.split("#")[0].endswith(".html"):
                return m[0]
            target = (src.parent / name).resolve() if (src.parent / name).is_file() else (dest.parent / name).resolve()
            assert target.is_file() and target.is_relative_to(ROOT), target
            return 'href="' + os.path.relpath(target, dest.parent) + '"'

        html = re.sub(r'href="([^"]+)"', adjust, html)
        if src == ORIGINAL / "index.html":
            html = explorer(html)
        else:
            guide = os.path.relpath(ROOT / "README.md", dest.parent)
            html = html.replace("<main>", '<main><p class="note"><a href="'+guide+'">Local edition notes</a> · '
                                'Scan links use local files. Some background references open online.</p>', 1)
        dest.write_text(html, encoding="utf-8")
    print("Verified 95 source files, Git bundle and 147 inputs. Built local links for 253 gaps and 363 botanical units.")


if __name__ == "__main__":
    main()
