from chain import *
def main():
    pp=pages()
    h,_,_,_=data()
    full=herbal(pp,plants())
    for k in ['F178','F042','F196']:
        p=next(r for r in rows(HERE/'drawings.tsv') if r['id']==k)
        ws=set(map(int,next(r for r in rows(HERE/'contexts.tsv') if r['context']==p['context'])['words'].split()))
        full[k]=select(pp[int(p['scan'])],lambda m:m.word in ws and m.kind=='line')
    y=R[1:];x=L+y
    v=tuple('G87 G7a G2 G87 G54'.split())
    visits={'short':L,'long':('G64',)+L,'five':y,'eight':x,'strawberry':('G57','G63','G87','G799'),'vervain1':v,'vervain2':v+('G87','G54')}
    control=defaultdict(set)
    for r in rows(HERE/'labels/register.tsv'):
        if not r['words']:continue
        ws=set(map(int,r['words'].split()))
        for l in select(pp[int(r['scan'])],lambda m:m.word in ws):
            if len(l)==4 and clean(l):control[seq(l)].add(r['id'])
    assert 'F178' in control[visits['strawberry']]
    pool=set(visits.values())|set(control)
    where=defaultdict(set)
    for k,ll in full.items():
        for l in ll:
            for m in l:where[m.word].add(k)
    pairs=[];subs=[];nouns=[];targets=[];boundaries=[];same=[]
    for mode in ('index','trial'):
        traced=defaultdict(list)
        counts=defaultdict(set)
        for s,ll in pp.items():
            for ix,l in enumerate(ll):
                if not l:continue
                for w,u,i,entire in matches([l],'strict',pool):
                    j=i+len(w)
                    ids=where[u[0].word]&where[u[-1].word]
                    complete=whole(l,i,j,mode)
                    traced[s,ix,w].append((i,j,complete,u))
                    counts[w,'window'].update(ids)
                    if complete:counts[w,'unit'].update(ids)
                units1=list(units([l],mode))
                for i,u in enumerate(units1):
                    word=seq(u)
                    if not clean(u):continue
                    area='botanical' if where[u[0].word]&h.keys() else 'starred' if 183<=s<=205 else 'elsewhere'
                    if word==y:
                        def take(d):return string(seq(units1[d])) if 0<=d<len(units1) else ''
                        subs.append(dict(mode=mode,area=area,previous=take(i-1),following=take(i+1),**location(u)))
                    if len(u)==5 and u[0].base=='G3' or len(u)==6 and word[:2]==('G75','G3'):
                        boundaries.append(dict(mode=mode,area=area,initial=int(not i),base=string(word[-5:]),
                                               extra=int(len(u)==6),**location(u)))
        for k,w in visits.items():
            for kind in ('window','unit'):
                group=counts[w,kind]
                nouns.append(dict(mode=mode,term=k,query=string(w),scope=kind,large=len(group&h.keys()),sites=string(sorted(group))))
        for (s,ix,w),cuts in traced.items():
            for a in ('eight','short','long','five'):
                if w!=visits[a]:continue
                for b in (['five'] if a in ('short','long') else [])+['strawberry','vervain1','vervain2']+(['controls'] if a=='eight' else []):
                    for z in ([visits[b]] if b!='controls' else sorted(control)):
                        for row in range(ix-1,ix+2):
                            for (i,j,aa,u),(o,e,bb,v1) in product(cuts,traced.get((s,row,z),[])):
                                if row==ix and o<j and e>i:continue
                                area='starred' if 183<=s<=205 else 'other'
                                pairs.append(dict(mode=mode,source=a,neighbor=b,caption=string(sorted(control.get(z,[]))),target=string(z),
                                      area=area,near=row-ix,forward=int((row,o)>(ix,i)),gap=max(i,o)-min(j,e) if row==ix else '',
                                      complete=aa*bb,first=addr(u),second=addr(v1),scan=s))
        for (s,ix,w),cuts in traced.items():
            if w!=x:continue
            for z in sorted(control):
                occ=[v1 for j in [ix,ix+1] for v1 in traced.get((s,j,z),[]) if j!=ix or v1[0]>=cuts[0][1]]
                targets.append(dict(mode=mode,centre=addr(cuts[0][-1]),query=string(z),captions=string(sorted(control[z])),
                                     occurrences=len(occ),whole=sum(v1[2] for v1 in occ)))
        relevant=[r for r in boundaries if r['mode']==mode]
        for area in ['botanical','starred','elsewhere','all']:
            for target in (0,1):
                group=[r for r in relevant if (area=='all' or r['area']==area) and int(r['base']==string(y))==target]
                sites=lambda a,b:{(r['scan'],r['base']) for r in group if r['initial']==a and r['extra']==b}
                plain=sites(1,0);extra=sites(0,1)|sites(1,1)
                same.append(dict(mode=mode,area=area,term=target,
                    plain_start=sum(r['initial'] and not r['extra'] for r in group),long_start=sum(r['initial'] and r['extra'] for r in group),
                    plain_mid=sum(not r['initial'] and not r['extra'] for r in group),long_mid=sum(not r['initial'] and r['extra'] for r in group),
                    pages=len(plain),same_page=len(plain&extra),scans=string(str(s) for s,w in sorted(plain&extra))))
    for f,items in [('wash',pairs),('content',nouns),('frames',subs),('check-labels',targets),('edges',boundaries),('position',same)]:savefile(f,items)
if __name__=='__main__':main()
