"""Reproduce the two component tests with current, unmodified book decisions."""
import sys, csv, gzip, io, json, hashlib, subprocess
from collections import Counter, defaultdict
from pathlib import Path
from math import comb
from itertools import combinations, product
D=Path(__file__).resolve().parent
A=D.parents[1]
sys.path.insert(0,str(A/'shelf-study'))
sys.dont_write_bytecode=True
from corpus import load, ok, read, table, slug, bbox, herbs
BASE=A/'dictionary/10-review/visual/symbols/current'
X=('G87','G3','G296','G296','G87','G63')
Y=('G57','G8','G8','G9')
queries={'six':X,'four':Y,'six+four':X+Y,'four+six':Y+X}
assert hashlib.sha256((D/'predictions.md').read_bytes()).hexdigest()==(D/'frozen.sha256').read_text().split()[0]
scans={int(w['order']):w for w in read(A.parent/'index.csv',',')}
locs={int(r['ink']):r for r in read(BASE/'locations.tsv') if r['code']=='G13'}
places={int(z['first']):z for z in read(A/'shelf-study/results/placements.tsv')}
classes={z['id']:z['class'] for z in read(A/'shelf-study/classes.tsv')}
rows=load(True)
assert next(r for r in rows if r.first==181119001).strict==X+Y
def mark(m):
    return str(m[0])+('.'+str(m[3]) if m[3] else '')+('~'+','.join(map(str,m[6])) if len(m)>6 else '')+('?' if m[4] else '')
def info(r,i,j):
    p=places.get(r.first,{})
    idx=scans[r.s]
    ms=r.m[i:j]
    div=lambda ranges: ('|' if any(a==i for a,b in ranges) else '+')+','.join(str(a-i) for a,b in sorted(ranges) if i<a<j)+('|' if any(b==j for a,b in ranges) else '+')
    g13=[f"{a}.{locs[a]['slants']}" for a in dict.fromkeys(m[0] for m in ms if m[0] in locs)]
    return dict(scan=r.s,folio=idx['yale_label'],section=r.d,kind=r.k,row=r.n,offset=i,
        ink=' '.join(map(mark,ms)),box=','.join(map(str,bbox(ms))),actual=slug(r.strict[i:j]),tentative=int(any(m[4] for m in ms)),
        indexed=r.groups.get((i,j),''),trial=int((i,j) in r.trial),indexed_cuts=div(r.groups),trial_cuts=div(r.trial),
        G13=' '.join(g13),preceding=slug(r.strict[max(0,i-8):i]),following=slug(r.strict[j:j+8]),
        assigned=p.get('assigned',''),object=p.get('object',''),alt=p.get('alt',''),depiction=classes.get(p.get('object'),''),
        reading=f'../../reading-book/index.html#{r.s}/{ms[0][0]}/{ms[0][3]}',local='../../../'+idx['file'],yale=idx['yale_original_url'])
