"""Section comparison fixed in check.md following the starred search."""
from common import *
import math
source={'F050':runs[16310201],'F053':runs[16310501]}
sites=defaultdict(set);rows=defaultdict(set); hits=[]
for (s,k),seg in segments.items():
    if not (4<=s<=113 or 135<=s<=154):continue
    for i,m in enumerate(seg):
        if not m['line']:continue
        row=(s,m['line']); rows[row].add(m['id'])
        ms=seg[i:i+4]
        if len(ms)!=4 or any(x['line']!=row[1] or x['word'] not in runs for x in ms):continue
        if not all(adjacent(x,y) for x,y in zip(ms,ms[1:])):continue
        for f,q in source.items():
            if sig(ms)!=sig(q):continue
            w=words[m['word']];whole=(len(runs[m['word']])==4 and not cuts(ms))
            firm=whole and w['before'] in ['start','clear'] and w['after'] in ['clear','end']
            modes=['details']+['strict']*whole+['firm']*firm
            for z in modes:sites[z,f].add(row)
            hits.append([f,*row,int(whole),int(firm),*printable(ms)])
save('replication-sites','id scan line strict firm ink parts aliases box',hits)
stats=[]
for mode in ['details','strict','firm']:
    for name in ['plants','pools','together']:
        pool={r for r in rows if name=='together' or (r[0]<135)==(name=='plants')}
        X=sites[mode,'F050']&pool;Y=sites[mode,'F053']&pool
        def count(seq):return Counter((s,len(rows[s,l])//10) for s,l in seq)
        N,U,V=count(pool),count(X),count(Y)
        pmf={0:1};mean=0
        for c in sorted(U.keys()&V.keys()):
            n,a,b=N[c],U[c],V[c];mean+=a*b/n
            nxt=Counter()
            for k in range(max(a+b-n,0),min(a,b)+1):
                p=math.comb(a,k)*math.comb(n-a,b-k)/math.comb(n,b)
                for i,v in pmf.items():nxt[i+k]+=v*p
            pmf=nxt
        assert abs(sum(pmf.values())-1)<1e-8
        stats.append([mode,name,len(pool),len(X),len(Y),len(X&Y),round(mean,4),round(sum(v for i,v in pmf.items() if i>=len(X&Y)),6),j('%s.%s'%e for e in sorted(X&Y))])
        print(stats[-1])
save('replication','mode group lines F050 F053 both expected tail rows',stats)
