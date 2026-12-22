"""One assignment for each repeated plant, both orientations in every control."""
from read import *
from dataclasses import replace
from itertools import permutations
from orders import whole
def alternative(l):
    changes={r['ink']:r['proposed'] for r in rows(D/'changes.tsv')}
    out=[]
    for m in l:
        key=str(m.ink)
        if key in changes:
            c=changes[key]
            out.append(replace(m,strict=c,base=c))
        else:out.append(m)
        if key+'+' in changes:
            assert m.ink==121105005 and not m.after
            c=changes[key+'+']
            out.append(replace(m,base=c,strict=c,part=2,box=[3821,1877,3843,1926],before=False))
    return out
def terms(ll,mode,style):
    result=defaultdict(list)
    for l in ll:
        if mode in ('index','trial'):
            for u in units([l],mode):
                if len(u)>=3 and clean(u):result[encode(u,style)].append(u)
        else:
            c=[(g,i) for i,m in enumerate(l) for g in encode([m],style)]
            v=tuple(g for g,i in c)
            for i,(_,a) in enumerate(c):
                for j in range(i+4,min(len(v),i+12)+1):
                    u=l[a:c[j-1][1]+1]
                    if clean(u):result[v[i:j]].append(u)
    return result
def statistics(meta,table,members):
    for scope in ['direct','broader']:
        bodies=[z for z in members if z in BODY and (scope=='broader' or z in primary)]
        ids=list(dict.fromkeys(BODY[z] for z in bodies))
        opts=[{b for b in bodies if p in table[b]} for p in ids]
        # Distinguish assignments of plants, not the signs that share one name.
        ab=[{z for z in bodies if BODY[z]==n} for n in ids]
        R=[[int(bool(set(a)&b)) for b in opts] for a in ab]
        obs=sum(row[i] for i,row in enumerate(R))
        if obs:
            hist=Counter(sum(row[i] for row,i in zip(R,q)) for q in permutations(range(len(ids))))
        else:
            import math
            hist={0:math.factorial(len(ids))} if not any(map(any,R)) else Counter(sum(row[i] for row,i in zip(R,q)) for q in permutations(range(len(ids))))
        matches=[b for b in bodies if BODY[b] in table[b]]
        yield dict(**meta,scope=scope,names=len(ids),score=obs,passed=string(matches),trials=sum(hist.values()),
            ge=sum(v for k,v in hist.items() if k>=obs),best=max(hist))
