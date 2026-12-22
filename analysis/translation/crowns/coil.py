"""Follow the two comparison labels and the two historical leads."""
from change import *
from double import A,B,C
terms={'upper':('G2',)+B, 'triangle':('G1',)+B,
       'lower':('G2','G87','G4','G75'),'extra':('G2','G87','G4','G296','G75'),
       'blue':('G1','G87','G3','G2','G296','G75'),'blue2':('G2','G87','G3','G2','G296','G75'),
       'short':('G1','G87','G3','G87','G54'),'short2':('G2','G87','G3','G87','G54')}
def locate(ll,keys,mode):
    for l in ll:
        if mode=='line':
            for n in sorted(set(map(len,keys))):
                for i in range(len(l)-n+1):
                    t=l[i:i+n]
                    if word(t) in keys:yield t,'',''
        else:
            U=list(units([l],mode))
            for i,t in enumerate(U):
                if word(t) in keys:yield t,side(U,i-1),side(U,i+1)
def chapters(pp):
    return {f"{x['scan']}-{x['start']}":[l for l in pp[int(x['scan'])] if
        l and l[0].kind=='line' and int(x['start'])<=l[0].line<=int(x['end'])]
          for x in rows(HERE/'formulas/stars.tsv') if x['rule']=='group' and x['pooled']=='0'}
def shelves(pp):
    omit={int(w) for r in rows(HERE/"labels/queries.tsv") for w in r["words"].split()}|{int(r["run"]) for r in rows(HERE/"vessels/inscriptions.tsv") if r["run"]}
    return {'V%02d'%int(r['vessel']):select(pp[int(r['scan'])],lambda m:m.word not in omit and m.kind=='line' and int(r['first'])<=m.line<=int(r['last']))
        for r in rows(HERE/'paired_labels/mapping.tsv') if int(r['first'])}
def contexts(pp):
    h,t,bands,L=data()
    return h|shelves(pp)|{'178/2':t['F165'],'178/2a':select(t['F165'],lambda m:10<=m.seg<=15),
        '178/2b':select(t['F165'],lambda m:16<=m.seg<=19)}|chapters(pp)
def collect(pp):
    texts=contexts(pp)
    assert all(10<=m.seg<=19 for l in texts['178/2'] for m in l if m.kind=='line')
    reg={v:k for k,v in terms.items()}
    for key in ['F082','F090']:
        r=next(r for r in rows(HERE/'labels/register.tsv') if r['id']==key)
        reg[word([m for l in pp[175] for m in l if str(m.word)==r['words']])]=key
    summary=[];matches=[]
    for mode in ['index','trial','line']:
        for k,ll in texts.items():
            n=Counter()
            for u,a,b in locate(ll,reg,mode):
                name=reg[word(u)]
                if clean(u):n[name]+=1
                matches.append(dict(mode=mode,name=name,left=a,right=b,**coord(k,u,'tips')))
            summary.append(dict(place=k,mode=mode,**{v:n[v] for v in reg.values()}))
    put('chapters',summary);put('examples',matches)
def captions(pp):
    v=shelves(pp)
    vessels={r['id']:r['vessels'].split() for r in rows(HERE/'drawings.tsv')}
    labels={r['label_id']:[int(w) for w in r['words'].split()] for r in rows(HERE/'labels/queries.tsv')}
    pool=defaultdict(list)
    for s,ll in pp.items():
        for l in ll:
            for m in l:pool[m.word].append(m)
    labels={k:sum([pool[w] for w in ws],[]) for k,ws in labels.items()}
    allr=[]
    for r in rows(HERE/'labels/register.tsv'):
        if not r['label_id']:continue
        for k in vessels[r['id']]:
            if k not in v:continue
            for role,key in [('mapped',r['label_id'])]+[('other',n) for n in r['alternatives'].split()]:
                if key not in labels:raise ValueError((r['id'],key))
                t=labels[key]
                if not t:continue
                for mode in ['index','trial','line']:
                    def marks(h):
                        return ' / '.join(addr(u) for u,_,_ in locate(v.get(h,[]),[word(t)],mode) if clean(u))
                    before='V%02d'%(int(k[1:])-1)
                    allr.append(dict(figure=r['id'],assigned=k,role=role,caption=key,length=len(t),certain=int(clean(t)),mode=mode,match=marks(k),
                        previous=marks(before) if before in v and v[before][0][0].scan==t[0].scan else '',**coord(r['folio'],t,'tips')))
    put('captions',allr)
def swaps(pp):
    tests=[];neighbours=[]
    for mode in ['index','trial']:
        by=defaultdict(list)
        for k,ll in chapters(pp).items():
            for l in ll:
                U=list(units([l],mode))
                for i,u in enumerate(U):
                    if len(u)<3 or not clean(u):continue
                    a=word(U[i-1]) if i and clean(U[i-1]) else ()
                    b=word(U[i+1]) if i+1<len(U) and clean(U[i+1]) else ()
                    by[word(u)].append((k,u,a,b))
        def swapped():
            for x in sorted(by):
                for i,c in enumerate(x):
                    if c!='G3':continue
                    y=x[:i]+('G4',)+x[i+1:]
                    if y in by:yield x,y
            yield terms['upper'],terms['extra']
        for x,y in swapped():
            R=by[x];S=by[y]
            shared={a[0] for a in R}&{b[0] for b in S}
            near=set()
            for a,b in product(R,S):
                if a[1][0].scan==b[1][0].scan:continue
                for j in [2,3]:
                    if not a[j] or a[j]!=b[j]:continue
                    near.add((j,a[j]))
                    neighbours.append(dict(mode=mode,first=string(x),other=string(y),one=a[0],two=b[0],left_or_right='left' if j==2 else 'right',
                        common=string(a[j]),ink_first=addr(a[1]),ink_other=addr(b[1])))
            tests.append(dict(mode=mode,first=string(x),other=string(y),n1=len(R),n2=len(S),together=len(shared),near=len(near),
                where=' '.join(sorted(shared)),neighbours=' / '.join(string(q) for j,q in sorted(near))))
    put('swaps',tests);put('common',neighbours)
if __name__=='__main__':
    pp=pages()
    collect(pp);captions(pp);swaps(pp)
