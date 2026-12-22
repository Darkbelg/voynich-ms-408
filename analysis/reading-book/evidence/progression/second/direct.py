"""Independent direct-test recount with rational scores."""
from check import edition, rows, read, triples, PARTS, Fraction, Counter, defaultdict, mean, sign

def records():
    pages=edition()
    for s,rr in rows(pages).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=pages[s-1]
        ok=[r for r in rr if r.kind=='line' and not (r.unsure or r.bad or r.n in p.get('detachedRows',[]))]
        tally=defaultdict(lambda:defaultdict(Counter))
        for t in triples({(s,0):('',ok)},15).values():
            tally[t['stem']][t['row']][t['loop']]+=1
        scores=defaultdict(list)
        for group in tally.values():
            if len(group)<2:continue
            rates={n:Fraction(c[1],sum(c.values())) for n,c in group.items()}
            for n,x in rates.items():
                scores[n].append((len(rates)*x-sum(rates.values()))/(len(rates)-1))
        byrow={r.n:r for r in ok}
        for n,r in byrow.items():
            if n-1 not in byrow:continue
            prior=byrow[n-1]
            last=prior.sites[-1]
            flag='wrap'
            if last.reason in ('layout','lower','upper','reviewed') or p['evidence'][last.idx][0]=='stop':
                flag='other'
            if last.reason=='star':flag='star'
            yield (s,n),dict(first=r.sites[0].ink,sites=len(r.sites),previous=len(prior.sites),
                             kind=flag,score=mean(scores[n]) if n in scores else '')

def recount(lines):
    for (s,n),a in lines.items():
        if a['kind']!='star' or a['score']=='':continue
        for (page,j),b in lines.items():
            if s!=page or b['kind']!='wrap' or b['score']=='' or {n,n-1}&{j,j-1}:continue
            current=a['sites']-b['sites']
            previous=b['previous']-a['previous']
            if abs(current)>5:continue
            yield (s,n,j),dict(both=int(abs(previous)<=5),exact=int(current==0),
                loop=sign(a['score']-b['score']),length=sign(current),shorter_prior=sign(previous))

def main():
    lines=dict(records())
    pairs=dict(recount(lines))
    for key,fields,data in [('lines',['scan','row'],lines),('pairs',['scan','star','wrap'],pairs)]:
        records_in=read('local-'+key)
        assert len(data)==len(records_in)
        for t in records_in:
            ref=data[tuple(int(t[k]) for k in fields)]
            assert all(str(ref[k])==v for k,v in t.items() if k not in fields),t
    print(len(lines),len(pairs),Counter((t['kind'],t['score']!='') for t in lines.values()))
    expected={(x['test'],x['method']):x for x in read('local-scores')}
    for panel in ['both','current','exact','exact_both']:
        subset={k:v for k,v in pairs.items() if panel=='current' or all(v[f] for f in panel.split('_'))}
        print(panel,'unique controls',len({(s,j) for s,n,j in subset}))
        if not subset:continue
        for k in ['loop','length','shorter_prior']:
            stars=defaultdict(list)
            for (s,n,j),v in subset.items():stars[s,n].append(Fraction(1+v[k],2))
            scans=defaultdict(list)
            for (s,n),values in stars.items():scans[s].append(mean(values))
            counts=Counter(v[k] for v in subset.values())
            totals=dict(pairs=len(subset),wins=counts[1],ties=counts[0],losses=counts[-1],
                 stars=len(stars),scans=len(scans),per_star=round(float(mean(map(mean,stars.values()))),5),
                 per_scan=round(float(mean(map(mean,scans.values()))),5))
            print(k,totals, 'star votes',Counter(sign(mean(v)*2-1) for v in stars.values()))
            if k!='shorter_prior' and panel!='exact_both':
                e=expected[panel,k]
                assert all(float(e[a])==b for a,b in totals.items())
            if k=='loop' and panel=='both':
                print('both per star',dict(stars))
if __name__=='__main__':main()
