"""Combine fixed botanical and ring leads. G13 whole with explicit slant counts."""
from corpus import *
from properties import prob
def topic(s,herbs):
    if s in (161,162,163,164) or 175<=s<=182:return 'ingredients'
    if 183<=s<=205:return 'stars'
    if 127<=s<=134:return 'zodiac'
    if 135<=s<=154:return 'baths'
    if 121<=s<=126 or 155<=s<=158:return 'wheels'
    if s in herbs:return 'herbal'
    return 'other'
def normal(x):return re.sub('[a-z]$','',x.split('.')[0])
def main():
    pp=pages()
    herbs={int(r['scan']) for k,r in plants().items() if k.startswith('H')}
    stars={}
    for x in rows(HERE/'formulas/stars.tsv'):
        if x['rule']=='group' and x['pooled']=='0':
            for n in range(int(x['start']),int(x['end'])+1):stars[int(x['scan']),n]=int(x['start'])
    names={'womb_span':'G2 G87 G64 G75 G3','womb_run':'G2 G87 G64 G75','induce_span':'G63 G75 G3 G75',
        'induce_tip':'G87 G3a G13.2','induce_run':'G5 G57 G63',
        'seed':'G87 G3 G2 G296 G75','sleep':'G1 G87 G3 G5 G75','cough':'G3 G87 G54'}
    sky={'moon':'G296 G296 G75 G2 G296 G64','mars':'G296 G296 G75 G2 G296 G3',
         'moon_short':'G5 G87','moon_long':'G57 G54 G13.2','degree':'G63 G57 G63 G13.2'}
    allhits=[];close=[];tests=[];table=[]
    for strict in (True,False):
        queries=defaultdict(list)
        for k,q in (names|sky).items():
            codes=tuple(q.split())
            queries[codes if strict else tuple(map(normal,codes))].append(k)
        starhits=defaultdict(lambda:defaultdict(set))
        freq=defaultdict(Counter)
        for s,ll in pp.items():
            kind=topic(s,herbs)
            for l in ll:
                z=seq(l,strict)
                hits=defaultdict(list)
                for i in range(len(l)):
                    for n in range(2,7):
                        if i+n>len(l):break
                        q=z[i:i+n]
                        if q not in queries:continue
                        mm=l[i:i+n]
                        if not all(m.certain for m in mm):continue
                        unit=mm[0].before and mm[-1].after and mm[0].word==mm[-1].word
                        trial=(not i or l[i-1].trial!='none') and (i+n==len(l) or mm[-1].trial!='none') and all(m.trial=='none' for m in mm[:-1])
                        for k in queries[q]:
                            hits[k].append((i,i+n))
                            star=stars.get((s,l[0].line)) if l[0].kind=='line' else None
                            for mode,flag in [('row',True),('index',unit),('trial',trial)]:
                                if flag:
                                    freq[k,mode][kind]+=1
                                    if star:starhits[k,mode][s].add(star)
                            allhits.append(dict(strict=int(strict),name=k,domain=kind,scan=s,line=l[0].line,kind=l[0].kind,
                              indexed=int(unit),trial=int(trial),star=star,codes=' '.join(seq(mm)),ink=addr(mm),box=boxes(mm)))
                for a in hits.keys() & names.keys():
                    for b in hits.keys() & sky.keys():
                        for i,j in hits[a]:
                            for u,v in hits[b]:
                                gap=max(i-v,u-j)
                                if 0<=gap<=12:
                                    close.append(dict(strict=int(strict),term=a,timing=b,domain=kind,scan=s,line=l[0].line,
                                         gap=gap,first=a if i<u else b,term_ink=addr(l[i:j]),timing_ink=addr(l[u:v]),
                                         box=boxes(l[min(i,u):max(j,v)])))
        sizes=Counter(s for s,_ in set((s,st) for (s,n),st in stars.items()))
        assert sum(sizes.values())==261
        for mode in ('row','index','trial'):
            for k,q in (names|sky).items():
                table.append(dict(strict=int(strict),mode=mode,name=k,codes=q,**{d:freq[k,mode][d] for d in
                    ('herbal','zodiac','wheels','baths','ingredients','stars','other')}))
            for a in names:
                for b in sky:
                    pars=[];examples=[]
                    for s,n in sorted(sizes.items()):
                        x=starhits[a,mode][s];y=starhits[b,mode][s]
                        pars.append((n,len(x),len(y)))
                        examples.extend(str(s)+'-'+str(v) for v in sorted(x&y))
                    tests.append(dict(strict=int(strict),mode=mode,term=a,timing=b,both=len(examples),entries=' '.join(examples),
                        different_scans=len(set(i.split('-')[0] for i in examples)),expected=sum(x*y/n for n,x,y in pars),
                        p=prob(tuple(pars),len(examples))))
    for r in tests:r['adjusted']=min(1.,len(tests)*r['p'])
    save('timing-tests.tsv',tests)
    save('timing-counts.tsv',table)
    save('timing-locations.tsv',allhits)
    save('timing-near.tsv',sorted(close,key=lambda r:(r['strict'],r['term'],r['timing'],r['scan'],r['term_ink'])),keys='strict term timing domain scan line gap first term_ink timing_ink box'.split())
if __name__=='__main__':main()
