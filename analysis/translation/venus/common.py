"""Read all data from the visual book's current exports. Keep compounds whole."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import *
import pairs
from itertools import permutations,combinations,product
from random import Random
D=HERE/'venus'
P='Mars Sun Venus Mercury Moon Saturn Jupiter'.split()
Z='Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()
signs=Z[:9]+Z[11:]
houses=dict(Mars=['Aries','Scorpio'],Venus=['Taurus','Libra'],Mercury=['Gemini','Virgo'],Jupiter=['Pisces','Sagittarius'],Moon=['Cancer'],Sun=['Leo'],Saturn=[])
want=['H004','H040','H003','H120','F165']
plants_for=dict(Venus=want,Mercury=['H046'],Jupiter=['H094'],Moon=['H127'],Sun=['H032'])
spots={121:[126,84,92,96,100,104,117],130:[219,222,223,224,221,220,218]}
order='Saturn Jupiter Venus Mercury Sun Moon Mars'.split()
def data():
    pp=pages()
    h=herbal(pp,plants())
    del h['H050'],h['H078'],h['H082'],h['H087'],h['H119'] # one text per leaf, using H120 for shared yarrow leaf
    assert len({tuple(addr(l) for l in ls) for ls in h.values()})==len(h)
    panel=next(r for r in rows(HERE/'contexts.tsv') if r['context']=='178/2')
    ws=set(map(int,panel['words'].split()))
    t=select(pp[178],lambda m:m.word in ws)
    assert ws=={m.word for l in t for m in l}
    mapping={int(r['run']):(r['sign'],int(r['band']),r['folio']) for r in rows(HERE.parent/'grounding/centres/rings.tsv')}
    rings=defaultdict(list)
    bands=defaultdict(list)
    for s in range(127,135):
        for l in pp[s]:
            if l[0].kind!='ring':continue
            k,b,f=mapping[l[0].word]
            assert all(mapping[m.word]==(k,b,f) for m in l)
            rings[k].append(l)
            bands[k,b].append(l)
    assert sum(map(len,rings.values()))==36
    labels={(s,p):next(l for l in pp[s] if l[0].line==n) for s in spots for n,p in zip(spots[s],order)}
    return h,dict(h,F165=t,**rings),bands,labels
def string(x):return ' '.join(x)
def clean(u):return all(m.certain for m in u)
def stretch(mm,strict=True):
    return tuple(c for m in mm for c in ([(v or g) if strict else g for g,v,*_ in m.components] if m.components else seq([m],strict)))
def runs(ll,mode,strict,lower=3,lo=4,hi=10):
    for u in units(ll,mode):
        if mode=='line':
            for i in range(len(u)-lo+1):
                for n in range(lo,min(hi,len(u)-i)+1):
                    yield u[i:i+n]
        elif len(u)>=lower:yield u
def keys(ll,mode,strict,**kwargs):
    return {seq(mm,strict) for mm in runs(ll,mode,strict,**kwargs) if clean(mm)}
def location(u):
    return dict(scan=u[0].scan,row=u[0].line,ink=addr(u),box=boxes(u),actual=string(seq(u)),parts=string(stretch(u)),words=' '.join(map(str,dict.fromkeys(m.word for m in u))),tentative=' '.join(str(m.ink) for m in u if not m.certain))
def previous(ll,u,mode):
    l=next(l for l in ll if u[0] in l)
    cuts=list(units([l],mode if mode!='line' else 'index'))
    at=next(j for j,v in enumerate(cuts) if u[0] in v)
    v=cuts[at]
    if v[0]!=u[0]:return 'inside',()
    if not at:return 'start',()
    v=cuts[at-1]
    return addr(v),v
if __name__=='__main__':
    h,text,bands,labels=data()
    print(len(h),len(text),len(bands))
    for k,u in labels.items():print(k,seq(u),addr(u),clean(u))
