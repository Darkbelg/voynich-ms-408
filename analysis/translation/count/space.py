from diagram import *

def search(pp):
    q=('G87','G64','G75')
    proposals={'birth1':'G87 G3 G296','birth2':'G87 G3 G296 G87','birth3':'G87 G3 G87',
        'bath1':'G75 G3 G87','bath2':'G87 G64'}
    tokens={tuple(v.split()):k for k,v in proposals.items()}
    ends=defaultdict(set)
    for r in rows(ROOT/'analysis/reading-book/layout/anchors.tsv'):
        if r['kind']=='line' and r['decision']=='end':ends[int(r['scan'])].add(int(r['row']))
    data=[];extensions=[];totals=[];contexts=[]
    for mode in ('index','trial'):
        for s,ll in pp.items():
            entry=1;words=[];sites=[]
            def resolve():
                nonlocal words,sites
                for m,prev in sites:
                    candidates=defaultdict(list)
                    for w in words:
                        if seq(w) in tokens and all(t.certain for t in w) and w!=m and w!=prev:
                            candidates[tokens[seq(w)]].append(str(w[0].ink))
                    birth=any(k.startswith('birth') for k in candidates)
                    bath=any(k.startswith('bath') for k in candidates)
                    contexts.append(dict(mode=mode,scan=s,first=entry,last=words[-1][-1].line,
                        positions=len(words),ink=addr(m),before=' '.join(seq(prev)),both=int(birth and bath),
                        **{k:' '.join(candidates[k]) for k in proposals}))
                words=[];sites=[]
            for l in ll:
                if not l or l[0].kind!='line':continue
                if words and words[-1][-1].line in ends[s]:
                    resolve();entry=l[0].line
                if not words:entry=l[0].line
                z=list(units([l],mode))
                heads={id(w[0]):j for j,w in enumerate(z)}
                ends_here={id(w[-1]):j for j,w in enumerate(z)}
                words.extend(z)
                for i in range(len(l)-2):
                    m=l[i:i+3]
                    if seq(m)!=q or not all(a.certain for a in m):continue
                    j=heads.get(id(m[0]))
                    whole=j is not None and j==ends_here.get(id(m[-1]))
                    prev=z[j-1] if whole and j else []
                    if whole:sites.append((m,prev))
                    earlier=l[max(0,i-3):i]
                    data.append(dict(mode=mode,scan=s,row=m[0].line,ink=addr(m),box=boxes(m),before=addr(earlier),
                        preceding=' '.join(seq(earlier)),following=' '.join(seq(l[i+3:i+6])),
                        prev_run=' '.join(seq(prev)),whole=int(whole),final=int(i+3==len(l)),
                        g13=int(i>0 and l[i-1].base=='G13' and l[i-1].certain),
                        exact=int(i>0 and l[i-1].strict=='G13.2' and l[i-1].certain)))
            resolve()
    out('space-sites',data)
    out('space-contexts',contexts)
    for mode in ('index','trial'):
        for k in ('any','whole','g13','exact','joined'):
            z=[r for r in data if r['mode']==mode and (k=='any' or (r['whole'] and r['exact'] if k=='joined' else r[k]))]
            totals.append(dict(mode=mode,test=k,sites=len(z),scans=len({r['scan'] for r in z}),final=sum(r['final'] for r in z),
                H072=sum(r['scan']==74 for r in z),H132=sum(r['scan']==172 for r in z),
                two_slants=sum(r['exact'] for r in z)))
    out('space',totals)
def repeats(pp):
    pair=('G64','G13.2')
    suffix=('G87','G64','G75')
    tests=[]
    for s,ll in pp.items():
        for l in ll:
            if not l or l[0].kind!='line':continue
            for i,m in enumerate(l):
                if m.base!='G64':continue
                j=i
                while seq(l[j:j+2])==pair and all(a.certain and a.seg==m.seg for a in l[j:j+2]):j+=2
                if j==i:continue
                z=l[i:j];near=l[j:j+3]
                clear=all(a.certain and a.seg==m.seg for a in near)
                tests.append(dict(scan=s,row=m.line,seg=m.seg,n=(j-i)//2,
                    earlier=int(i>=2 and seq(l[i-2:i])==pair and all(a.certain and a.seg==m.seg for a in l[i-2:i])),
                    ink=addr(z),box=boxes(z),then=addr(near),following=' '.join(seq(near)),
                    eligible=int(len(near)==3 and clear),match=int(seq(near)==suffix and clear),
                    gaps=' '.join(str(b.box[0]-a.box[2]) for a,b in zip(z,z[1:]+near[:1]))))
    out('space-repeats',tests)
if __name__=='__main__':
    pp=pages()
    search(pp)
    repeats(pp)
