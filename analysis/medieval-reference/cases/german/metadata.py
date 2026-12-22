"""Index the files actually obtained, including retrieval URLs, and verify local JPEGs."""
from pathlib import Path
from PIL import Image
import hashlib,json
root=Path("originals")
m=json.loads((root/"manifest.json").read_text())
z=json.loads((root/"zimmermann.json").read_text())
h="Heidelberg University Library"
files={}
def add(name,url,version,inst=h):
 p=root/name
 assert p.exists()
 if p.suffix=='.jpg':
  im=Image.open(p)
  im.load()
 files[name]=[str(p),url,inst,"2026-12-19",version,hashlib.sha256(p.read_bytes()).hexdigest()]
add("manifest.json",m["@id"],"IIIF Presentation 2, DOI 10.11588/diglit.403")
logged={s.split()[1]:s.split()[2] for s in Path("download.log").read_text().splitlines() if s.startswith("saved ")}
for c in m["sequences"][0]["canvases"]:
 r=c["images"][0]["resource"]
 name=r["@id"].split("/")[-1]
 u=logged.get(name,r["@id"])
 if name=="14r.jpg":u=r["service"]["@id"]+"/full/full/0/default.jpg"
 assert Image.open(root/name).size==(c['width'],c['height'])
 add(name,u,"Cod. Pal. germ. 5, IIIF canvas "+c["@id"].split("/")[-1]+", "+c["label"])
add("zimmermann.json",z["@id"],"Karin Zimmermann (ed.), Heidelberg Cpg 1–181, 2003, IIIF Presentation 2")
for c in z["sequences"][0]["canvases"][73:76]:
 u=c["images"][0]["resource"]["@id"]
 add("zimmermann"+u.split("/")[-1],u,"Karin Zimmermann, 2003, p. "+c["label"])
add("biblissima.html","https://iiif.biblissima.fr/collections/manifest/4db9ed08ff541fec0e7c09e5e101caea8e1f1ee1","Cpg 5 finding aid, live HTML","Biblissima IIIF Collections")
add("wikipedia.html","https://de.wikipedia.org/wiki/Codex_Palatinus_germanicus_5","oldid 268400892","Wikipedia contributors, German Wikipedia")
add("prior.html","https://www.thevoynich.org/resources/tools/substrate/static/manuscript-590.html","Record 590, including 2026-10-10 correction","Voynich research records (thevoynich.org)")
add("gallery.html","https://digi.ub.uni-heidelberg.de/bpd/glanzlichter/buchmalerei/miniaturen/wissen_technik.html","Bibliotheca Palatina digital, Wissen und Technik")
import re
for i,u in enumerate(re.findall('src="(https://digi.ub.uni-heidelberg.de/bpd/images/galerie/miniaturen/wissen_technik/[^"]+)"',(root/"gallery.html").read_text())):
 add(f"gallery{i+1}.jpg",u,"Wissen und Technik, slide "+str(i+1))
assert len(files)==182 and set(files)=={p.name for p in root.iterdir()}
with open("sources.tsv","w") as out:
 print('path','url','institution','retrieved','version','sha256',sep='\t',file=out)
 for row in files.values():print(*row,sep='\t',file=out)
