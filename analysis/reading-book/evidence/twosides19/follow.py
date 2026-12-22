"""Estimate sensitivity to scant starred exchanges and interior sampling."""
from collections import defaultdict, Counter
from itertools import combinations
from statistics import mean
from .base import OUT, STAR, ROOT, extract, edition, rows, mark, band, write, table
from .test import exchange, learn, ci, result

def original(geo):
    marked={}
    blocked=set()
    for t in table(ROOT/'analysis/blocks/tests/stars.tsv'):
        s,n,j=int(t['scan']),int(t['row']),int(t['alternate'])
        if not n or float(t['extra_distance'])<=15 or float(t['distance'])>55:blocked.update([(s,n),(s,j)])
        else:marked[s,n]=t
    return geo[0],marked,blocked

def matched(data,windows,mode):
    resultset=[]
    for k in range(7):
        score=learn(windows,k)
        for (s,kind),group in sorted(data.items()):
            if band(s)!=k or kind!='inside':continue
            nxt={z.info['cut']:z for z in data[s,'skip']}
            cands=[(x,nxt[x.info['cut']]) for x in group if x.info['cut'] in nxt]
            assert all(x.a==y.a for x,y in cands)
            n=0
            tally=[0,0,0,0]
            for (x,u),(y,v) in combinations(cands,2):
                if x.m>=y.n:continue
                a,b,c,d,e,f=x.a,x.b,y.a,y.b,u.b,v.b
                if a==c or b==d or e==f:continue
                if max(abs(len(a)-len(c)),abs(len(b)-len(d)),abs(len(e)-len(f)))>2:continue
                n+=1
                for j,(l,r) in enumerate(((b,d),(e,f))):
                    one,two,three,four=score(a,l),score(c,r),score(a,r),score(c,l)
                    for i in range(2):tally[2*i+j]+=result(one[i]+two[i]-three[i]-four[i])/2
            if n:
                resultset.append(dict(mode=mode,scan=s,band=k,exchanges=n,inside=tally[0]/n,skip=tally[1]/n,
                    hidden_inside=tally[2]/n,hidden_skip=tally[3]/n))
        score.cache_clear()
    return resultset

def key(mode):
    cases={t['cut']:t['inks'] for t in table(OUT/(mode+'-cases.tsv')) if t['kind'] in ('star','unmarked')}
    return {(cases[t['cut1']],cases[t['cut2']]):t for t in table(OUT/(mode+'-turns.tsv'))}

def sensitivity():
    out=[]
    px,book=key('px'),key('book')
    for mode,cases in [('px',px),('book',book)]:
        for name,group in [('primary',cases.values()),('minimum3',cases.values()),('same',[cases[k] for k in sorted(px.keys()&book.keys())]),
                           ('original',list(table(OUT/(mode+'-original-turns.tsv'))))]:
            for method in ('net','hidden'):
                per=defaultdict(list)
                for z in group:
                    per[int(z['scan']),z['kind']].append(result(float(z[method]))/2)
                scans=[s for s in sorted(STAR) if len(per[s,'star'])>=(3 if name=='minimum3' else 1) and per[s,'unmarked']]
                if not scans:continue
                v={s:mean(per[s,'unmarked'])-mean(per[s,'star']) for s in scans}
                low,high=ci(v)
                d=dict(mode=mode,control=name,method=method,scans=len(scans),difference=mean(v.values()),low=low,high=high)
                for kind in ['unmarked','star']:
                    c=Counter(x for s in scans for x in per[s,kind])
                    d.update({kind:mean(mean(per[s,kind]) for s in scans),kind+'_exchanges':c.total(),
                        kind+'_wins':c[1],kind+'_ties':c[.5],kind+'_loss':c[0],kind+'_pooled':(c[1]+.5*c[.5])/c.total()})
                out.append(d)
    write(OUT/'sensitivity.tsv',out)

def interior(t):
    out=[]
    for mode in ('px','book'):
        for name in ('all','reserve','development'):
            for pref in ('','hidden_'):
                group=[z for z in t if z['mode']==mode and (name=='all' or (name=='reserve')==(z['band']==0))]
                v={z['scan']:z[pref+'inside']-z[pref+'skip'] for z in group}
                low,high=ci(v)
                out.append(dict(mode=mode,sample=name,hidden=int(bool(pref)),scans=len(v),exchanges=sum(z['exchanges'] for z in group),
                    inside=mean(z[pref+'inside'] for z in group),skip=mean(z[pref+'skip'] for z in group),diff=mean(v.values()),low=low,high=high))
    write(OUT/'interior.tsv',out)

if __name__=='__main__':
    ps=edition()
    rr=rows(ps)
    geo=original(mark(rr))
    all_rows=[]
    for mode in ('px','book'):
        # Keep follow-up extraction distinct from main plan.
        data,windows=extract(ps,rr,geo,mode,save=False)
        compare={k:v for k,v in data.items() if k[1] in ('star','unmarked')}
        exchange(compare,windows,mode+'-original')
        all_rows.extend(matched(data,windows,mode))
    write(OUT/'matched.tsv',all_rows)
    interior(all_rows)
    sensitivity()
