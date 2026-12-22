"""Look one physical location beyond the two alternative endings."""
from collections import Counter,defaultdict
from itertools import combinations
from ..model import book,rows,write,table,HERE

DIR=HERE/'tipcheck'


def test(data,which,wide):
    bins=defaultdict(list)
    for t in data:
        if not t['next_codes'] or (wide and not t['wide']):continue
        if which=='tip' and not t['tip']:continue
        bins[t['scan'], t['ending'] if which=='tip' else ''].append(t)
    # Within each stratum both categories must occur. Compare all pairs,
    # including pairs whose successors differ. Uninformative scans contribute no contrasts.
    same=other=hits=miss=sites=0
    dist=Counter({0:1})
    for cell in bins.values():
        labels=[x[which] for x in cell]
        if len(set(labels))!=2:continue
        k=labels.count(labels[0])
        pairs=list(combinations(range(len(cell)),2))
        matches=[(i,j) for i,j in pairs if cell[i]['next_codes']==cell[j]['next_codes']]
        eq=sum(labels[i]==labels[j] for i,j in pairs)
        if not eq:continue
        sites+=len(cell)
        same+=eq
        other+=len(pairs)-eq
        both=sum(labels[i]==labels[j] for i,j in matches)
        hits+=both
        miss+=len(matches)-both
        perm=Counter(sum((i in g)==(j in g) for i,j in matches) for g in combinations(range(len(cell)),k))
        new=Counter()
        for h,f in dist.items():
            for j,n in perm.items():new[h+j]+=f*n
        dist=new
    expected=sum(n*h for h,n in dist.items())/dist.total()
    return dict(feature=which,wide=int(wide),sites=sites,same=hits,same_n=same,different=miss,
                different_n=other,expected_same=expected,
                p=sum(n for h,n in dist.items() if abs(h-expected)>=abs(hits-expected)-1e-10)/dist.total())


def main():
    q=rows(book())
    data=[]
    for t in table(DIR/'readings.tsv'):
        s,n=int(t['scan']),int(t['row'])
        r=next(r for r in q[s] if r.n==n)
        k=next(i for i,v in enumerate(r.sites) if v.ink==int(t['ending']))
        b=r.sites[k+1] if k+1<len(r.sites) and r.sites[k+1].seg==r.sites[k].seg else None
        data.append(dict(scan=s,row=n,ink=t['ink'],end_id=t['ending'],ending=t['book'],
                         tip=t['a'] if t['a']==t['b'] and t['a'] in ('G3a','G3b') else '',
                         wide=int(all(x.isdigit() and int(x)>=20 for x in (t['gap1'],t['gap2']))),
                         next_id=b.ink if b else '',next_codes=b.codes if b and b.codes else '',
                         box=b.box if b else ''))
    write(DIR/'following.tsv',data)
    results=[test(data,k,b) for k in ('ending','tip') for b in (False,True)]
    write(DIR/'continuation.tsv',results)


if __name__=='__main__':main()
