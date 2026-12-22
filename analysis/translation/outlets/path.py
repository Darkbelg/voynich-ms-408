"""Test the two named endpoints and the insertion of a substance independently."""
import sys
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import *
D=HERE/'outlets'
def put(n,t,cols=None): save(D/(n+'.tsv'),t,cols)
def string(seq):return ' '.join(seq)
def ok(u):return all(m.certain for m in u)
def code(u,style='tips'):
    if style=='expanded':
        return tuple(v or g for m in u for g,v,*_ in (m.components or [[m.base,m.strict]]))
    return tuple(('G3' if style=='tips' and m.base=='G3' else m.strict) for m in u)
def loc(g):
    return dict(scan=g[0].scan,row=g[0].line,kind=g[0].kind,ink=addr(g),box=boxes(g),
                actual=string(code(g,'strict')),expanded=string(code(g,'expanded')),
                words=' '.join(map(str,dict.fromkeys(m.word for m in g))),tentative=addr([m for m in g if not m.certain]))
def caption_list(pp):
    # Reuse physical placements, never borrow old sign assignments. Exclude these from prose.
    old={int(r['run']):r for r in rows(HERE.parent/'grounding/results/captions.tsv') if r['kind']=='figures'}
    body=defaultdict(list);out=[]
    for s in range(135,155):
        for l in pp[s]:
            for u in units([l]):
                if u[0].word in old or l[0].kind=='label':
                    r=old.get(u[0].word,{})
                    body[s].append(u)
                    out.append(dict(run=u[0].word,earlier=r.get('ink',''),object1=r.get('a',''),object2=r.get('b',''),same_run=int(addr(u)==r.get('ink')),**loc(u)))
    assert not old.keys()-{r['run'] for r in out}
    put('captions',out)
    return body
A=('G1','G87','G3','G13.1')
F=('G5','G296','G87','G54')
G=('G2',)+F[1:]
B=('G1','G87','G3','G296','G296','G64','G75')
C=B[:3]+('G2',)+B[-2:]
E=B[:3]+B[4:]
def middle(j,x):
    if j==0:return 'none'
    if x==F:return 'F053'
    if x==G:return 'bare'
    if x[:1] in [('G5',),('G2',)] and x[1:2]==('G296',):return 'changed ending'
    if x[:1] in [('G5',),('G2',)] and x[-2:]==F[-2:]:return 'changed cups'
    return 'other'
def eligible(l,ids):return l and l[0].kind=='line' and not any(m.word in ids for m in l)
def route(pp,cp):
    ids={m.word for vv in cp.values() for g in vv for m in g}
    matches=[];ranks=[];whole=[]
    for mode,style in product(['index','trial'],['strict','tips']):
        words=defaultdict(lambda:defaultdict(list))
        for s,groups in cp.items():
            for u in groups:
                if not ok(u) or u[0].base!='G87' or len(u)<3:continue
                words[s][code(u,style)].append(str(u[0].word))
        db=defaultdict(list)
        for t in range(135,155):
            for l in pp[t]:
                if not eligible(l,ids):continue
                U=list(units([l],mode))
                z=[code(u,style) if ok(u) else () for u in U]
                for i,x in enumerate(z):
                    if x[:2]!=('G1','G87') or len(x)<4:continue
                    for j in [0,1]:
                        k=i+j+1
                        if k>=len(z) or z[k][:2]!=('G1','G87') or len(z[k])<4:continue
                        if j and not z[i+1]:continue
                        a=x[1:];b=z[k][1:]
                        if a==b:continue
                        y=code(U[i+1]) if j else ()
                        label=middle(j,y)
                        item=dict(mode=mode,style=style,centre=label,first=string(a),second=string(b),middle=string(y),**loc(sum(U[i:k+1],[])))
                        db[t].append((a,b,item))
                        whole.append(item)
        for series,excluded in [('all',set()),('no150',{150}),('outside',{140,143,146,150})]:
            S=[s for s in range(135,155) if s not in excluded]
            for offset in range(len(S)):
                n=Counter()
                for ix,s in enumerate(S):
                    t=S[(ix+offset)%len(S)]
                    w=words[s]
                    for a,b,r in db[t]:
                        if a not in w or b not in w:continue
                        matches.append(dict(series=series,offset=offset,source=s,left=' '.join(w[a]),right=' '.join(w[b]),**r))
                        n[r['centre']]+=1
                        if r['centre']!='none':n['one']+=1
                ranks.append(dict(mode=mode,style=style,series=series,offset=offset,**{v:n[v] for v in ['F053','bare','changed ending','changed cups','other','none','one']}))
    put('route',matches);put('route-all',whole);put('shifts',ranks)
def substances(pp,cp):
    ids={m.word for vv in cp.values() for g in vv for m in g}
    hits=[];tag=[];labels=defaultdict(list)
    for r in rows(HERE/'crowns/captions.tsv'):
        if r['mode']!='index' or r['certain']!='1' or int(r['length'])<4:continue
        for style in ('strict','tips'):
            labels[style,tuple(r['actual' if style=='strict' else 'code'].split())].append(r)
    for mode in ('index','trial'):
        for s,ll in pp.items():
            for l in ll:
                if not eligible(l,ids):continue
                U=list(units([l],mode)); z=[code(u) if ok(u) else () for u in U]
                for i,x in enumerate(z):
                    for j in (0,1,2):
                        k=i+j+1
                        if k>=len(z) or not all(z[i:k+1]):continue
                        y=z[k]
                        for direction,a,b in [('forward',x,y),('backward',y,x)]:
                            if a[:3]!=A[:3] or len(a)!=4 or not a[-1].startswith('G13.'):continue
                            f={B:'open pair',C:'bridge',E:'one cup',A:'one slant'}.get(b)
                            if not f or (x==y and direction=='backward'):continue
                            inner=sum(U[i+1:k],[])
                            def named(style):
                                return ' '.join(sorted(set(r['figure'] for r in labels[style,code(inner,style)] if int(r['scan'])!=s))) if j==1 else ''
                            positions=sum(U[i:k+1],[])
                            hits.append(dict(mode=mode,direction=direction,slants=a[-1],ending=f,gap=j,inner=string(code(inner)),inscription=named('tips'),strict=named('strict'),
                                tips=' '.join(m.strict for m in positions if m.base=='G3'),**loc(positions)))
    put('substances',hits)
if __name__=='__main__':
    pp=pages()
    cp=caption_list(pp)
    route(pp,cp)
    substances(pp,cp)
