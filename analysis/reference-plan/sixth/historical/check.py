"""Look for one doubled letter before a shared abbreviation in the archived ReF XML."""
from pathlib import Path
import csv, hashlib, re, tarfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

here = Path(__file__).resolve().parent
germanic = here.parents[2] / "germanic"
archive = germanic / "ref/originals/ReF-v1.0.2.tar.gz"
assert hashlib.sha256(archive.read_bytes()).hexdigest() == "288a478d02de5796d14faa0b669879dc6bf67c47e2d7ee261815e15120b99f0e"
with (germanic / "alps/ref/census.tsv").open() as f:
    members = {r["archive_member"]:r for r in csv.DictReader(f, delimiter="\t")
               if r["medium"]=="Handschrift" and (r["time"]=="15,1" or r["sig"] in ("F002","F008"))}

def table(name, header, rows):
    with (here / name).open("w",encoding="utf-8",newline="") as f:
        out=csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow(header.split())
        out.writerows(rows)

marks = "̄ˢꝰ᷑②③⑤"
def basic(s):
    return s.replace("ſ","s").lower()

def screen(tokens):
    freq = Counter()
    expansions = defaultdict(set)
    for t in tokens:
        a, d = t.findall("tok_anno"), t.findall("tok_dipl")
        if len(a)!=1 or len(d)!=1 or d[0].get("utf")!=a[0].get("utf"):
            continue
        w = basic(d[0].get("utf",""))
        freq[w]+=1
        expansions[w].add(basic(a[0].get("ascii","")))
    def options(w):
        return sorted(x for x in expansions[w] if x in freq and x.isalpha()
                      and all(c not in marks for c in x) and x!=w)
    for double in sorted(freq):
        if len(double)<4 or double[-1] not in marks:
            continue
        for i in range(1,len(double)-2):
            if double[i]!=double[i+1] or not double[i].isalpha():
                continue
            single = double[:i]+double[i+1:]
            if not freq[single]:
                continue
            for a in options(single):
                for b in options(double):
                    yield single, double, a, b, freq[single], freq[double], freq[a], freq[b]

def concordance(sig,doc,tokens,data):
    # All occurrences of the selected spellings, including forms split over lines.
    start={}
    for el in doc.find('layoutinfo'):
        if el.tag=="page":
            page=el.get("no")+el.get("side","")
        if el.tag=="column":
            col=el.get("name","")
        if el.tag=="line":
            start[el.get("range").split("..")[0]]=page+col+","+el.get("name")
    xml_rows={m.group(1).decode():n for n,s in enumerate(data.splitlines(),1)
              if (m:=re.search(rb'<token id="(t\d+)"',s))}
    words=[]
    for t in tokens:
        items=[]
        for d in t.findall("tok_dipl"):
            if d.get("id") in start:
                line=start[d.get("id")]
            items.append((line,d.get("utf")))
        words.append(items)
    def context(i):
        result=[]
        prior=None
        for items in words[i-6:i+7]:
            for loc,w in items:
                if prior and loc!=prior:
                    result.append("/")
                result.append(w)
                prior=loc
        return " ".join(result)
    counts=Counter()
    for i,t in enumerate(tokens):
        anns=t.findall("tok_anno")
        for a in anns:
            form=a.get("utf","")
            full=a.get("ascii","")
            family=r"sinn?e(n|̄)" if sig=="F067" else r"nimm?(er|ˢ)"
            if not any(re.fullmatch(family,basic(x)) for x in (form,full)):
                continue
            lemma=a.find("lemma")
            tag=lemma.get("tag") if lemma is not None else ""
            counts[form,full]+=1
            if sig=="F067":
                following[form].append(words[i+1][0][1])
            id_=t.get("id")
            contexts.append([sig,words[i][0][0],id_,xml_rows[id_],t.get("trans"),
                             " ".join(x for _,x in words[i]),form,full,tag,context(i)])
    for (form,full),n in sorted(counts.items()):
        totals.append([sig,form,full,n])

contexts,totals,candidates,sources=[],[],[],[]
following=defaultdict(list)
with tarfile.open(archive, "r|gz") as tar:
    for m in tar:
        if m.name not in members:
            continue
        r=members[m.name]
        sig=r["sig"]
        data=tar.extractfile(m).read()
        doc=ET.fromstring(data)
        tokens=doc.findall("token")
        rows=list(screen(tokens))
        candidates.extend([[sig,*row] for row in rows])
        sources.append([sig,r["date"],len(tokens),len(rows),m.name,hashlib.sha256(data).hexdigest()])
        if sig in ("F067","F024"):
            concordance(sig,doc,tokens,data)

assert len(sources)==len(members)==25
assert sum(r[-1] for r in totals if r[0]=="F067")==53
assert sum(r[-1] for r in totals if r[0]=="F024")==10
table("members.tsv","ms date XML_tokens selected_pairs archive_member sha256",sorted(sources))
table("pairs.tsv","ms single double expansion1 expansion2 marked1 marked2 written1 written2",sorted(candidates))
table("forms.tsv","ms annotated_form ascii tokens",sorted(totals))
for sig in ("F067","F024"):
    table(sig+".tsv","ms folio_line XML_token XML_line trans diplomatic annotated_form ascii lemma six_tokens_each_side",
          [row for row in contexts if row[0]==sig])

# Compare actual diplomatic next tokens, even where a physical line intervenes.
for form, total, exact, folded in [("ſinen",5,0,0),("ſinē",41,0,0),("ſinnen",4,3,3),("ſinnē",3,1,2)]:
    right=following[form]
    assert len(right)==total
    assert right.count("vnd")==exact and sum(w.lower()=="vnd" for w in right)==folded
# The one divided form ends before natûrlichen, retained in F067.tsv.
assert [row[2] for row in contexts if row[5]!=row[6]]==["t1386"]
