"""Endings at ordinary row boundaries and transfer tests. See variants-plan.md."""
from captions import *
hold={10,89,107,175,176,179}
def endings(pp):
    inner,last=defaultdict(Counter),defaultdict(Counter)
    examples=defaultdict(list)
    for scan,ll in pp.items():
        if scan in hold:continue
        for line in ll:
            if not line or line[0].kind!='line': continue
            for u in units([line]):
                if len(u)<3 or not all(x.certain for x in u):continue
                q=seq(u)
                end=u[-1] is line[-1]
                (last if end else inner)[q[:-1]][q[-1]]+=1
                examples[q[:-1],end].append(addr(u))
    def sort(c):return sorted(k for k,v in c.items() if v==max(c.values()))
    evidence=[]; votes=[]
    for p in sorted(last):
        if not last[p]['G799']:continue
        evidence.append(dict(base=' '.join(p),ends=last[p]['G799'],available=sum(inner[p].values()),winners=' '.join(sort(inner[p])),
                             dist=' '.join(k+'='+str(n) for k,n in inner[p].most_common()),last=' / '.join(examples[p,True]),other=' / '.join(examples[p,False])))
    output('profiles',evidence)
    for t in ('all','G57','G87'):
        eligible=[p for p in last if last[p]['G799'] and (t=='all' or p[-1]==t)]
        avail=[p for p in eligible if inner[p]]
        control={p:[q for q in last if q!=p and q[-1]==p[-1] and len(q)==len(p) and not last[q]['G799'] and inner[q]] for p in avail}
        sub=[p for p in avail if control[p]]
        freqs=Counter(k for p in avail for k in sort(inner[p]))
        for k,n in freqs.most_common():
            score=sum(sum(k in sort(inner[q]) for q in control[p])/len(control[p]) for p in sub)
            votes.append(dict(tip=t,ending=k,total=len(eligible),available=len(avail),wins=n,alone=sum(sort(inner[p])==[k] for p in avail),
                              matched=len(sub),matched_wins=sum(k in sort(inner[p]) for p in sub),reference_wins=round(score,3)))
    output('votes',votes)

def contexts(pp):
    h=herbal(pp,plants())
    for k in h_context():
        yield k,[l for l in h[k] if l and l[0].kind=='line']
    for s in (179,180):yield str(s),[l for l in pp[s] if l and l[0].kind=='line' and l[0].line<=10]
    for x in rows(HERE/'formulas/stars.tsv'):
        if x['rule']=='group' and x['pooled']=='0':
            yield x['scan']+'-'+x['start'],[l for l in pp[int(x['scan'])] if l and l[0].kind=='line' and int(x['start'])<=l[0].line<=int(x['end'])]
def compare(pp):
    byid={m.ink:m for ll in pp.values() for l in ll for m in l if not m.part}
    labels={}
    for r in rows(HERE/'labels/register.tsv'):
        if r['status']!='clear' or r['tentative'] or r['open']:continue
        ids=[int(a) for a in r['ink'].split() if a.isdigit()]
        if len(ids)!=len(r['ink'].split()) or len(ids) not in (3,4,5):continue
        if not all(i in byid and byid[i].certain for i in ids):continue
        labels[r['id']]=seq([byid[i] for i in ids])
    assert labels['F177']==forms['lily'] and labels['F178']==forms['strawberry']
    keys=set(labels.values())|set(forms.values())
    data={mode:defaultdict(lambda:defaultdict(list)) for mode in ['unit','trial','bounded','row']}
    for k,ll in contexts(pp):
        for j,l in enumerate(ll):
            for i,m in enumerate(l):
                for size in (3,4,5,6,7):
                    if i+size>len(l):break
                    mm=l[i:i+size]; z=mm[-1]
                    if not all(x.certain for x in mm):break
                    q=seq(mm)
                    if q not in keys: continue
                    oc=(j,i,i+size,addr(mm))
                    data['row'][q][k].append(oc)
                    if m.before and z.after:
                        data['bounded'][q][k].append(oc)
                        if m.word==z.word:data['unit'][q][k].append(oc)
                    if (not i or l[i-1].trial!='none') and (i+size==len(l) or z.trial!='none') and all(x.trial=='none' for x in mm[:-1]):
                        data['trial'][q][k].append(oc)
    controls=[];alternative=[]
    for mode,c in data.items():
        def count(a,b):
            return {k:[(x[-1],y[-1]) for x,y in product(c[a][k],c[b][k]) if x[0]<y[0] or x[0]==y[0] and x[2]<=y[1]] for k in sorted(c[a].keys()&c[b].keys())}
        def matches(a,b):return {k:v for k,v in count(a,b).items() if v}
        def n(a):return sum(map(len,c[a].values()))
        for one,two in [('lily','strawberry'),('lily_pref','strawberry'),('strawberry','plantain'),('strawberry','plantain_short')]:
            for x,y in [(one,two),(two,one)]:
                a,b=forms[x],forms[y]
                chosen=matches(a,b)
                for matched in [0,1]:
                    ref={q:[u for u in set(labels.values()) if len(u)==len(q) and u not in {a,b} and
                                 (not matched or n(u)<=2*n(q) and n(q)<=2*n(u))] for q in (a,b)}
                    null=[len(matches(u,v)) for u,v in product(ref[a],ref[b]) if u!=v]
                    controls.append(dict(mode=mode,first=x,second=y,matched=matched,n1=n(a),n2=n(b),pages=len(chosen),
                                         pairs=len(null),ge=sum(i>=len(chosen) for i in null),any=sum(bool(i) for i in null),
                                         expected=round(sum(null)/len(null),3) if null else '',hits=' '.join(chosen)))
                    if matched:continue
                    for k,v in chosen.items():
                        for s,e in v:alternative.append(dict(mode=mode,first=x,second=y,page=k,start=s,end=e))
    output('chance',controls)
    output('other-orders',alternative)
if __name__=='__main__':
    pp=pages()
    endings(pp)
    compare(pp)
