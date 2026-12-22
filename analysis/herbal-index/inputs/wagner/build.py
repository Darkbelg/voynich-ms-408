"""Reconcile Wagner's illustrated figures with references and earlier witnesses."""
import csv
import hashlib
from collections import Counter
import re
from PIL import Image
from extract import BASE, HERE, PDF, TEXT
from render import render
from readings import BOOKS, DUPLICATES, EXCLUDED, PARTS, TAXA, VARIANTS

FIELDS="id book title date location status label common taxon image box original url register note".split()


def read(path):
    with path.open(encoding="utf-8",newline="") as stream:
        return list(csv.DictReader(stream,delimiter="\t"))


def write(path,rows,keys=None):
    with path.open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,keys or list(rows[0]),delimiter="\t",lineterminator="\n")
        writer.writeheader()
        for row in rows:
            assert all("\n" not in str(s) and "\t" not in str(s) for s in row.values())
            writer.writerow(row)


def reference(source,place,fig):
    if source=="clm28531":
        leaf=place.split()[-1]
        if fig=="3.87":
            leaf="151r"
        for page in range(232,240):
            if re.search(r"fol\. "+leaf+r"\s",TEXT[page-1]):
                return f"Appendix 2, p. {page-10}, f. {leaf}."
        raise ValueError(leaf)
    if source=="onb2277":
        if fig=="4.4":
            return "Figure and list say 28r. Appendix 4, p. 246, lists both under 38r."
        return "Appendix 4, p. "+("245." if fig=="4.2" else "246.")
    if source=="vienna93":
        return "Wagner dates this witness to the first half of the 13th century, p. 43."
    return ""


def main():
    register=BASE/"sources.tsv"
    (num,metadata),=[(n,r) for n,r in enumerate(read(register),2) if BASE/r["path"]==PDF]
    assert hashlib.sha256(PDF.read_bytes()).hexdigest()==metadata["sha256"]
    figures=read(HERE/"figures.tsv")
    assert len({r["figure"] for r in figures})==len(figures)==157
    existing={r["id"]:r for name in ("others","purdue","plates")
              for r in read(HERE.parent/(name+".tsv"))}
    for key in DUPLICATES.values():
        assert key in existing,key
    pages={int(r["pdf_page"]) for r in figures if r["figure"] not in EXCLUDED}
    render(pages)
    inventory,audit=[],[]
    seen=set()
    for figrow in figures:
        fig=figrow["figure"]
        n=int(figrow["pdf_page"])
        if fig in EXCLUDED or fig in DUPLICATES:
            audit.append(dict(**figrow,action=EXCLUDED.get(fig,"duplicate"),ids=DUPLICATES.get(fig,"")))
            continue
        source=figrow["source"].replace("Eg 747","Eg. 747")
        book,title,date=BOOKS[source]
        img=HERE/f"pages/p{n:03}.jpg"
        x,y,X,Y=map(int,figrow["box"].split(","))
        place=figrow["place"].replace("fol.4","fol. 4")
        a,b=fig.split(".")
        ids=[]
        with Image.open(img) as im:
            assert 0<=x<X<=im.width and 0<=y<Y<=im.height
        for i,(side,label,box) in enumerate(PARTS.get(fig,[("",figrow["label"],None)])):
            part="ab"[i] if side else ""
            f=fig+part
            seen.add(f)
            key=f"{book}-w{a}-{int(b):03}{part}"
            ids.append(key)
            if fig in VARIANTS:
                label+="|"+VARIANTS[fig]
            taxon,common,detail=TAXA[f]
            desc=f"Wagner (2006), p. {n-10}, fig. {fig}."
            note=" ".join(filter(None,[desc,reference(book,place,fig),detail]))
            loc=" · ".join(filter(None,[place,side,f"Wagner fig. {fig}",f"PDF p. {n}"]))
            if box:
                l,t,r,d=box
                assert 0<=l<r<=X-x and 0<=t<d<=Y-y,(fig,box)
                crop=f"{l+x},{t+y},{r+x},{d+y}"
            else:
                crop=figrow["box"]
            fragment=f"#page={n}"
            status="uncertain" if f=="3.93" else "named" if label else "unnamed"
            inventory.append(dict(id=key,book=book,title=title,date=date,location=loc,status=status,label=label,
                                  common=common,taxon=taxon,image=str(img),box=crop,original=str(PDF)+fragment,
                                  url=metadata["url"]+fragment,register=f"{register}#L{num}",note=note))
        audit.append(dict(**figrow,action="split" if len(ids)>1 else "included",ids="|".join(ids)))
    assert seen==set(TAXA),seen.symmetric_difference(TAXA)
    assert len(inventory)==len({r["id"] for r in inventory})
    write(HERE/"coverage.tsv",audit)
    write(HERE.parent/"wagner.tsv",inventory,FIELDS)
    print(len(inventory),Counter(r["book"] for r in inventory))
    print(len(pages),Counter(r["action"] for r in audit))


if __name__=="__main__":
    main()
