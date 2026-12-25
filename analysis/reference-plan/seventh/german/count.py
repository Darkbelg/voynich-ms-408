"""Look up literal diplomatic spellings throughout the MLU corpus, including the text outside earlier extracts."""
from pathlib import Path
import tarfile, csv,re,html,hashlib
from collections import Counter
d=Path(__file__).resolve().parent
a=d.parents[2]
def save(p,z):
    with (d/p).open('w',newline='') as f:
        w=csv.DictWriter(f,delimiter='\t',fieldnames=list(z[0]),lineterminator='\n');w.writeheader();w.writerows(z)
forms=['dan','gedan','getan']
rows=[];matches=[]
rg=re.compile(rb'<tok_dipl\b[^>]*?\butf="([^"]*)"[^>]*/?>')
p=a/'germanic/ref/originals/ReF-v1.0.2.tar.gz'
with tarfile.open(p,'r|gz') as f:
    for m in f:
        if not re.search(r'/ref-mlu/F\d+\.xml$',m.name):continue
        b=f.extractfile(m).read()
        sid=Path(m.name).stem
        spellings=[html.unescape(hit[1].decode()) for hit in rg.finditer(b)]
        if len(spellings)!=b.count(b'<tok_dipl '):raise ValueError((sid,len(spellings),b.count(b'<tok_dipl ')))
        words=[s.lower() for s in spellings]
        z=Counter(words)
        counts=Counter()
        if z['gedan']:
            ii=[i for i,w in enumerate(words) if w=='gedan']
            for i,rec in enumerate(rg.finditer(b)):
                if words[i]!='gedan':continue
                onrow=b[:rec.start()].count(b'\n')+1
                token=b[b.rfind(b'<token ',0,rec.start()):rec.start()].split(b'>')[0].decode()
                near=words[i+1:i+5]
                before=words[max(0,i-3):i]
                counts['pre']+=int('dan' in before)
                counts['post']+=int('getan' in near)
                counts['reverse']+=int('getan' in words[max(0,i-4):i])
                counts['repeat']+=int('gedan' in near)
                counts['triple']+=int('dan' in before and 'getan' in near)
                matches.append(dict(witness=sid,xml_line=onrow,token=token,ordinal=i+1,clause=' '.join(spellings[max(0,i-8):i+9])))
                if sid=='F309':
                    (d/'F309-location.txt').write_text('\n'.join(b.decode().splitlines()[onrow-4:onrow+11])+'\n')
        rows.append(dict(witness=sid,archive_path=m.name,sha256=hashlib.sha256(b).hexdigest(),tokens=len(words),
                        **{q:z[q] for q in forms},**{q:counts[q] for q in ('pre','post','reverse','repeat','triple')}))
save('spellings.tsv',sorted(rows,key=lambda a:a['witness']));save('examples.tsv',sorted(matches,key=lambda a:a['witness']))
print(len(rows), {k:sum(r[k] for r in rows) for k in list(rows[0])[3:]})
print([(r['witness'],r['dan'],r['gedan'],r['getan']) for r in rows if r['gedan']])
