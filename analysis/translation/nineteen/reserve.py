from chain import *
def main():
    pp=pages()
    h,_,_,_=data()
    full=herbal(pp,plants())
    for k in ['F176','F165','F196']:
        p=next(r for r in rows(HERE/'drawings.tsv') if r['id']==k)
        ws=set(map(int,next(r for r in rows(HERE/'contexts.tsv') if r['context']==p['context'])['words'].split()))
        full[k]=select(pp[int(p['scan'])],lambda m:m.word in ws and m.kind=='line')
    full['caption176']=select(pp[179],lambda m:m.word==17995401)
    y=R[1:];x=L+y
    compare=[];control=[];test=[];insert=[];trial=[];extra=[];details=[]
    for mode,style in product(('index','trial'),('strict','tips','pooled')):
        meta=dict(mode=mode,style=style)
        words={k:{encode(u,style) for u in units(ll,mode) if clean(u)} for k,ll in full.items()}
        def combinations1(ll):
            for l in ll:
                v=list(units([l],mode))
                for i,(u,n) in enumerate(zip(v,v[1:])):
                    if clean(u+n):
                        yield encode(u,style),encode(n,style),u+n
        pairs1={k:list(combinations1(ll)) for k,ll in full.items()}
        for rule in ('all','fixed'):
            total={};byword={}
            for k,positions in pairs1.items():
                frames=[];firsts=set()
                for i,(a,b,u) in enumerate(positions):
                    if rule=='fixed' and (len(a)<2 or a not in [x[:n] for n in range(2,8)]):continue
                    if rule=='all' and len(a)<3:continue
                    if len(b)<3 or b not in words['H132']-words['H013']:continue
                    for j in range(i+1,len(positions)):
                        c,d,t=positions[j]
                        if a!=c or len(d)<3 or d not in words['H013']-words['H132']:continue
                        if set(addr(u).split())&set(addr(t).split()):continue
                        frames.append((a,b,d));firsts.add((a,b))
                        if k=='H056':
                            details.append(dict(**meta,rule=rule,common=string(a),wormwood=string(b),persicaria=string(d),
                                 earlier=addr(u),later=addr(t),boxA=boxes(u),boxB=boxes(t)))
                total[k]=firsts
                byword[k]={(a,b) for a,b,u in positions}
            valid=[k for k in h if k not in ('H013','H132')]
            vals=[len(total[a]&byword[b]) for a,b in permutations(valid,2)]
            hits=total['H056']&byword['H070']
            control.append(dict(**meta,rule=rule,base=len(total['H056']),with_lupin=len(hits),trials=len(vals),
                     ge=sum(v>=len(hits) for v in vals),positive=sum(v>0 for v in vals),other_bases=sum(bool(total[k]) for k in valid)))
        follow=set()
        for k in ['H020','H013','H132','H103']:
            for a,b,u in pairs1[k]:
                if a in (R,y,x[4:],x[:4]) or b in (R,y,x[4:],x[:4]):
                    if k=='H020' and a==y:follow.add(b)
                    extra.append(dict(**meta,source=k,a=string(a),b=string(b),**location(u)))
        for k in ['H056','H070','H120','H132','F165','F196','F176','caption176','H087','H103','H020','H013']:
            valid=[w for w in words[k] if len(w)>=3]
            test.append(dict(**meta,source=k,opening=int(L in valid),five=int(y in valid),tail=int(x[4:] in valid),middle=int(x[:4] in valid),
                after=string(sorted(string(w) for w in follow&words[k])),complete=len(valid),first=string(encode(full[k][0][:8],style))))
        print('without ordinary row',[k for k,ll in h.items() if not any(l[0].kind=='line' for l in ll)]) if mode=='index' and style=='strict' else None
        for keys in [('H020','H132','H120'),('F165','F196','H132'),('H020','H132','F165'),('H020','F176'),('H020','caption176')]:
            shared=set.intersection(*(words[k] for k in keys))
            for n in (1,2,3,4):
                terms=sorted(w for w in shared if len(w)>=n)
                compare.append(dict(**meta,places=string(keys),minimum=n,number=len(terms),shared=' | '.join(map(string,terms))))
        for direction in ('forward','reverse'):
            A=(L,('G64',)+L)
            first=defaultdict(list);both=defaultdict(list);contexts=defaultdict(list)
            for ll in pp.values():
                for l in ll:
                    v=list(units([l],mode))
                    if direction=='reverse':v=v[::-1]
                    w=[encode(u,style) if clean(u) else None for u in v]
                    for i in range(1,len(w)-1):
                        before,a,b=w[i-1:i+2]
                        if not before or not a or not b:continue
                        if a==y:
                            contexts[b].append((before,addr(v[i-1]+v[i]+v[i+1])))
                        if a not in A:continue
                        first[before,a,b].append(addr(v[i-1]+v[i]+v[i+1]))
                        if b==y and i+2<len(w) and w[i+2]:
                            both[before,a,w[i+2]].append(addr(v[i-1]+v[i]+v[i+1]+v[i+2]))
            for a in A:
                left={key for key in first if key[1]==a};right={key for key in both if key[1]==a}
                common=left&right
                given={key for key in common if key[-1] in words['H087']}
                insert.append(dict(**meta,order=direction,plantain=string(a),without=len(left),with_five=len(right),same_flanks=len(common),
                    teasel=len(given),ink=' | '.join(first[key][0]+' ; '+both[key][0] for key in sorted(common))))
            for b,entries in contexts.items():
                for a,site in entries:
                    rivals=[(q,t) for q,t in entries if q!=a]
                    trial.append(dict(**meta,order=direction,first=string(a),plantain=int(a in A),last=string(b),
                         alternatives=len(rivals),with_mint=sum(q in words['F196'] for q,t in rivals),ink=site,other=' | '.join(t for q,t in rivals)))
    for f,items in [('substitute',trial),('insert',insert),('transfer-control',control),('predict',test),('surround',extra),('shared',compare)]:
        savefile(f,items)
    savefile('nigella',details,'mode style rule common wormwood persicaria earlier later boxA boxB'.split())
if __name__=='__main__':main()
