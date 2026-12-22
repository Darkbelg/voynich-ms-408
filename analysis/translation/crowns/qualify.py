"""Checks on competing readings. Project tags and fresh Macer evidence kept separate."""
from importlib import import_module
from coil import *
T=import_module('round').T
def rates():
    reports=[]
    for mode in ['index','trial']:
        tab=[r for r in rows(D/'contexts.tsv') if r['mode']==mode and r['place'].startswith('H') and r['place'] not in ['H051','H089','H010','H121']]
        for tag in ['leaf','seed','poultice','plaster']:
            for label in ['attested','unknown','']:
                g=[r for r in tab if r[tag]==label]
                reports.append(dict(mode=mode,tag=tag,source=label or 'no assignment',total=len(g),hit=sum(int(r['ring'])>0 for r in g),
                    twice=sum(int(r['ring'])>=2 for r in g),three=sum(int(r['ring'])>=3 for r in g),where=' '.join(r['place'] for r in g if int(r['ring']))))
    put('tagged',reports)
def coupled(pp):
    tests=[];positives=[]
    for mode in ['index','trial']:
        found=defaultdict(list)
        for s,ll in pp.items():
            for l in ll:
                if l[0].kind!='line':continue
                U=list(units([l],mode))
                for u,v in zip(U,U[1:]):
                    if len(u)<3 or len(v)<2 or not clean(u+v):continue
                    a,b=word(u),word(v)
                    if a[0] not in heads or b[0]!='G87':continue
                    front=int(len(b)>=3 and b[1]=='G3')
                    nxt=b[:1]+b[2:] if front else b
                    pair=(a[1:],nxt)
                    found[pair].append((s,a[0],front,u+v))
        for (a,b),vals in sorted(found.items()):
            if len({v[2] for v in vals})<2 or len({v[1] for v in vals})<2:continue
            for cut in ['all','unused']:
                z=[v for v in vals if cut=='all' or v[0] not in avoid]
                nums=Counter((k,f) for s,k,f,u in z)
                tests.append(dict(mode=mode,sample=cut,body=string(a),next=string(b),
                    short1=nums['G1',0],long1=nums['G1',1],short2=nums['G2',0],long2=nums['G2',1],
                    predicted=sum(1 for (s,k,i,u),(t,j,f,v) in product(z,z) if s!=t and k=='G1' and j=='G2' and i==0 and f==1),
                    contrary=sum(1 for (s,k,i,u),(t,j,f,v) in product(z,z) if s!=t and k=='G1' and j=='G2' and i==1 and f==0)))
            for s,k,i,u in vals:positives.append(dict(mode=mode,body=string(a),next=string(b),initial=k,long=i,**location(u)))
    put('coupled',tests);put('coupled-ink',positives)
def related(pp):
    near=[];scores=[]
    for mode in ['index','trial']:
        by=defaultdict(list)
        for s,ll in pp.items():
            for l in ll:
                U=list(units([l],mode))
                for i,(u,v) in enumerate(zip(U,U[1:])):
                    if not clean(u+v):continue
                    a,b=word(u),word(v)
                    if len(a) in (2,3) and a[0]=='G4' and a[-1]=='G75' and (len(a)==2 or a[1]=='G296'):
                        by[b].append((u,v))
                    if b==T and 'G4' in a:
                        near.append(dict(mode=mode,kind=l[0].kind,first=string(a),end=int(i+2==len(U)),**location(u+v)))
        for b,V in sorted(by.items()):
            scores.append(dict(mode=mode,second=string(b),without=sum(len(u)==2 for u,v in V),with_cup=sum(len(u)==3 for u,v in V),
                scans=len({u[0].scan for u,v in V}),ink=' / '.join(addr(u+v) for u,v in V)))
    put('bar',near);put('following',scores)
if __name__=='__main__':
    pp=pages()
    rates();coupled(pp);related(pp)
