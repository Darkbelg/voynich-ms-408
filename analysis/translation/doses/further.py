"""Exploratory follow-up. Read further.md before using the counts."""
from test import (Counter,defaultdict,save,source_titles,source_row,eligible,brief,span,
                  pages,pgs,other,herbs,count_series,spells,tokens,TARGET,ix,reversals)

A=('G64','G57','G8','G8','G9')
Bs=[('G63',),('G5','G87','G54')]
def edit(a,b):
    if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))<=1
    if len(a)<len(b):a,b=b,a
    return len(a)==len(b)+1 and any(a[:i]+a[i+1:]==b for i in range(len(a)))
def idxs(t,inds):return ' / '.join(span(t[i][1]) for i in inds)
def bboxes(ms):return ' / '.join(' '.join(map(str,m.box)) for m in ms)
def candidate_checks():
    totals=[source_titles+['division','length','A','B1','B2','AA_B1','AA_B2','B1_AA','B2_AA','A_A_adjacent','early_control','close_length','A_one_slant','A_three_slants']]
    checks=[['scan','division','reversal_tolerance','A_tolerance','quantity','result','example']]
    occurrences=[source_titles+['slants','ink','aliases','codes','boxes','indexed_complete','trial_complete','tentative','row_change']]
    for n,ms in pages.items():
        if not ms:continue
        for i,m in enumerate(ms):
            if m.code!='G64' or i+2>=len(ms) or ms[i+1].code!='G57': continue
            j=i+2
            while j<len(ms) and ms[j].code=='G8':j+=1
            if j<len(ms) and ms[j].code=='G9':
                g=ms[i:j+1]
                def complete(kind):
                    return int((not i or getattr(ms[i-1],kind)!=getattr(m,kind)) and
                               (j+1==len(ms) or getattr(ms[j+1],kind)!=getattr(m,kind)) and
                               getattr(m,kind)==getattr(ms[j],kind))
                occurrences.append(source_row(n)+[j-i-2,span(g),' / '.join(' '.join(map(str,x.aliases)) or '-' for x in g),brief(g),
                    bboxes(g),complete('run'),complete('trial'),int(any(x.tentative for x in g)),int(m.line!=ms[j].line)])
        for kind in ('run','trial'):
            ts=tokens(ms,kind,'parts','separate')
            vs=[v if eligible((v,g)) else None for v,g in ts]
            aa=[(i,j) for i,a in enumerate(vs) if a==A for j in range(i+1,min(len(vs),i+9)) if vs[j]==A]
            totals.append(source_row(n)+[kind,len(vs),vs.count(A),*[vs.count(b) for b in Bs],
                *[sum(vs[j+1:i+33].count(b) for i,j in aa) for b in Bs],
                *[sum(vs[max(0,j-32):i].count(b) for i,j in aa) for b in Bs],
                sum(j-i==1 for i,j in aa),int(n in other),int(n in other and abs(ms[-1].run+1-58)<=12),
                vs.count(('G64','G57','G8','G9')),vs.count(('G64','G57','G8','G8','G8','G9'))])
            if n not in TARGET[:2]:continue
            for b in Bs:
                for near in (False,True):
                    for aa_edit in (False,True):
                        # number + root ... cue ... leaf ... number + leaf ... cue ... root
                        hits=[]
                        for i,x in enumerate(vs):
                            if not x or (x!=A and not(aa_edit and edit(A,x))):continue
                            for h in range(i+1,min(i+4,len(vs))):
                                if vs[h] is None:continue
                                for j in range(h+2,min(h+6,len(vs))):
                                    if not vs[j] or vs[h]==vs[j] or vs[h] in (A,b) or vs[j] in (A,b):continue
                                    for k in range(j+2,min(j+22,len(vs))):
                                        if b not in vs[max(k-3,j+1):k] or not vs[k]:continue
                                        e=int(vs[k]!=vs[j])
                                        if e and not(near and edit(vs[k],vs[j])): continue
                                        for l in range(k+2,min(k+6,len(vs))):
                                            if not vs[l] or vs[l]==vs[k]:continue
                                            if vs[l]!=vs[h] and not(near and not e and edit(vs[l],vs[h])):continue
                                            hits.append([i,h,j,k,l])
                        checks.append([n,kind,int(near),int(aa_edit),' '.join(b),len(hits),idxs(ts,hits[0]) if hits else ''])
    save('candidates.tsv',totals)
    save('alignment.tsv',checks)
    save('slant_family.tsv',occurrences)

