"""Rebuild the Pavia and Bologna picture and source coverage inventories offline."""
import csv
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
BASE = Path("analysis/north-italy/herbals")
ORG = BASE / "originals"
REG = BASE / "sources.tsv"
sources = {}
with REG.open(encoding="utf-8") as f:
    for line, row in enumerate(csv.DictReader(f, delimiter="\t"), 2):
        if row["sha256"]:
            sources[BASE / row["path"]] = (row, str(REG) + f"#L{line}")
items = []
links = defaultdict(list)
files = sorted(p for name in ("pavia", "bologna") for p in (ORG / name).glob("*.jpg"))
for p in files + [ORG / n for n in ("obbiso.pdf", "pavia.html", "bologna.html", "bologna-index.html",
                                    "bologna-item-25.html", "bologna-item-29.html")]:
    assert sources[p][0]["sha256"] == hashlib.sha256(p.read_bytes()).hexdigest(), p

def add(book, title, date, num, p, loc, label, note, box=None, taxon="", common="", pdf=None):
    info, reg = sources[p]
    suffix = f"#page={pdf}" if pdf else ""
    key = book + "-" + num
    if box:
        w, h = Image.open(p).size
        x, y, r, b = [round(v * s / 100) for v,s in zip(box, (w,h,w,h))]
        assert 0 <= x < r <= w and 0 <= y < b <= h
        box = f"{x},{y},{r},{b}"
    links[p].append(key)
    items.append([key, book, title, date, loc, "missing" if pdf else "named" if label else "unnamed",
                  label, common, taxon, "" if pdf else str(p), box or "", str(p)+suffix,
                  info["url"]+suffix, reg, note])

# Boxes are percentages of each source scan. Allow slight overlap at touching foliage.
regions = {
    85: [(15,1,54,89), (58,0,94,83)],
    89: [(20,4,61,92), (55,20,99,83)],
    92: [(2,9,57,72), (54,4,96,86)],
    127: [(32,2,80,85), (60,0,100,100)],
    154: [(4,7,48,96), (41,7,85,96)],
    258: [(9,27,48,100), (51,27,92,100)],
}
single = {115:(26,25,90,90), 122:(0,3,92,77), 123:(5,5,98,80), 128:(6,3,85,69),
          138:(1,24,95,99), 140:(5,6,95,58), 197:(3,15,99,100), 234:(0,1,99,77),
          248:(8,37,93,100), 249:(50,32,68,85)}
special = {
    45:"Also shown as Mandragora in pavia.html, lines 1055–58.",
    51:"Expanded as in findings.md §46, paired text on scan 109.",
    66:"See also findings.md §61.",
    85:"One caption interrupted by number 86 spans both stems. Attribution shared.",
    89:"One caption for the pair, with an alternate name. Attribution shared.",
    127:"The right plant's blade crosses into the left plant's flowers.",
    249:"Single green leaf between text columns. Heading above it.",
}
variants = {}
for row in (HERE/"headings.txt").read_text(encoding="utf-8").splitlines():
    picture, text, centre, name = row.split(" ", 3)
    variants[int(picture)] = (int(text), int(centre), name)

for line in (HERE/"captions.txt").read_text(encoding="utf-8").splitlines():
    n, y, cap = line.split(" ", 2)
    n = int(n)
    p = ORG / f"pavia/{n:04}.jpg"
    fol = sources[p][0]["version_or_scope"].split("XML, ")[-1]
    boxes = regions.get(n,[single.get(n)])
    labels = cap.split(" / ")
    assert len(labels)==len(boxes) or n in (85,89)
    for i,box in enumerate(boxes):
        label = labels[i % len(labels)]
        top = { (92,1):1020, (127,1):225, (154,1):1430 }.get((n,i), int(y))
        desc = f"Working reading of caption, y {top}–{top+375} px."
        if n in variants:
            text, centre, name = variants[n]
            label += "|" + name
            assert ORG/f"pavia/{text:04}.jpg" in sources
            desc += f" Last form from corresponding heading, scan {text}, y ≈ {centre} px."
        if n in special:
            desc += " " + special[n]
        if "?" in label:
            desc += " Lettering uncertain."
        side = (" · left"," · right")[i] if len(boxes)==2 else ""
        add("pavia","Pavia, Biblioteca Universitaria, Aldini 211","14th century",
            f"{n:04}-{i+1:02}",p,f"{fol} · scan {n}{side}",label,desc,box)
