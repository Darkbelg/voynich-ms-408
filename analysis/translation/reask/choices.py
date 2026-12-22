"""Assess the proposed middle word without requiring a gloss for its neighbours."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tally'))
from compare import *
from corpus import VIS
D=HERE/'reask'
mid=('G64','G75')
def store(name,data,keys=None):
    save(D/(name+'.tsv'),data,keys)
def captions(pp,mode):
    by={addr(u):u for ll in pp.values() for u in units(ll,mode)}
    lab=defaultdict(set)
    for r in rows(HERE/'crowns/captions.tsv'):
        if r['role']!='mapped' or r['mode']!=mode or r['certain']!='1':continue
        u=by.get(r['ink'])
        if u and len(u)>=3 and ok(u):
            lab[code(u)].add(r['figure'])
    return lab
def count(q):
    return int(q[-1][4]) if q and q[-1].startswith('G13.') else None
def progress(a,b):
    if count(a) is None or count(b) is None or a[:-1]!=b[:-1]:return ''
    return str(count(a))+str(count(b))
def locations(w):
    return dict(lines=' '.join(str(u[0].line) for u in w),**loc(sum(w,[])))
def test(pp):
    entry=intervals()
    gap={int(r['word']):(r['before'],r['after']) for r in rows(VIS/'words.tsv')}
    findings=[]; controls=[]; structures=[]; comparisons=[]
    for mode in ('index','trial'):
        names=captions(pp,mode)
        def label(q,plus=False):
            return names.get(q,set()) | (names.get(q[1:],set()) if plus and q[:1]==('G1',) else set())
        freq=Counter(qi for s,w,q in groups(pp,mode) if not 135<=s<=154 for qi in q if len(qi)==2)
        keys=sorted(freq,key=lambda k:(abs(freq[k]-freq[mid]),k))[:11]
        by=defaultdict(Counter)
        for s,w,q in groups(pp,mode):
            bath=135<=s<=154
            def span(i,j):
                return 0<=i<=j<len(q) and all(q[i:j+1]) and (s<183 or w[i][0].line==w[j][0].line or (
                   (s,w[i][0].line) in entry and entry[s,w[i][0].line]==entry.get((s,w[j][0].line))))
            for i,k in enumerate(q):
                if not span(i-1,i+1):continue
                a,b=q[i-1],q[i+1]
                seq=progress(a,b)
                run=w[i-1:i+2]
                line=len({u[0].line for u in run})==1
                if seq and (a[:-1]==('G64',) or k==mid or (span(i-1,i+3) and q[i+2]==k and progress(b,q[i+3]))):
                    tail=progress(b,q[i+3]) if span(i-1,i+3) and q[i+2]==k else ''
                    structures.append(dict(mode=mode,bath=int(bath),base=string(a[:-1]),middle=string(k),
                       step=seq,third=tail[-1:],single_line=int(line),**locations(w[i-1:i+4] if tail else run)))
                if k not in keys:continue
                valid=span(i-1,i+3) and q[i+2]==k and k not in (a,b,q[i+3]) and len({a,b,q[i+3]})==3
                two=a!=b and a!=k and b!=k
                both=two and bool(label(a) and label(b))
                allow=two and bool(label(a,True) and label(b,True))
                three=valid and both and bool(label(q[i+3]))
                changed=bool(seq) and seq[0]!=seq[1]
                other=changed and a[:-1]!=('G64',)
                firm=all(t in ('start','end','clear') for t in gap[w[i][0].word]) if mode=='index' else -1
                samples=dict(eligible=1,alternatives=int(two),different_count=int(changed),outside_base=int(other),
                             caption_pair=int(both),prefix_pair=int(allow),list3=int(valid),caption_list=int(three))
                for rule in ('line','across'):
                    if rule=='line' and not line:continue
                    record=samples.copy()
                    if valid and rule=='line' and w[i+3][0].line!=w[i][0].line:record['list3']=record['caption_list']=0
                    by[bath,k,rule].update(record)
                if k==mid:
                    findings.append(dict(mode=mode,bath=int(bath),line=int(line),firm=firm,step=seq,**samples,
                        first_label=string(sorted(label(a,True))),second_label=string(sorted(label(b,True))),
                        **locations(w[i-1:i+4] if valid else run)))
                if three or both or changed:
                    comparisons.append(dict(mode=mode,bath=int(bath),middle=string(k),step=seq,**samples,
                        left=string(sorted(label(a))),right=string(sorted(label(b))),
                        third=string(sorted(label(q[i+3]))) if valid else '',
                        **locations(w[i-1:i+4] if valid else run)))
        for (bath,k,rule),rec in sorted(by.items()):
            if bath and k!=mid:continue
            controls.append(dict(mode=mode,bath=int(bath),middle=string(k),rule=rule,unique_labels=len(names),
                frequency=freq[k] if not bath else '',**rec))
    store('neighbours',findings);store('alternatives',controls);store('steps',structures)
    store('comparison-ink',comparisons)

def edge(pp):
    entry=intervals()
    unbroken=[];ends=[];strings=[];drinks=[]
    for mode in ('index','trial'):
        for s,w,q in groups(pp,mode):
            for i,k in enumerate(q):
                if k==mid:
                    at=entry.get((s,w[i][0].line))
                    ends.append(dict(mode=mode,bath=int(135<=s<=154),single=0,
                      row_end=int(w[i][-1].ink==next(l[-1].ink for l in pp[s] if l[0].line==w[i][0].line and w[i][0] in l)),
                      entry=at or '',last=int(i+1==len(w) or bool(at and at!=entry.get((s,w[i+1][0].line)))),**loc(w[i])))
                if i+2>=len(w) or progress(k,q[i+2])!='12' or not q[i+1]:continue
                sep=q[i+1]
                early=[n for n in range(max(1,i-45),i-1) if q[n]==sep and q[n-1] and q[n+1]]
                repeats=[n for n in early if n+2 in early and len({q[n-1],q[n+1],q[n+3]})==3 and sep not in (q[n-1],q[n+1],q[n+3])]
                possible=[];strong=[]
                for b in range(max(2,i-8),i-2):
                    for a in range(max(0,i-60),b-1):
                        t=0
                        while b+t<i and a+t<b and q[b+t] and q[a+t]==q[b+t]:t+=1
                        if t<2 or b+t>=i or a+t>=b or not q[a+t] or not q[b+t] or q[a+t]==q[b+t]:continue
                        if sum(map(len,q[b:b+t]))<6:continue
                        item=(w[a][0].ink,w[b][0].ink,t)
                        possible.append(item)
                        if any(a+t<=n-1 and n+3<b for n in repeats):strong.append(item)
                drinks.append(dict(mode=mode,bath=int(135<=s<=154),base=string(k[:-1]),middle=string(sep),
                    earlier=len(early),lists=len(repeats),introductions=len(possible),strong=len(strong),choices=str(possible),
                    **locations(w[i:i+3])))
        for s,ll in pp.items():
            for l in ll:
                if l[0].kind=='label' and code(l)==mid and ok(l):
                    ends.append(dict(mode=mode,bath=int(135<=s<=154),single=1,row_end=1,entry='',last=0,**loc(l)))
    for s,ll in pp.items():
        for l in ll:
            if l[0].kind!='line':continue
            q=code(l)
            for i in range(len(l)-1):
                if q[i:i+2]!=mid:continue
                for n in range(1,min(11,i,len(l)-i-2)+1):
                    a,b=q[i-n:i],q[i+2:i+2+n]
                    step=progress(a,b)
                    if step and ok(l[i-n:i+2+n]):
                        j=i+2+n
                        ext=progress(b,q[j+2:j+2+n]) if q[j:j+2]==mid and ok(l[j:j+2+n]) else ''
                        unbroken.append(dict(bath=int(135<=s<=154),width=n,base=string(a[:-1]),step=step,third=ext[-1:],
                            whole=int(l[i-n].before and l[i-1].after and l[i+1].after and l[i+2+n-1].after),
                            **loc(l[i-n:j])))
    store('edges',ends);store('unbroken',unbroken);store('drinks',drinks)
if __name__=='__main__':
    pp=pages()
    test(pp);edge(pp)
