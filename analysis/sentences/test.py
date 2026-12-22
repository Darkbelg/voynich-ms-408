"""Use the current visual edition and the saved margin readings. Python 3 and node."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import product
import hashlib, sys
HERE=Path(__file__).resolve().parent
A=HERE.parent
sys.path.insert(0,str(A/'blocks'))
import study as s
def save(name,data):
    s.save(HERE/(name+'.tsv'),data)
def label(n):return s.FACES[n]['yale_label']
def leaf(n):return label(n).rstrip('rv')
def marks(v):return ' '.join(v)
def loc(v):return ' '.join(str(m.id) for m in v)
def rect(m):return ','.join(map(str,m.box))
def extent(ms):
    return ','.join(str(op(m.box[j] for m in ms)) for j,op in enumerate((min,min,max,max)))
def spans(v,k):
    return {v[i:i+k] for i in range(len(v)-k+1) if '?' not in v[i:i+k]}
scans=[*range(3,114), *range(135,155), *range(183,206)]
# Row IDs may be out of order in the JSON file. Set left-margin flags in numerical order.
for n in scans:
    page=s.MAP[str(n)]
    page["rows"]=dict(sorted(page["rows"].items(),key=lambda item:int(item[0])))
ps=s.pages(scans)
sources={int(d['order']):d for d in s.read(A/'grounding/sources.tsv')}
def check():
    for n in scans:
        r=sources[n]
        with open(HERE/r['file'],'rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']==s.FACES[n]['sha256'],n
    print('Verified',len(scans),'colour originals.')
save('sources',(sources[n] for n in scans))
if '--verify' in sys.argv:check()

def repeats():
    for n,pg in ps.items():
        for i,r in pg.items():
            seq=s.code(r.m)
            for k in range(len(seq)-4):
                if seq[k:k+4]!=('G3','G75','G64','G57'):continue
                t=k+4
                while t<len(seq) and seq[t]=='G8':t+=1
                if t>=len(seq) or seq[t]!='G9':continue
                u=r.m[k:t+1]
                before,after=r.m[:k],r.m[t+1:]
                yield dict(scan=n,folio=label(n),row=i,pos=k+1,slants=t-k-4,first=u[0].id,
                    height=u[0].h,gap75=u[2].box[0]-u[1].box[2],preceding=before[-1].code if before else '',
                    following=after[0].code if after else '',gap_after=after[0].box[0]-u[-1].box[2] if after else '',
                    box=extent(u),ink=loc(u),boxes=marks(map(rect,u)),variants=marks(m.variant or '-' for m in u))
save('repeats',repeats())
# Register visual readers' sites without rewriting their observations.
def register():
    for n in [5,187,192,194,200,204]:
        for i,r in ps[n].items():
            if i>14 and not (n==192 and 34<=i<=45 or n==200 and 15<=i<=21):continue
            for k,m in enumerate(r.m):
                yield dict(scan=n,folio=label(n),row=i,position=k+1,ink=m.id,box=rect(m),
                           guide=m.code,variant=m.variant,gap_to_next=r.m[k+1].box[0]-m.box[2] if k+1<len(r.m) else '')
save('locations',register())
stages={'fit':s.DEV,'check':s.TEST,'pilot':[202,203]}
stars=defaultdict(list)
uncertain=defaultdict(set)
for d in s.read(A/'blocks/tests/stars.tsv'):
    n,i,j=int(d['scan']),int(d['row']),int(d['alternate'])
    stars[n].append(i)
    if not i or float(d['extra_distance'])<=15:uncertain[n].update([i,j])
stars[202]=[1,6,8,11,14,18,20,23,26,29,33,36]
stars[203]=[1,4,8,10,13,19,22,26,29,35,37,40,42]
groups={stage:s.rows({n:ps[n] for n in ns},stars) for stage,ns in stages.items()}
def tails(r,k=1,collapsed=False):
    a=s.code(r.prev.m,collapsed)
    return a[-k:] if len(a)>=k else ()
def lastpair(r):return ('G87','G3') in spans(s.code(r.prev.m)[-7:],2)
def short(r):return r.prev.space>=.15
def firm(r):return r.i not in uncertain[r.n]
def endings():
    for stage,items in groups.items():
        for r,y in items:
            p=r.prev
            yield dict(sample=stage,scan=r.n,folio=label(r.n),row=p.i,next_row=r.i,star_next=int(y),
                clear_match=int(firm(r)) if stage!='pilot' else '',short=int(short(r)),right=p.right,unused=round(p.space,4),
                final=p.m[-1].code,ring_stems=int(lastpair(r)),last_7=marks(s.code(p.m)[-7:]),
                ink=loc(p.m[-7:]),boxes=marks(map(rect,p.m[-7:])),next_initial=r.m[0].code,next_ink=r.m[0].id,
                next_box=rect(r.m[0]))
save('endings',endings())
def count(data,fn):
    pos=[r for r,y in data if y]
    neg=[r for r,y in data if not y]
    hits=[r for r in pos if fn(r)]
    return dict(hits=len(hits),before_star=len(pos),other_hits=sum(fn(r) for r in neg),other=len(neg),leaves_hit=len({leaf(r.n) for r in hits}))
def features():
    codes=sorted({r.prev.m[-1].code for items in groups.values() for r,y in items})
    fns={g:lambda r,g=g:r.prev.m[-1].code==g for g in codes}
    fns.update({'G87 G3 in last 7':lastpair,'next G7':lambda r:r.m[0].code=='G7','short':short})
    for stage,items in groups.items():
        for filt,fn in [('all',lambda r:True),('short',short),('long',lambda r:not short(r)),('clear',firm)]:
            if stage=='pilot' and filt=='clear':continue
            data=[(r,y) for r,y in items if fn(r)]
            for name,test in fns.items():
                yield dict(sample=stage,subset=filt,test=name,**count(data,test))
save('counts',features())
def select():
    for collapse,k in product([False,True],[1,2,3]):
        fit=groups['fit']
        a,b=[Counter(tails(r,k,collapse) for r,z in fit if z==y) for y in [True,False]]
        p,q=sum(a.values()),sum(b.values())
        cand=[t for t in a if '?' not in t and len(t)==k]
        for rule,target in [('excess',min(cand,key=lambda t:(b[t]*p-a[t]*q,-a[t],t))),
                            ('frequency',min(cand,key=lambda t:(-a[t],t)))]:
            for stage,items in groups.items():
                yield dict(mode='combined' if collapse else 'parts',length=k,rule=rule,pattern=marks(target),sample=stage,
                    **count(items,lambda r:tails(r,k,collapse)==target))
save('chosen',select())
def intervals():
    for stage,ns in stages.items():
        for n in ns:
            for i,j in zip(stars[n],stars[n][1:]):
                if not 0<i<j or not all(ps[n][t].ok for t in range(i,j+1)):continue
                yield stage,n,i,j
def order():
    pairs=[]; scores=Counter()
    for stage,n,i,j in intervals():
        info=dict(sample=stage,scan=n,folio=label(n),start=i,end=j-1,lines=j-i)
        w=0; a=b=()
        if j-i>=3:
            u,v=ps[n][i+1].m,ps[n][j-1].m
            w=max(0,min(24,len(u)-2,len(v)-2))
            a,b=u[1:1+w],v[1:1+w]
        A1,B1=spans(s.code(a),4),spans(s.code(b),4)
        F={(x,y) for x,y in product(A1,B1) if x!=y}
        if stage=='fit':scores.update(F)
        pairs.append((info,w,a,b,F))
    tight=min(scores,key=lambda t:(scores[t[::-1]]-scores[t],-scores[t],t))
    common=min(scores,key=lambda t:(-scores[t],t))
    log=[];summary=[]
    for rule,p in [('excess',tight),('frequency',common)]:
        for sample in stages:
            c=Counter(); leaves=set()
            for info,w,a,b,F in pairs:
                if info['sample']!=sample:continue
                result=('too short' if w<4 else 'both' if p in F and p[::-1] in F else
                        'forward' if p in F else 'reverse' if p[::-1] in F else 'neither')
                c[result]+=1
                if result=='forward':leaves.add(leaf(info['scan']))
                log.append(dict(rule=rule,**info,width=w,result=result,second=marks(s.code(a)),last=marks(s.code(b)),second_ink=loc(a),last_ink=loc(b)))
            summary.append(dict(rule=rule,first=marks(p[0]),second=marks(p[1]),sample=sample,intervals=c.total(),
                            tested=c.total()-c['too short'],forward=c['forward'],reverse=c['reverse'],both=c['both'],neither=c['neither'],leaves_hit=len(leaves)))
    save('order',summary);save('intervals',log)
order()

# Post hoc comparisons, see followup.md
def gaps():
    for part,ns in dict(early=range(3,114),illustrated=range(135,155),**stages).items():
        for n in ns:
            for i,r in ps[n].items():
                for j,m in enumerate(r.m):
                    gap=r.m[j+1].box[0]-m.box[2] if j+1<len(r.m) else None
                    kind='end' if gap is None else 'large' if gap>150 else '20-80' if 20<=gap<=80 else 'rest'
                    prev=r.m[j-1].code if j else ''
                    yield dict(sample=part,scan=n,folio=label(n),row=i,pos=j+1,ink=m.id,box=rect(m),
                        preceding=prev,code=m.code,kind=kind,gap=gap,next_ink=r.m[j+1].id if gap is not None else '')
def space_test():
    sites=[];counts=defaultdict(Counter)
    for d in gaps():
        if d['code']=='G799':sites.append(d)
        for cond in ['all','after_G57'] if d['preceding']=='G57' else ['all']:
            counts[d['sample'],d['kind'],cond].update([d['code']])
    save('eyes',sites)
    save('spacing',(dict(sample=p,position=k,condition=c,hits=b['G799'],sites=b.total(),unknown=b['?']) for (p,k,c),b in counts.items()))
space_test()
def echo():
    for stage,ns in stages.items():
        for n in ns:
            for i in stars[n]:
                if not i or i+1 in stars[n] or i-1 in stars[n]:continue
                for shift in [0,1]:
                    rs=[ps[n].get(k+shift) for k in (i-1,i,i+1)]
                    if not all(rs) or not (rs[1].ok and rs[2].ok):continue
                    for combine in [False,True]:
                        seq=[s.code(r.m,combine) for r in rs]
                        w=min(40,min(map(len,seq))-4)
                        if w<12:continue
                        for k in [4,5,6]:
                            a,b,c=[spans(v[2:w+2],k) for v in seq]
                            yield dict(sample=stage,scan=n,folio=label(n),star=i,shift=shift,
                                combined=int(combine),length=k,width=w,above=len(a&b),below=len(c&b),
                                first_ids=loc([r.m[0] for r in rs]))
echos=list(echo())
save('echoes',echos)
def compare():
    for st,shift,cl,k in product(stages,[0,1],[0,1],[4,5,6]):
        d=[r['below']-r['above'] for r in echos if (r['sample'],r['shift'],r['combined'],r['length'])==(st,shift,cl,k)]
        yield dict(sample=st,shift=shift,combined=cl,length=k,sites=len(d),below_more=sum(t>0 for t in d),above_more=sum(t<0 for t in d),ties=d.count(0),diff=sum(d))
save('echo',compare())

# Post hoc search from the f113v comparison. X stands for one known guide.
def lookalikes():
    needle=('G7','G87',None,'G57','G8','G8','G9','G87','G3','G296')
    for n,pg in ps.items():
        for i,r in pg.items():
            seq=s.code(r.m)
            for k in range(len(seq)-6):
                if seq[k:k+2]!=needle[:2] or seq[k+3:k+7]!=needle[3:7]:continue
                q=r.m[k:k+10]
                yield dict(scan=n,folio=label(n),row=i,pos=k+1,third=q[2].code,
                    long_match=int(seq[k+7:k+10]==needle[7:] and q[2].code!='?'),seq=marks(s.code(q)),
                    box=extent(q),ink=loc(q),star_row=int(i in stars[n]) if n>=183 else '')
save('openings',lookalikes())

# Compare the proposed template at each length under small changes of slant count.
def relaxed():
    for n,pg in ps.items():
        for i,r in pg.items():
            seq=s.code(r.m)
            for k in range(len(seq)-6):
                if seq[k:k+2]!=('G7','G87') or seq[k+2]=='?' or seq[k+3]!='G57':continue
                j=k+4
                while j<len(seq) and seq[j]=='G8':j+=1
                if seq[j:j+3]!=('G9','G87','G3'):continue
                q=r.m[k:j+4]
                yield dict(scan=n,folio=label(n),row=i,pos=k+1,third=q[2].code,slants=j-k-4,
                    extra_cup=int(seq[j+3:j+4]==('G296',)),seq=marks(s.code(q)),
                    box=extent(q),ink=loc(q),star_row=int(i in stars[n]) if n>=183 else '')
save('relaxed',relaxed())
