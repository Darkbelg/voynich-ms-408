"""Link twelve inside inscriptions to signs before testing the historical herbal."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'planets'))
from herbs import *
from near import sectors
D=Path(__file__).resolve().parent
M=list(rows(D/'map.tsv'))
BODY={r['body']:r['plant'] for r in M}
primary={r['body'] for r in M if r['use']=='direct'}
styles=['strict','tips','pooled','expanded']
owner=dict(zip(Z,'Mars Venus Mercury Moon Sun Mercury Venus Mars Jupiter Saturn Saturn Jupiter'.split()))
layouts={}
accepted=[]
for offset,direction in product(range(12),[1,-1]):
    a={p:Z[(offset+i*direction)%12] for i,p in enumerate(sectors)}
    tag=Z[offset]+('+' if direction==1 else '-')
    layouts[tag]=a
    if {owner[a[p]] for p in P}==set(P):accepted.append(tag)
assert len(accepted)==2
def encode(u,style):
    if style=='expanded':return stretch(u)
    if style=='tips':return tuple('G3' if m.base=='G3' else m.strict for m in u)
    return seq(u,style!='pooled')
def coord(k,l,style):
    return dict(place=k,code=string(encode(l,style)),**location(l))
def library():
    pp=pages()
    h,t,bands,L=data()
    dr=plants()
    all_herbs=herbal(pp,dr)
    panels={p['context']:set(map(int,p['words'].split())) for p in rows(HERE/'contexts.tsv')}
    labels={p['id']:set(map(int,p['words'].split())) for p in rows(HERE/'labels/register.tsv') if p['words']}
    texts={}
    mapped=defaultdict(list)
    for k,r in dr.items():
        n=str(r.get('plant',''))
        if n not in set(BODY.values()):continue
        mapped[n].append(k)
        if k.startswith('H'):texts[k]=all_herbs[k];continue
        ll=pp[int(r['scan'])]
        panel=next(p['context'] for p in rows(HERE/'drawings.tsv') if p['id']==k)
        texts[k]=select(ll,lambda m:m.word in panels[panel] and m.kind=='line')
        if k in labels:texts['label'+k]=select(ll,lambda m:m.word in labels[k])
    for name,lf,ll,*_ in targets(L,bands):
        if name not in ('paragraph','face'):continue
        for l in ll:texts.setdefault(name+lf(l[0]),[]).append(l)
    for p in sectors:assert len(texts['face'+p])==1
    for (s,p),l in L.items():texts[str(s)+p]=[l]
    assignments={r['folio']:r['sign'] for r in rows(HERE.parent/'grounding/centres/rings.tsv')}
    source={(int(r['scan']),int(r['segment'])):r['panel'][1:] for r in rows(HERE.parent/'grounding/frequency/sky-register.tsv') if r['section']=='zodiac'}
    for s in range(127,135):
        for l in pp[s]:
            assert l[0].kind in ['label','ring']
            folios={source[m.scan,m.seg] for m in l}
            for folio in sorted(folios):
                spans=select([l],lambda m:source[s,m.seg]==folio)
                texts.setdefault('sheet'+folio,[]).extend(spans)
                if l[0].kind=='ring':texts.setdefault('ring'+folio,[]).extend(spans)
    for z in signs:
        for fk in ['ring','sheet']:
            texts[fk+z]=sum((texts[fk+k] for k,v in assignments.items() if z==v),[])
        assert {addr(l) for l in texts['ring'+z]}=={addr(l) for l in t[z]}
    return texts,mapped,assignments
def queries(l,style):
    w=encode(l,style)
    if len(w)>=3 and clean(l):yield 'full',w
    for mode in ('index','trial'):
        for u in units([l],mode):
            if len(u)>=3 and clean(u):yield mode,encode(u,style)
    for j in range(4,len(l)):
        for mode,u in [('start',l[:j]),('end',l[-j:])]:
            if clean(u):yield mode,encode(u,style)
def matches(ll,style,queries):
    lengths=sorted({len(w) for w in queries})
    for l in ll:
        v=[(c,i) for i,m in enumerate(l) for c in encode([m],style)]
        z=tuple(c for c,i in v)
        for i in range(len(v)):
            for n in lengths:
                if i+n>len(v):break
                w=z[i:i+n]
                if w not in queries:continue
                u=l[v[i][1]:v[i+n-1][1]+1]
                if clean(u):yield w,u,i,int(not i and i+n==len(v))
def savefile(name,rr,cols=None):save(D/(name+'.tsv'),rr,cols)
def list_boxes():
    texts,mapped,assignments=library()
    print('domiciles',accepted,mapped)
    return texts,mapped,assignments
if __name__=='__main__':
    T,B,F=list_boxes()
    savefile('inscriptions',[dict(sector=(sectors.index(p)+10)%12+1,**{tag:layouts[tag][p] for tag in accepted},**coord(k,l,'strict'))
       for p in sectors for k in ['face'+p,'121'+p,'130'+p,'paragraph'+p] for l in T.get(k,[])])
    savefile('orientations',[dict(name=k,selected=int(k in accepted),**v) for k,v in layouts.items()])

