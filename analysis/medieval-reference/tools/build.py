"""Rebuild the library offline with Python, Pillow and pdfinfo."""
import csv, hashlib, json, os, re, sqlite3, subprocess, unicodedata as ud
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

os.chdir(Path(__file__).resolve().parents[1])
def check(test, context):
    if not test:
        raise ValueError(context)

def read(path):
    with open(path, encoding="utf-8", newline="") as src:
        data = list(csv.DictReader(src, delimiter="\t", quoting=csv.QUOTE_NONE))
    check(data and all(None not in r and None not in r.values() for r in data), path)
    return data

def sha(path):
    with open(path, "rb") as f:
        h = hashlib.sha256()
        for data in iter(lambda: f.read(1048576), b""):
            h.update(data)
        return h.hexdigest()

def fold(s):
    s = ud.normalize("NFD", s.lower().replace("ſ", "s"))
    return " ".join("".join(c for c in s if not ud.category(c).startswith("M")
                             and c not in "()[]?").split())

def verify_cambridge(d):
    with Image.open(d/"derived/4r.png") as page:
        parts = [r for r in read(d/"sources.tsv") if re.fullmatch(r"originals/4r-\d-\d.jpg",r["path"])]
        check(len(parts)==15, d)
        area, boxes = 0, []
        for r in parts:
            x,y,w,h = map(int,r["url"].split("/")[-4].split(","))
            box = x,y,x+w,y+h
            check(0<=x<x+w<=page.width and 0<=y<y+h<=page.height, box)
            check(all(x>=c or a>=x+w or y>=e or b>=y+h for a,b,c,e in boxes),box)
            boxes.append(box)
            with Image.open(d/r["path"]) as tile:
                check(tile.size==(w,h) and not ImageChops.difference(
                    page.crop(box).convert("RGB"),tile.convert("RGB")).getbbox(), box)
            area += w*h
        check(area==page.width*page.height, "Incomplete 4r")

