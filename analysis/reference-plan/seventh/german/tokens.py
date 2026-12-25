"""Concordance for the full two-part ReF archive, requiring a single complete token."""
from pathlib import Path
import tarfile,re,hashlib,html
from collections import Counter
import csv
d=Path(__file__).resolve().parent
p=d.parents[2]/'germanic/ref/originals/ReF-v1.0.2.tar.gz'
def save(p,z):
    with (d/p).open('w',newline='') as f:
        w=csv.DictWriter(f,delimiter='\t',fieldnames=list(z[0]),lineterminator='\n');w.writeheader();w.writerows(z)
rows=[];cases=[]
# Use the UTF diplomatic pieces from one CorA token. Count it in the strict spelling screen only when it has just one tok_dipl.
rg=re.compile(rb'<token\s[^>]*>.*?</token>',re.S)
dipl=re.compile(rb'<tok_dipl\b[^>]*?\butf="([^"]*)"')
with tarfile.open(p,'r|gz') as f:
    for m in f:
        if not re.search(r'/ref-(mlu|rub)/F\d+\.xml$',m.name):continue
        b=f.extractfile(m).read()
        sid=Path(m.name).stem
        spellings=[];get=[]
        for t in rg.finditer(b):
            ds=dipl.findall(t[0])
            w=html.unescape(ds[0].decode()) if len(ds)==1 else '*'
            if w.lower() in ('gedan','getan','dan'):get.append((len(spellings),w.lower(),t.start(),re.search(rb' id="([^"]*)"',t[0])[1].decode()))
            spellings.append(w)
        assert len(spellings)==b.count(b'<token '),(sid,len(spellings),b.count(b'<token '))
        counts=Counter(w for i,w,x,u in get)
        hits=Counter()
        words=[a.lower() for a in spellings]
        for i,k,x,u in get:
            if k!='gedan':continue
            nearby=words[max(0,i-3):i]
            after=words[i+1:i+5]
            hits['pre']+=int('dan' in nearby)
            hits['post']+=int('getan' in after)
            hits['reverse']+=int('getan' in words[max(0,i-4):i])
            hits['repeat']+=int('gedan' in after)
            hits['triple']+=int('dan' in nearby and 'getan' in after)
            cases.append(dict(witness=sid,xml_line=b[:x].count(b'\n')+1,token=u,ordinal=i+1,clause=' '.join(spellings[max(0,i-8):i+9])))
        rows.append(dict(witness=sid,archive_path=m.name,sha256=hashlib.sha256(b).hexdigest(),tokens=len(words),single=len(words)-words.count('*'),
                         **{q:counts[q] for q in ['dan','gedan','getan']},**{q:hits[q] for q in ('pre','post','reverse','repeat','triple')}))
save('complete.tsv',sorted(rows,key=lambda a:a['witness']));save('hits.tsv',sorted(cases,key=lambda a:a['witness']))
print(len(rows), {k:sum(r[k] for r in rows) for k in list(rows[0])[3:]})
print([(r['witness'],r['dan'],r['gedan'],r['getan']) for r in rows if r['gedan']])