def main():
    T,B,F=list_boxes()
    sheets={k for k in T if k.startswith(('ring','sheet')) and k[4 if k.startswith('ring') else 5:] in signs}
    source=[*('face'+p for p in sectors),*(s+p for s in ['121','130'] for p in P)]
    result=[];alignment=[];observed=[];vocab=[];joint=[];details=[];partner=[];twice=[]
    for style in styles:
        for edition in ('book','review'):
            sent={k:(alternative(T[k][0]) if edition=='review' else T[k][0]) for k in source}
            W={k:encode(l,style) for k,l in sent.items() if clean(l)}
            wanted=set(W.values());cache=defaultdict(lambda:defaultdict(set))
            if style=='strict':vocab.extend(dict(edition=edition,source=k,code=string(w)) for k,w in W.items())
            for k,ll in T.items():
                if k not in sheets and not k.startswith(('F','H','label')):continue
                for w,u,i,entire in matches(ll,style,wanted):
                    if k.startswith('label') and not entire:continue
                    l=next(l for l in ll if u[0] in l)
                    x=l.index(u[0]);y=x+len(u)
                    src=[s for s,q in W.items() if w==q]
                    for mode in ('index','trial','window'):
                        if mode!='window' and (not whole(l,x,y,mode) or w!=encode(u,style)):continue
                        cache[k,mode][w].update(src)
                    if edition=='review':
                        observed.append(dict(style=style,source=string(src),query=string(w),entire=entire,**coord(k,u,style)))
            for mode in ('index','trial','window'):
                meta=dict(edition=edition,style=style,mode=mode)
                for unit in ('caption','panel'):
                    def scope(k):return 'label'+k if unit=='caption' and 'label'+k in T else k
                    available={n:set.intersection(*(set(cache[scope(k),mode]) for k in ks)) for n,ks in B.items()}
                    several=defaultdict(set)
                    for tag,A in layouts.items():
                        assign=defaultdict(set)
                        for p,z in A.items():
                            q=W.get('face'+p)
                            assign[z]={n for n,works in available.items() if q in works}
                        for z in BODY:
                            if tag in accepted and z in Z:several[z].update(assign[z])
                        if tag in accepted:
                            for src in ('121','130'):
                                table=defaultdict(set)
                                for p in P:
                                    body=owner[A[p]]
                                    table[body]={n for n,works in available.items() if W.get(src+p) in works}
                                result.extend(statistics(dict(**meta,unit=unit,orientation=tag,area=src),table,P))
                        sky={kind:string(z for p,z in A.items() if z in signs and W.get('face'+p) in cache[kind+z,mode]) for kind in ('ring','sheet')}
                        alignment.append(dict(**meta,unit=unit,orientation=tag,
                          hits=string(z for z in Z if z in BODY and BODY[z] in assign[z]),
                          direct=string(z for z in Z if z in primary and BODY[z] in assign[z]),**sky))
                        if tag in accepted:result.extend(statistics(dict(**meta,unit=unit,orientation=tag,area='face'),assign,Z))
                    result.extend(statistics(dict(**meta,unit=unit,orientation='either',area='face'),several,Z))
        for mode in ['index','trial','window']:
            groups={k:terms(ll,mode,style) for k,ll in T.items() if k in sheets or k.startswith(('H','F','label','paragraph','face','121'))}
            sets={k:set(v) for k,v in groups.items()}
            for unit in ('caption','panel'):
                def scope(k):return 'label'+k if unit=='caption' and 'label'+k in T else k
                used={n:set.intersection(*(sets[scope(k)] for k in ks)) for n,ks in B.items()}
                for fk in ['ring','sheet']:
                    meta=dict(unit=unit,style=style,mode=mode,area=fk)
                    for tag,A in layouts.items():
                        assign=defaultdict(set)
                        for p,z in A.items():
                            if z not in BODY or z not in signs:continue
                            ss=sets[fk+z];ps=sets['paragraph'+p]
                            for n,works in used.items():
                                both=works&ss;extra=both&ps
                                if extra:assign[z].add(n)
                                if n!=BODY[z]:continue
                                joint.append(dict(**meta,orientation=tag,sign=z,plant=n,common=len(both),para=len(extra),inside=len(both&sets['face'+p]),
                                    joint='|'.join(sorted(map(string,extra))),terms='|'.join(sorted(map(string,both)))))
                                if tag in accepted and extra:
                                    for q in sorted(extra):
                                        for k in [*(scope(x) for x in B[n]),fk+z,'paragraph'+p]:
                                            for u in groups[k][q]:
                                                details.append(dict(**meta,orientation=tag,sign=z,plant=n,query=string(q),**coord(k,u,style)))
                        if tag in accepted:partner.extend(statistics(dict(**meta,orientation=tag),assign,signs))
                    for first,second,n,planet in [('Taurus','Gemini','2','Venus'),('Cancer','Sagittarius','48',''),('Libra','Jupiter','64','Mercury')]:
                        for tag in accepted:
                            A=layouts[tag]
                            def lookup(z):
                                return next(p for p in sectors if (z in Z and A[p]==z) or (z in P and p in P and owner[A[p]]==z))
                            def sky(z):
                                return sets[fk+z] if z in signs else sets['121'+lookup(z)]
                            def paragraph(z):return sets['paragraph'+lookup(z)]
                            def pair(a,b):
                                jointly=used[n]&sky(a)&sky(b)
                                prose=used[n]&paragraph(a)&paragraph(b)
                                return jointly,prose
                            ss,ps=pair(first,second)
                            q=list(combinations(signs,2)) if second in Z else list(product(signs,P))
                            controls=[pair(a,b) for a,b in q]
                            plus=sets['121'+lookup(planet)]|paragraph(planet) if planet else set()
                            twice.append(dict(**meta,orientation=tag,first=first,second=second,plant=n,planet=planet,
                               n=len(ss),ge=sum(len(a)>=len(ss) for a,b in controls),paragraphs=len(ps),pge=sum(len(b)>=len(ps) for a,b in controls),
                               trials=len(controls),sky='|'.join(sorted(map(string,ss))),prose='|'.join(sorted(map(string,ps))),
                               also='|'.join(sorted(map(string,(ss|ps)&plus)))))
    for f,v in [('revised',vocab),('revised-sites',observed),('assignments',result),('angles',alignment),('joint',joint),('partners',partner),('repeat',twice)]:
        savefile(f,v)
    savefile('joint-ink',details,'unit style mode area orientation sign plant query place code scan row ink box actual parts words tentative'.split())
if __name__=='__main__':main()