def sequences():
    results=[source_titles+['family','pattern','ink','codes','boxes']]
    triples=[source_titles+['division','repeat','indices','ink','boxes']]
    units=[source_titles+['mode','unit','pattern','ink','boxes']]
    for n,ms in pages.items():
        ev=defaultdict(list)
        for f,v,g in count_series(ms):ev[f].append((v,g))
        for f,S in ev.items():
            for i,_ in enumerate(S):
                for pat in ('112233','332211','2233','4232221112','423222'):
                    chunk=S[i:i+len(pat)]
                    if [v for v,g in chunk]!=list(map(int,pat)):continue
                    if pat.startswith('4'):
                        if any(h[0].run-g[0].run>8 for (_,g),(_,h) in zip(chunk,chunk[1:])): continue
                    elif chunk[-1][1][0].run-chunk[0][1][0].run>20:continue
                    p=[x for _,g in chunk for x in g]
                    results.append(source_row(n)+[f,pat,span(p),brief(p),bboxes(p)])
        for kind in ('run','trial'):
            t=tokens(ms,kind,'parts','separate')
            v=[k if eligible((k,g)) else None for k,g in t]
            for i in range(len(v)-7):
                if None in v[i:i+2]:continue
                for j in range(i+3,min(i+6,len(v)-4)):
                    if v[i:i+2]!=v[j:j+2]:continue
                    for k in range(j+3,min(j+6,len(v)-1)):
                        if v[k:k+2]==v[i:i+2] and None not in v[i:k+2] and v[i+2:j]!=v[j+2:k]:
                            triples.append(source_row(n)+[kind,' / '.join(' '.join(w) for w in v[i:i+2]),f'{i+1} {j+1} {k+1}',
                                idxs(t,[i,i+1,j,j+1,k,k+1]),bboxes(t[i][1]+t[i+1][1]+t[j][1]+t[j+1][1]+t[k][1]+t[k+1][1])])
            for i in range(len(v)-5):
                if None not in v[i:i+6] and v[i]==v[i+3] and v[i+1]==v[i+2] and v[i+4]==v[i+5] and len(set(v[i:i+6]))==3:
                    p=[x for _,g in t[i:i+6] for x in g]
                    results.append(source_row(n)+[kind,'if22if33',span(p),brief(p),bboxes(p)])
        for mode in ('run','trial','position'):
            # Every occurrence of a potential unit, with its immediately following amount.
            t=tokens(ms,mode,'parts','separate') if mode!='position' else [((m.variant or m.code,),[m]) for m in ms]
            by=defaultdict(list)
            for i,(u,g) in enumerate(t[:-1]):
                by[u].append(i)
            for u,inds in by.items():
                if '?' in u:continue
                for ii in range(len(inds)-5):
                    a=inds[ii:ii+10]
                    if any(t[j][1][0].run-t[i][1][0].run>8 or i+1==j for i,j in zip(a[:5],a[1:6])):continue
                    if not all(eligible(t[i]) and eligible(t[i+1]) for i in a[:6]):continue
                    values=[t[i+1][0] for i in a]
                    if len(set(values[:3]))!=3 or not (values[1]==values[3]==values[4]==values[5]):continue
                    full=(len(values)==10 and values[6]==values[7]==values[8] and values[9]==values[1] and
                        values[6] not in values[:3] and all(eligible(t[i]) and eligible(t[i+1]) for i in a[6:]) and
                        all(t[j][1][0].run-t[i][1][0].run<=8 and i+1<j for i,j in zip(a[5:],a[6:])))
                    picks=[j for i in a[:10 if full else 6] for j in (i,i+1)]
                    units.append(source_row(n)+[mode,' '.join(u),'4232221112' if full else '423222',idxs(t,picks),bboxes([x for j in picks for x in t[j][1]])])
    save('progressions.tsv',results)
    save('fractions.tsv',triples)
    save('unit.tsv',units)
candidate_checks()
sequences()
