from read import *

def ident():
    T,B,F=list_boxes()
    ref=['face'+p for p in sectors]+[str(s)+p for s in [121,130] for p in P]
    order=[];herb=[];details=[];positions=[];out=[]
    for style in styles:
        Q={k:defaultdict(set) for k in ref}
        for k in ref:
            for m,w in queries(T[k][0],style):Q[k][m].add(w)
        wanted=set.union(*(ws for x in Q.values() for ws in x.values()))
        seen=defaultdict(set)
        for k,ll in T.items():
            if k in ref or k.startswith('paragraph'):continue
            if k.startswith(('ring','sheet')) and k[4 if k.startswith('ring') else 5:] in signs:continue
            for w,u,i,full in matches(ll,style,wanted):
                if not k.startswith('label') or full:seen[k].add(w)
                details.append(dict(style=style,query=string(w),offset=i,entire=full,**coord(k,u,style)))
        for fk in ('ring','sheet'):
            for z in signs:seen[fk+z]=set.union(*(seen[fk+k] for k,n in F.items() if z==n))
        for mode in ('full','index','trial','start','end'):
            meta=dict(style=style,mode=mode)
            plant={}
            for n,ids in B.items():
                for unit in ('caption','panel'):
                    plant[n,unit]=set.intersection(*(seen['label'+k] if unit=='caption' and 'label'+k in T else seen[k] for k in ids))
            for k in ref:
                for n,ids in B.items():
                    for unit in ('caption','panel'):
                        w=Q[k][mode]&plant[n,unit]
                        if w:herb.append(dict(**meta,source=k,plant=n,scope=unit,required=string(ids),terms='|'.join(sorted(map(string,w)))))
            for tag,A in layouts.items():
                opt=dict(**meta,orientation=tag,domicile=int(tag in accepted))
                for fk in ['ring','sheet']:
                    hits=[]
                    for p,z in A.items():
                        if z not in signs:continue
                        k='face'+p; w=Q[k][mode]&seen[fk+z]
                        if w:
                            hits.append(z)
                            positions.append(dict(**opt,scope=fk,source=k,sign=z,terms='|'.join(sorted(map(string,w))),
                                sheets=string(f for f,b in F.items() if b==z and w&seen[fk+f])))
                    order.append(dict(**opt,scope=fk,n=len(hits),hits=string(hits)))
                for src in (['face','121','130'] if tag in accepted else ['face']):
                    for unit in ('caption','panel'):
                        joint=[];good=[]
                        for p,z in A.items():
                            if src!='face' and p not in P:continue
                            d=z if src=='face' else owner[z]
                            if d not in BODY:continue
                            n=BODY[d]
                            w=plant[n,unit]&Q[src+p][mode]
                            if w:good.append(d)
                            if w&seen['ring'+z]:joint.append(d)
                        out.append(dict(**opt,source=src,scope=unit,direct=sum(z in primary for z in good),
                            all=len(good),hits=string(good),ring=string(joint)))
    for r in order:
        ctrl=[v for v in order if all(r[x]==v[x] for x in ('style','mode','scope'))]
        r['ge']=sum(v['n']>=r['n'] for v in ctrl)
    savefile('sky',order);savefile('plants',out)
    savefile('sky-matches',positions,'style mode orientation domicile scope source sign terms sheets'.split())
    savefile('herb-matches',herb,'style mode source plant scope required terms'.split())
    savefile('matches',details)
if __name__=='__main__':ident()
