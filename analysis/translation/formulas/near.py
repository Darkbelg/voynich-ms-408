"""One sign substitution (including unresolved), internal insertion or deletion per focal sequence."""
import sys, csv, re
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
from corpus import pages,rows
A=D.parents[1]
def g(x):return tuple('G'+s for s in x.split())
S=dict(A=g('87 54'), B=g('5 296 64 75'), C=g('1 87 3a 296 64 75'), D=g('1 87 3a 296 296 64 75'), E=g('1 87 64 75'), X=g('2 296 87 63'), Y=g('2 87 54'))
pp=pages()
photos={int(x['order']):x for x in rows(A.parent/'index.csv')}
alphabet={}
def code(t,pool):
    if pool and t in ('G3a','G3b','G3u'):t='G3'
    if t not in alphabet:alphabet[t]=chr(0x4000+len(alphabet))
    return alphabet[t]
def patterns(pool):
    for k in ['XY','YX','ABCD','ABDC','BCD','BDC','BDE']:
        q=''.join(code(s,pool) for c in k for s in S[c])
        for operation,templates in [
            ('exact',[q]),
            ('substitute',[q[:i]+'.'+q[i+1:] for i in range(len(q))]),
            ('extra',[q[:i]+'.'+q[i:] for i in range(1,len(q))]),
            ('missing',[q[:i]+q[i+1:] for i in range(len(q))])]:
            yield k,operation,q,re.compile('(?=('+'|'.join(templates)+'))')
def run():
  for pooled in [False,True]:
    probes=list(patterns(pooled))
    for expand in [False,True]:
      for scan,lines in pp.items():
        for ll in lines:
            if not ll:continue
            u=[]
            for m in ll:
                if expand and m.components:
                    u.extend((m,var or t,part,box) for t,var,part,tent,box,trial in m.components)
                else:u.append((m,m.strict,m.part,m.box))
            seq=''.join(code(t,pooled) for m,t,p,b in u)
            for k,op,q,rg in probes:
                for hit in rg.finditer(seq):
                    a,b=hit.span(1);t=seq[a:b]
                    if op=='substitute' and t==q:continue
                    if op=='extra' and (t[1:]==q or t[:-1]==q):continue
                    if op=='missing':at=[i+1 for i in range(len(q)) if q[:i]+q[i+1:]==t]
                    elif op=='extra':at=[i+1 for i in range(1,len(t)-1) if t[:i]+t[i+1:]==q]
                    else:at=[i+1 for i,(l,r) in enumerate(zip(q,t)) if l!=r]
                    mm=u[a:b]
                    photo=photos[scan]
                    box=' '.join(str(f(b[j] for m,s,p,b in mm)) for j,f in enumerate((min,min,max,max)))
                    yield dict(key=k,pooled=int(pooled),G13='parts' if expand else 'whole',operation=op,position=' '.join(map(str,at)),uncertain=int(any(not m.certain for m,s,p,b in mm)),scan=scan,folio=photo['yale_label'],row=ll[0].line,ink=' '.join(str(m.ink)+(f'.{p}' if p else '') for m,s,p,b in mm),box=box,actual=' '.join(s for m,s,p,b in mm),local='../../../'+photo['file'],yale=photo['yale_original_url'])
data=list(run())
with (D/'near.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=data[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
print('Rows',len(data),'f22r',sum(x['scan']==43 and x['key']=='XY' for x in data))
print(Counter((x['key'],x['operation'],x['uncertain']) for x in data if x['G13']=='whole' and not x['pooled']))
