"""Look for curls between the same two strings with and without a physical line change."""
import csv,sys,json
from pathlib import Path
from collections import Counter,defaultdict
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'fourth/full'))
import find as f
c=f.c
p={v['scan']:v for v in json.loads((d/'../../reading-book/readings.js').read_text().split('=',1)[1].rstrip(';\n'))['pages']}
def clean(g):
    return g and all(m.certain for m in g) and len({m.seg for m in g})==1
def key(g,strict=False):
    return tuple(m.strict if strict or m.base=='G13' else m.base for m in g)
def fmt(g):
    return ' '.join(key(g,True))
def addr(g):
    return c.addr(g)
def rows(s,mode):
    a=p[s];i=0
    for (n,k,r),line in zip(a['lines'],f.book[s]):
        flags=a['divisions'][i:i+len(r)];i+=len(r)
        if k!='line' or not line or 'inside' in flags or any(m.seg>=900 for m in line):continue
        state='uncertain' if n in a['layout']['open'] else 'entry' if flags[-1] in ('star','layout','reviewed','lower','upper') else 'wrap'
        yield n,state,list(c.units([line],mode))
def pairs(scans,mode):
    for s in sorted(scans):
        last=None
        for n,state,groups in rows(s,mode):
            if last and last[0]+1==n:
                yield last[1],last[2][-1],groups[0]
            for a,b in zip(groups,groups[1:]):
                yield 'inside' if a[-1].seg==b[0].seg else 'fragment',a,b
            last=n,state,groups
y='G75'
def strip(a,b):
    i,j=int(a[-1].base==y),int(b[0].base==y)
    return a[:len(a)-i],b[j:],i,j
def events(scans,mode):
    for t,a,b in pairs(scans,mode):
        if not (clean(a) and clean(b)):continue
        h,k,i,j=strip(a,b)
        if not h or not k or h[-1].base==y or k[0].base==y:continue
        yield t,a,b,h,k,i,j
def band(s):return 'early' if s<=120 else 'pools' if 135<=s<=154 else 'late' if 183<=s<=205 else 'other'
def point(a,b):
    return dict(scan=a[0].scan,row=a[0].line,first=a[0].ink,ink=addr(a)+' / '+addr(b),boxes=c.boxes(a)+' / '+c.boxes(b),left=fmt(a),right=fmt(b),firm=int(f.solid([a,b])))
def whole(source,mode,targets):
    # Compare complete two-group outer limits. Inside the row allow any internal breaks.
    q=defaultdict(list)
    for t,a,b,h,k,i,j in source:
        if t!='wrap' or min(len(h),len(k))<2:continue
        for n in range(3):q[key(h)+(y,)*n+key(k)].append((a,b,h,k,i,j,n))
    if not q:return []
    wmax=max(map(len,q));out=[]
    for s in sorted(targets):
        for row,state,groups in rows(s,mode):
            for m,start in enumerate(groups):
                g=[]
                for b in groups[m:]:
                    if not clean(b) or start[0].seg!=b[-1].seg:break
                    g.extend(b)
                    if len(g)>wmax:break
                    for a,b0,h,k,i,j,n in q.get(key(g),[]):
                        if (s==a[0].scan and row in (a[0].line,b0[0].line)):continue
                        out.append(dict(mode=mode,**point(a,b0),upper=i,lower=j,copies=n,other=s,other_line=row,other_first=g[0].ink,other_ink=addr(g),other_box=c.boxes(g),other_strict=fmt(g),same_tips=int(key(h,True)+(y,)*n+key(k,True)==key(g,True)),other_firm=int(f.solid([g])),groups=len({m.word for m in g})))
    return out
def run(which):
    ss={s for s in p if band(s) in which}
    eout=[];wout=[];ct=[]
    for mode in ('index','trial'):
        ev=list(events(ss,mode));co=Counter()
        for t,a,b,h,k,i,j in ev:
            co[band(a[0].scan),t,i,j]+=1
            if t=='wrap' or (i and j):eout.append(dict(mode=mode,place=t,**point(a,b),upper=i,lower=j))
        for (u,t,i,j),n in sorted(co.items()):ct.append(dict(mode=mode,set=u,place=t,upper=i,lower=j,n=n))
        wholehits=whole(ev,mode,ss)
        wout.extend(wholehits)
        print(mode,Counter((t,i,j) for t,a,b,h,k,i,j in ev if t in ('wrap','inside')))
        print('whole',len(wholehits),Counter((r['upper'],r['lower'],r['copies']) for r in wholehits))
    out=d/which[0];out.mkdir(exist_ok=True)
    for name,v in [('pairs',eout),('whole',wout),('counts',ct)]:
        if v:c.save(out/(name+'.tsv'),v)
if __name__=='__main__': run(sys.argv[1:])
