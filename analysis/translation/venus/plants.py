"""Frozen herbal and zodiac comparisons in plan.md."""
from common import *

def frame(ll,mode,strict,w):
    for l in ll:
        for u in runs([l],mode,strict):
            if seq(u,strict)!=w or not clean(u): continue
            ink,v=previous(ll,u,mode)
            yield u,ink,v

def main():
    h,t,_,labels=data()
    near=pairs.selector(h)
    rng=Random(408760)
    eligible={k:[a for a in near[k] if a not in want][:12] for k in want[:-1]}
    draws=[want]
    while len(draws)<2001:
        row=[rng.choice(eligible[k]) for k in want[:-1]]
        if len(set(row))==4: draws.append(row+['F165'])
    cn=[dict(draw=i,pages=string(ks),fits=0,passed=0,sky=0,joint=0,least_other=126) for i,ks in enumerate(draws)]
    summary=[];cand=[];packet=[];controls=[];links=[]
    for mode,strict in product(['index','trial','line'],[True,False]):
        mt=dict(unit=mode,strict=int(strict))
        W={k:keys(ll,mode,strict) for k,ll in t.items()}
        occ=Counter(w for k in h for w in W[k])
        keysets=lambda ks:set.intersection(*(W[k] for k in ks))
        pair=keysets(want[:2])
        fit=pair&W['H003']
        sky=keysets(houses['Venus'])
        passed=keysets(want)
        contexts={}
        for p in ['Venus','Jupiter','Mercury']:
            voc=keysets(houses[p]+plants_for[p][:3])
            contexts[p]={}
            for k in houses[p]:
                q=defaultdict(set)
                for l in t[k]:
                    for u in runs([l],mode,strict):
                        w=seq(u,strict)
                        if w not in voc or not clean(u):continue
                        cuts=list(units([l],'index' if mode=='line' else mode))
                        for i,v in enumerate(cuts):
                            if v[0]==u[0] and i and clean(cuts[i-1]):q['left',seq(cuts[i-1],strict)].add(w)
                            if v[-1]==u[-1] and i+1<len(cuts) and clean(cuts[i+1]):q['right',seq(cuts[i+1],strict)].add(w)
                contexts[p][k]=q
        def common(p):
            x,y=contexts[p].values()
            return {k:x[k]&y[k] for k in x.keys()&y.keys() if x[k]&y[k]}
        L=[common(p) for p in contexts]
        shared=0
        for key in sorted(set.intersection(*(set(r) for r in L))):
            for ws in product(*(sorted(r[key]) for r in L)):
                if len(set(ws))<3:continue
                shared+=1
                links.append(dict(**mt,edge=key[0],constant=string(key[1]),**{p:string(w) for p,w in zip(contexts,ws)}))
        summary.append(dict(**mt,vervain=len(pair),plus_water_lily=len(fit),plus_yarrow=len(fit&W['H120']),
          plus_maidenhair=len(fit&W['F165']),both=len(passed),plus_paris=len(fit&W['H084']),
          plus_both_houses=len(fit&sky),all_and_sky=len(passed&sky),
          frame_Venus=len(L[0]),frame_Jupiter=len(L[1]),frame_Mercury=len(L[2]),shared=shared))
        for w in sorted(pair):
            ms=[k for k in want+['H084','H094','H046'] if w in W[k]]
            zs=[k for k in signs if w in W[k]]
            seen=Counter()
            for k in ms+zs:
                for u,ink,v in frame(t[k],mode,strict,w):
                    if v and clean(v) and k in want[:2]:seen[k,seq(v,strict)]+=1
                    packet.append(dict(**mt,codes=string(w),context=k,first=int(u[0].line==t[k][0][0].line),
                                  preceding_id=ink,preceding=string(seq(v)),**location(u)))
            const={v for k,v in seen if ('H004',v) in seen and ('H040',v) in seen}
            cand.append(dict(**mt,codes=string(w),botanical=occ[w],meets=string(ms),fit=int(w in fit),
                   passes=int(w in passed),signs=string(zs),same_preceding='|'.join(map(string,sorted(const)))))
        for a,b in combinations(signs,2):
            controls.append(dict(**mt,first=a,second=b,fit=len(fit&W[a]&W[b]),all_plants=len(passed&W[a]&W[b])))
        for ks,r in zip(draws,cn):
            fs=keysets(ks[:3])
            ok=fs&W[ks[3]]&W[ks[4]]
            r['fits']+=len(fs)
            r['passed']+=len(ok)
            r['sky']+=len(fs&sky)
            r['joint']+=len(ok&sky)
            if ok:r['least_other']=min(r['least_other'],min(occ[w]-4 for w in ok))
    for f,items in [('score',summary),('groups',cand),('ink',packet),('sign-pairs',controls),('draws',cn)]:
        save(D/(f+'.tsv'),items)
    save(D/'frames.tsv',links,'unit strict edge constant Venus Jupiter Mercury'.split())
    print(cn[0],{k:sum(r[k]>0 for r in cn[1:]) for k in ['fits','passed','sky','joint']})
if __name__=='__main__':main()