def compressed(name,items):
    with open(D/name,'wb') as f, gzip.GzipFile(fileobj=f,mode='wb',mtime=0) as g, io.TextIOWrapper(g,encoding='utf-8') as fp:
        w=csv.DictWriter(fp,fieldnames=items[0],delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(items)
def occurrences():
    alphabet={m[1] for r in rows for m in r.m}
    find=defaultdict(lambda:defaultdict(list))
    for k,t in queries.items():
        find[len(t)][t].append((k,'exact'))
        for i in range(len(t)):
            find[len(t)-1][t[:i]+t[i+1:]].append((k,f'omit{i+1}'))
            for v in alphabet-{t[i]}:
                find[len(t)][t[:i]+(v,)+t[i+1:]].append((k,f'change{i+1}'))
        for i in range(len(t)+1):
            for v in alphabet:
                find[len(t)+1][t[:i]+(v,)+t[i:]].append((k,f'add{i+1}'))
    exact=[]; near=[]; totals=Counter()
    for r in rows:
        for i in range(len(r.m)):
            for n,patterns in find.items():
                j=i+n
                hit=patterns.get(r.base[i:j])
                if not hit: continue
                w=info(r,i,j)
                k=hit[0][0]
                rec=dict(query=k,edit=','.join(z for _,z in hit),**w)
                if hit[0][1]=='exact':
                    rec.update(strict=int(r.strict[i:j]==queries[k]))
                    exact.append(rec)
                else:
                    # Multiple possible positions for one insertion or deletion count once.
                    near.append(rec)
                totals[k,hit[0][1].rstrip('0123456789'),int(bool(w['indexed'])),w['trial'],int(not ok(r,i,j))]+=1
    table(D/'occurrences.tsv',exact)
    compressed('one-edit.tsv.gz',near)
    table(D/'edits.tsv',[dict(query=k,edit=e,whole_index=m,whole_trial=t,open_or_tentative=u,count=n) for (k,e,m,t,u),n in sorted(totals.items())])
    for q in queries:
        subset=[z for z in exact if z['query']==q]
        print(q,len(subset),Counter((z['actual'],z['tentative']) for z in subset).most_common(10))
        if '+' in q:
            for z in subset: print(z['scan'],z['ink'],z['indexed_cuts'],z['trial_cuts'],z['actual'])
    return exact
def hyper(strata):
    d={0:1.0}
    for size,positive,hits in strata:
        p=defaultdict(float)
        for k in range(min(positive,hits)+1):
            v=comb(positive,k)*comb(size-positive,hits-k)/comb(size,hits)
            for x,y in d.items(): p[x+k]+=y*v
        d=p
    return d
def captions():
    evidence=[]; recs=[]
    byid={r.first:r for r in rows}
    for k,t in list(queries.items())[:2]:
        seen={}; found=set()
        for first,z in places.items():
            r=byid[first]
            o=z['object']; c=classes.get(o,'')
            assert r.s==int(z['scan']) and str(r.n)==z['row']
            keep=r.s not in (181,182) and z['assigned']=='close' and c in ('leaf','root','whole') and ok(r,0,len(r.m))
            found_here=any(r.base[i:i+len(t)]==t for i in range(len(r.m)))
            evidence.append(dict(query=k,eligible=int(keep),hit=int(found_here),**info(r,0,len(r.m))))
            if keep:
                seen[o]=(r.s,c)
                if found_here:found.add(o)
        for c in ('leaf','root','whole'):
            pos={o for o,(_,cc) in seen.items() if cc==c}
            obs=len(pos&found)
            strata=[]
            for sc in sorted({s for s,_ in seen.values()}):
                group={o for o,(s,_) in seen.items() if s==sc}
                strata.append((len(group),len(group&pos),len(group&found)))
            prob=sum(v for n,v in hyper(strata).items() if n>=obs)
            recs.append(dict(query=k,depiction=c,objects=len(pos),hits=obs,hit_scans=len({seen[o][0] for o in found&pos}),
                ids=' '.join(sorted(found&pos)),others=len(seen)-len(pos),other_hits=len(found-pos),tail=prob,adjusted=min(1.,6*prob)))
    table(D/'labels.tsv',evidence);table(D/'caption-test.tsv',recs)
def groups(r,mode,strict):
    seq=r.strict if strict else r.base
    return [(r,i,j,seq[i:j] if ok(r,i,j) else None) for i,j in sorted(getattr(r,mode))]
def prep():
    checks=[]; contexts=[]; results=[]
    for mode,strict in product(('groups','trial'),(False,True)):
        prior=defaultdict(set); freq=Counter(); lines=defaultdict(list)
        for r in rows:
            if r.k!='line': continue
            gs=groups(r,mode,strict)
            for l,(rr,i,j,t) in enumerate(gs):
                if t!=Y: continue
                freq[r.s]+=1
                u=gs[l-1][3] if l and gs[l-1][2]==i else None
                if u and u!=X:prior[r.s].add(u)
                if r.s in (7,43,74) or u==X:
                    contexts.append(dict(mode=mode,strict=int(strict),previous=slug(u or ()),**info(r,i,j)))
            if mode=='groups': lines[r.s].extend(gs)
        scans_used=sorted({r.s for r in rows if r.s in herbs and r.k=='line'})
        counts=[len(prior[a]&prior[b]) for a,b in combinations(scans_used,2) if a not in (7,43) and b not in (7,43)]
        checks.append(dict(mode=mode,strict=int(strict),f3r=freq[7],f22r=freq[43],f37v=freq[74],
            before3=' / '.join(map(slug,sorted(prior[7]))),before22=' / '.join(map(slug,sorted(prior[43]))),
            shared=' / '.join(map(slug,sorted(prior[7]&prior[43]))),other_pairs=len(counts),other_sharing=sum(n>0 for n in counts)))
        # Later windows can cross a row. Do not join unresolved gaps into phrases.
        for sc,gg in lines.items():
            seq=[p[3] for p in gg]
            for j in range(1,len(seq)):
                if seq[j]!=Y or seq[j-1]!=X:continue
                rg=gg[j][0]
                possible=0; shared=[]
                for b in range(j+2,min(j+101,len(seq))):
                    if seq[b]!=Y or not seq[b-1] or seq[b-1]==X:continue
                    possible+=1
                    for a,c in product(range(j+4,min(j+9,b-2)),range(b+4,min(b+9,len(seq)-1))):
                        if seq[a] and seq[a+1] and seq[a:a+2]==seq[c:c+2]:
                            shared.append(f'{gg[a][0].m[gg[a][1]][0]}~{gg[c][0].m[gg[c][1]][0]}')
                results.append(dict(strict=int(strict),scan=sc,ink=rg.m[gg[j][1]][0],second_candidates=possible,shared_pair=' '.join(shared)))
    table(D/'operation.tsv',checks);table(D/'contexts.tsv',contexts);table(D/'outcome.tsv',results)
def association():
    rx=[('cups'+str(i),X[:2]+('G296',)*i+X[-2:]) for i in (1,2,3)]
    ry=[('slants'+str(i),Y[:1]+('G8',)*i+Y[-1:]) for i in (1,2,3)]
    summary=[]
    for mode,strict in product(('groups','trial'),(False,True)):
        pairs=[]
        for r in rows:
            gs=groups(r,mode,strict)
            pairs += [(r.s,a[3],b[3]) for a,b in zip(gs,gs[1:]) if a[2]==b[1] and a[3] and b[3]]
        for (na,a),(nb,b),rev in product(rx,ry,(False,True)):
            if rev:na,a,nb,b=nb,b,na,a
            byscan=defaultdict(Counter)
            for sc,u,v in pairs:
                if u[-1]==a[-1]:byscan[sc][u==a,v==b]+=1
            strata=[(sum(z.values()),z[0,1]+z[1,1],z[1,0]+z[1,1]) for z in byscan.values()]
            n=sum(z[1,1] for z in byscan.values())
            p=sum(v for k,v in hyper(strata).items() if k>=n)
            summary.append(dict(mode=mode,strict=int(strict),first=na,second=nb,eligible=sum(t[2] for t in strata),
                paired=n,same_ending_expectation=round(sum(y*z/x for x,y,z in strata),3),tail=f'{p:.6g}',adjust72=f'{min(1.0,p*72):.6g}'))
    table(D/'association.tsv',summary)
def distribution(exact):
    stats=[]; whole=[]
    for k,t in queries.items():
        for d in ['all',*sorted({r.d for r in rows})]:
            for strict in (0,1):
                subset=[z for z in exact if z['query']==k and (not strict or z['strict']) and (d=='all' or d==z['section']) and not z['tentative']]
                stats.append(dict(query=k,domain=d,strict=strict,continuous=len(subset),indexed=sum(bool(z['indexed']) for z in subset),
                  trial=sum(z['trial'] for z in subset),both=sum(bool(z['indexed']) and z['trial'] for z in subset),
                  scans=len({z['scan'] for z in subset}),indexed_scans=len({z['scan'] for z in subset if z['indexed']})))
    for r in rows:
        for ink in dict.fromkeys(m[0] for m in r.m if m[0] in locs):
            indices=[i for i,m in enumerate(r.m) if m[0]==ink]
            i,j=min(indices),max(indices)+1
            w=locs[ink]
            whole.append(dict(whole_ink=ink,slants=w['slants'],tip=w['return_variant'],contact=w['contact'],
                expanded_four=int(r.base[i:j]==Y),**info(r,i,j)))
    table(D/'distribution.tsv',stats)
    table(D/'whole.tsv',whole)
    print('G13',len(whole),len(locs),Counter((v['slants'],bool(v['indexed'])) for v in whole))
if __name__=='__main__':
    exact=occurrences()
    captions(); prep(); association(); distribution(exact)