def build():
    guide = read("tools/guide.tsv")
    sources, passages, lines = [], [], []
    by_id, totals = {}, Counter()
    for d in [*sorted({Path("cases")/row["case"] for row in guide}), Path("research")]:
        case = d.name
        registered = {}
        for r in read(d/"sources.tsv"):
            file = d/r["path"]
            check(file.is_file() and sha(file)==r["sha256"],file)
            check(r["path"] not in registered and all(r.values()) and r["url"].startswith("http"),r)
            registered[r["path"]]=r
            sources.append(dict(witness=case,**r,local=str(file)))
            totals["files"]+=1
            if file.suffix.lower() in (".jpg",".jpeg",".png"):
                with Image.open(file) as im:
                    im.verify()
                totals["image_headers"]+=1
        check({str(x.relative_to(d)) for x in (d/"originals").rglob("*") if x.is_file()}=={k for k in registered if k.startswith("originals/")},d)
        if case=="research":
            continue
        if case=="english":
            verify_cambridge(d)
        blocks = read(d/"passages.tsv")
        text = read(d/"lines.tsv")
        if case=="paired":
            blocks+=read(d/"lunar-passages.tsv")
            text+=read(d/"lunar-lines.tsv")
        if case=="ghent":
            canvases=json.loads((d/"originals/ghent.json").read_text())["items"]
            check(len(canvases)==219, case)
            for i,c in enumerate(canvases,1):
                base=c["items"][0]["items"][0]["body"]["id"].split("/full/")[0]
                for suffix in (["","full"] if i in (147,148,155,156) else [""]):
                    f=f"originals/{i:03d}{suffix}.jpg"
                    src=registered[f]["url"]
                    check(src==c["rendering"][0]["id"] if i in (14,217) else
                          src==base+("/full/full/0/default.jpg" if suffix else "/full/1800,/0/default.jpg"),f)
                    with Image.open(d/f) as im:
                        check(im.size==((c["width"],c["height"]) if suffix or i in (14,217) else (1800,im.height)),f)
        if case=="occitan":
            blocks = read("review/27r-passages.tsv")+blocks
            text = read("review/27r-lines.tsv")+text
        for r in blocks:
            key=case+"/"+r["id"]
            check(key not in by_id and all(r.values()),key)
            r["original_box"]=r["bbox"]
            r["original_english"]=r["english"]
            r["original_caution"]=r["caution"]
            r["review"]=""
            if key=="baths/index-s":
                r["english"]=r["english"].replace("XXXVI","XXVI")
                r["caution"]="Followed the index after seeing the fertility reference. The reference for sweating is corrected to XXVI. The prose about the arm belongs with the intervening stomach entry."
                r["review"]="The independent reader and an enlarged view show two x shapes before vi. Bath XXVI on 27v names sweat in its fifth verse. The infertility references II and XIX are unchanged."
            if key=="german/toes":
                r["english"]=r["english"].replace("[flying eyes?]","[watering eyes?]")
                r["caution"]="An overdue menstrual period is likely, though unnamed. Pregnancy is unstated. The second eye complaint remains uncertain."
                r["review"]="The second reader suggests fließende on 4. Compare the tall joined form in laßen immediately above and the lower g in augen. The late event in 7–11 remains unnamed."
            if key=="german/moon":
                r["review"]="The independent reader proposes ſwinne(n) on line 4, possibly referring to the Moon disappearing. The minims do not settle the endpoint."
            if key=="english/four-r":
                r["bbox"]="512,1840,4800,4760"
                r["review"]="View extended to include the final descender. The reading before herbys on 10 also permits a possessive."
            if key=="french/b":
                r["bbox"]="2810,2670,4670,4720"
                r["review"]="View extended for the long s on 14. The following paragraph is outside this transcription."
            if key=="baths/sudatorium":
                r["english"]=r["english"].replace("The building has no liquid and is aptly called","Without liquid, the house is aptly called").replace("full of frogs","full of [frogs?]")
                r["review"]="The first phrase may describe how the bath works. The building could still contain a vessel of water. The identification of frogs is tentative."
            if key in {"occitan/saluia","occitan/scabiosa"}:
                r["review"]="Correction to the case notes. Only 27r has lo · ♡ · et las venas in full. The outline appears with other continuations on 28r and 29v. Cor is a proposed word for the drawing."
            if key=="occitan/mayre":
                r["review"]="Compare literal blossoms in flo² de pruner blanc and flo² de sambuc on 29v, box 1150,3020,3890,3570. The possessive and plural favour a different sense on 28v."
            if key=="latin/t05v":
                r["review"]="The small lower mark near 1320,1555 on line 4 has no separate encoding. On line 2 the third shaft is easiest to see at high magnification. Two readers initially saw only two."
            image=d/r["image"]
            x,y,a,b=map(int,r["bbox"].split(","))
            with Image.open(image) as im:
                w,h=im.size
                check(0<=x<a<=w and 0<=y<b<=h,key)
            check(r["image"] in registered or (case=="english" and image.name=="4r.png"),key)
            source=registered[r["source"]]
            by_id[key]=dict(uid=key,witness=case,**r,scan=str(image),width=w,height=h,
                            photo_sha256=sha(image),url=source["url"],version=source["version"],
                            retrieved=source["retrieved"])
        for n,r in enumerate(text,1):
            key=case+"/"+r["passage"]
            check(key in by_id and all(r[k] for k in ("diplomatic","expanded","line")),r)
            for name in ("diplomatic","expanded","note"):
                r["original_"+name]=r[name]
            if key=="baths/index-s" and r["line"]=="7":
                for layer in ("diplomatic","expanded"):
                    r[layer]=r[layer].replace("xxxvi.","xxvi.")
                r["note"]="Red S. Two x shapes, then vi. Earlier xxxvi withdrawn after comparison with the enlarged scan. See the second reader and 27v."
            if key=="german/toes" and r["line"]=="4":
                for layer in ("diplomatic","expanded"):
                    r[layer]=r[layer].replace("fliegende","flie[ß?]ende")
                r["note"]+=" Earlier fliegende. A tall loop like the one in laßen above favours fließende."
            if key=="german/moon" and r["line"]=="4":
                r["note"]="The endpoint of the three days is uncertain."
                r["note"]+=" Alternative ſwinne(n) could imply waning or disappearance. The upright strokes are difficult to divide."
            lines.append(dict(uid=key,sequence=n,**r,folded_diplomatic=fold(r["diplomatic"]),
                              folded_expanded=fold(r["expanded"])))
    for g in guide:
        p=by_id[g["case"]+"/"+g["id"]]
        group=p["language"].split(",")[0].split(" (")[0]
        for k in filter(None,g["readers"].split("|")):
            check(Path("readers",k+".md").is_file(),k)
        passages.append(dict(**p,title=g["title"],selection=g["selection"],
                             readers=g["readers"],language_group=group))
    check(Counter(p["uid"] for p in passages)==Counter(by_id.keys()), "guide mismatch")
    check(set(l["uid"] for l in lines)==set(by_id),"empty passage")
    for case,filename,n in [("french","MS626",646),("italian","b18763571",220),
                            ("obstetrics","MS49",154),("occitan","MS418",74)]:
        path=Path("cases",case,"originals",filename+".pdf")
        info=subprocess.check_output(["pdfinfo",str(path)],text=True,env={**os.environ,"LC_ALL":"C"})
        check(int(re.search(r"Pages:\s+(\d+)",info)[1])==n+1,path)
    for case,pattern,count,start in [("baths",r"uv_ms_0838_(\d{4})_",86,1),
                                     ("english",r"MS-ADD-09309-000-(\d{5})[.]jp2/full/",77,0)]:
        numbers={int(m[1]) for r in sources if r["witness"]==case and (m:=re.search(pattern,r["url"]))}
        check(numbers==set(range(start,start+count)),(case,numbers))
    for case,n in [("german",166),("paired",386),("latin",224)]:
        d=Path("cases",case,"originals")
        manifest=json.loads((d/("vmanifest.json" if case=="latin" else "manifest.json")).read_text())
        canvases=manifest["items"] if case=="latin" else manifest["sequences"][0]["canvases"]
        check(len(canvases)==n,(case,len(canvases)))
        if case=="latin":
            check(all((d/f"c{i:03}.jpg").exists() for i in range(1,n+1)),case)
        else:
            check(all((d/c["images"][0]["resource"]["@id"].split("/")[-1]).exists() for c in canvases),case)
    db=sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys=ON")
    for table,rows,constraints in [
        ("sources",sources,"PRIMARY KEY(witness,path)"),
        ("passages",passages,"PRIMARY KEY(uid), FOREIGN KEY(witness,source) REFERENCES sources(witness,path)"),
        ("lines",lines,"PRIMARY KEY(uid,line), FOREIGN KEY(uid) REFERENCES passages(uid)")]:
        fields=list(rows[0])
        columns=",".join('"'+k+'" '+("INTEGER" if k in {"sequence","width","height"} else "TEXT")+" NOT NULL" for k in fields)
        db.execute(f'CREATE TABLE {table} ({columns},{constraints})')
        db.executemany(f'INSERT INTO {table} VALUES ({",".join("?" for _ in fields)})',
                       [[r[k] for k in fields] for r in rows])
    db.execute("CREATE VIEW concordance AS SELECT p.uid,p.language_group,p.shelfmark,p.folio,p.title,"
               "p.scan,p.bbox,l.line,l.diplomatic,l.expanded,l.note,l.folded_diplomatic,l.folded_expanded "
               "FROM passages p JOIN lines l USING(uid) ORDER BY p.uid,l.sequence")
    db.commit()
    check(db.execute("PRAGMA integrity_check").fetchone()==("ok",) and not db.execute("PRAGMA foreign_key_check").fetchall(),"SQLite")
    with sqlite3.connect("corpus.sqlite") as out:
        db.backup(out)
    db.close()
    for p in passages:
        p["lines"]=[{k:l[k] for k in ("line","diplomatic","expanded","note")} for l in lines if l["uid"]==p["uid"]]
    import collation
    collation.generate(lines)
    import documents
    documents.generate()
    template=Path("tools/reader.html").read_text(encoding="utf-8")
    page=template.replace("@@DATA@@",json.dumps(passages,ensure_ascii=False).replace("<",r"\u003c"))
    Path("index.html").write_text(page,encoding="utf-8")
    for f in sorted(documents.active_pages()):
        for link in re.findall(r"\]\(([^)#]+)",re.sub(r"`[^`]*`","",f.read_text(encoding="utf-8"))):
            if "://" in link:
                continue
            check((f.parent/link.split("?")[0]).exists(),(f,link))
            totals["local_markdown_links"]+=1
    print(dict(totals))
    print(len(passages),"passages,",len(lines),"rows,",len(set(p['scan'] for p in passages)),"scans,",len(set((p["witness"],p["folio"]) for p in passages)),"folio faces")
    for k in ("language_group","witness","selection"):
        print(k,dict(Counter(p[k] for p in passages)))
    print("Image hashes, source paths, Cambridge pixels, dimensions, line keys, SQLite and links OK.")

if __name__=="__main__":
    build()