assert len(items)==160

def pavia(book, title, date, num, name, loc, label, note, box=None, taxon=""):
    add(book, "Pavia, Biblioteca Universitaria, "+title, date, f"{num:03}", ORG / ("pavia/"+name+".jpg"),
        loc, label, note, box, taxon)
pavia("pavia528","Aldini 528","1779",1,"aldini-528-achillea-millefolium","Mascaroni plate","Achillea millefolium",
      "Watercolour. Pavia library article pavia.html, lines 1061–68.",taxon="Achillea millefolium")
for i,caption in enumerate(("CHAMA…on albu[m]?","SMILAX ASPERA…?"),1):
    pavia("pavia533","Aldini 533","1525–1530",i,f"aldini-533-illustrazione-{i}",f"Library image {i}",caption,
          "Partial reading under plant impression. Method and date in pavia.html, lines 1069–74.")
for i,cap in enumerate(("Mela Carla","Pera butirra vernina","Mela lazzerola"),1):
    pavia("paviapomona","Gallesio, Pomona italiana","1817–1839",i,f"pomona-italiana-{i}",f"Library image {i}",
          cap,"Fruit and sections belong to the same plate. Captions in pavia.html, line 1095.")
for i,(img,loc,cap,box) in enumerate((
    ("-2","ch. lviii, left","Barba siluana|plantago aquatica",(7,32,43,73)),
    ("-2","ch. lix, right","Balaustia",(47,23,82,64)),
    ("","signature B ii, left","Trifolium acaule?",(3,19,43,89)),
    ("","signature B ii, right","Alkekengi?|Solanum … rubrum?",(44,20,83,89))),1):
    pavia("paviahortus","Hortus sanitatis","15th century",i,"hortus-sanitatis"+img,loc,cap,
          ("Printed text below woodcut." if img else "Handwritten annotation by roots, uncertain.") +
          " Pavia incunable described in pavia.html, lines 1075–90.",box)

def bologna(pattern):
    found = list((ORG/"bologna").glob(pattern+"*.jpg"))
    assert len(found)==1
    return found[0]
add("bologna153","Bologna, Biblioteca Universitaria, Aldrovandi 153","1390–1430","024r",
    ORG/"bologna/aldrovandi-153-24r.jpg","f. 24r","Herba palma Christi|Palma Cristi",
    "BUB transcription and identification, bologna.html lines 241 and 273. Obbiso p. 199 no. 45 also gives Palma Cristi and Orchis maculata. Date from bologna-item-29.html line 109.",
    (23,5,70,64),"Dactylorhiza maculata|Orchis maculata L.")
# Obbiso p. 102 and pp. 198–99 n. 1 give order and the two three-picture folios.
pages = (BASE/"derived/obbiso.txt").read_text(encoding="utf-8").split("\f")
entries = {}
for pdf in (202,203):
    for line in pages[pdf-1].splitlines():
        match = re.fullmatch(r"(\d+)\.\s+([^()]+?)(?: \((.*)\))?",line.strip())
        if match:
            n, raw, sci = match.groups()
            entries[int(n)] = (raw.replace(" = ","|"), sci or "", pdf)
assert sorted(entries)==list(range(1,55))
n=0
for folio in range(143,169):
    for slot in range(1,4 if folio in (158,163) else 3):
        n+=1
        label,taxon,pdf = entries[n]
        loc=f"f. {folio}r · no. {n}"
        note=f"Obbiso p. {pdf-4} no. {n}, paired names from MSS 152 and 153 in 152 order. "
        if n==1:
            p=bologna("omeka-original-070c")
            label="Herba Helilotria Alchimistarum|"+label
            note+="Image and taxon in bologna-item-25.html lines 91–154. Illilotris is the 153 parallel."
        else:
            p=ORG/"obbiso.pdf"
            note+="Folio inferred from distribution on p. 102. No local plate."
        add("bologna152","Bologna, Biblioteca Universitaria, Aldrovandi 152","16th century",f"{n:03}",p,
            loc,label,note,taxon=taxon,pdf=pdf if n!=1 else None)
assert n==54
add("bolognamonstra","Bologna, Aldrovandi, Monstrorum historia","1642","034",bologna("omeka-medium-5252"),
    "Botaniche parallele item 34","Ramus serpentiformis","Thumbnail. bologna-index.html line 121 and Obbiso p. 200, Simulacra 5.",taxon="Clematis vitalba L.")
add("bolognadendro","Bologna, Aldrovandi, Dendrologia","1667","003",bologna("omeka-medium-6f1e"),
    "Botaniche parallele item 3","Arbor Indica in insula Ferri","Thumbnail. bologna-index.html line 166 and Obbiso p. 202, Dendrologia 6.",
    taxon="Laurus canariensis Willd.|Ocotea foetens (Aiton) Baill.|Juniperus L.|Podocarpus L'Hér. ex Pers.")
add("bolognault","Botaniche parallele, Aldrovandi homepage plate","","001",ORG/"bologna/ulisse.jpg",
    "ulisse.jpg","Cucurbita perennia alba maior…?|Cucurbita Indica Mathioli…?","Partial label on right. Homepage illustration via Wikimedia, shelfmark unverified.")

def reason(p):
    if links[p]:
        return "indexed"
    if p.stem.isdigit():
        n=int(p.stem)
        if n==6:
            return "Faint reverse impression matching scan 8."
        if n==130:
            return "Fragmentary green offset matching tips on 129."
        if n in (1,2,3,4,5,266,267,268,269,270):
            return "Binding, end matter or blank."
        return "Text, erasure or blank. No independent botanical illustration seen."
    if p.stem=="aldini-211-proibito":
        return "Erased text, alternate view of scan 134."
    if p.stem=="aldini-211-mandragora":
        return "Alternate view of scan 45."
    if p.stem.startswith("bologna-"):
        return "Text or handwriting detail." if int(p.stem[-2:])<17 else "Photograph of Brendel model. Painted backdrop cropped and obscured."
    if p.stem.endswith("-thumb") or "070c065" in p.stem:
        return "Duplicate size or crop."
    if any(fragment in p.stem for fragment in ("0cdc6","7adfe","f40e7")):
        return "Portrait."
    assert any(fragment in p.stem for fragment in ("0bb96","da8d9","df6d4"))
    return "Plant photograph."

def write(path, fields, records):
    with path.open("w",encoding="utf-8",newline="") as out:
        wr=csv.writer(out,delimiter="\t",lineterminator="\n")
        wr.writerow(fields.split())
        for row in records:
            assert len(row)==len(fields.split()) and all("\n" not in v and "\t" not in v for v in row)
            wr.writerow(row)
assert len(files)==317
assert len({r[0] for r in items})==len(items)
assert all(re.fullmatch("[a-z0-9-]+",r[0]) and r[0].startswith(r[1]+"-") for r in items)
medieval = {"pavia", "paviahortus", "bologna153"}
main = [r for r in items if r[1] in medieval]
later = [r for r in items if r[1] not in medieval]
assert len(main)==165 and all(r[9] for r in main)
assert len(later)==63
assert all(r[10] for r in main if len(links[Path(r[9])])>1)
assert set(variants) <= {int(k[6:10]) for k,*_ in main if k.startswith("pavia-")}

def outcome(p):
    status = reason(p)
    if status=="indexed" and links[p][0].split("-")[0] not in medieval:
        return "later.tsv only, late or undated"
    return status

write(HERE/"coverage.tsv","file register result ids",
      ([str(p),sources[p][1],outcome(p),"|".join(links[p])] for p in files))
fields = "id book title date location status label common taxon image box original url register note"
write(HERE.parent/"pavia.tsv", fields, main)
write(HERE/"later.tsv", fields, later)
print("Main",Counter(r[1] for r in main), "Later",Counter(r[5] for r in later))
