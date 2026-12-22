"""Paired clauses, requiring nonidentical units and the same break on each page."""
from transfer import *
def matched(ll,mode,style):
    seen=defaultdict(list)
    if mode=='window':
        # Include the longest match, with no arbitrary truncation at 12.
        for l in ll:
            encoded=[(g,i) for i,m in enumerate(l) for g in encode([m],style)]
            z=tuple(g for g,i in encoded)
            for i,(_,a) in enumerate(encoded):
                for j in range(i+5,len(z)+1):
                    u=l[a:encoded[j-1][1]+1]
                    if not clean(u):break
                    seen[(z[i:j],)].append(u)
        return seen
    for l in ll:
        v=list(units([l],mode))
        for i in range(len(v)-1):
            q=tuple(encode(u,style) for u in v[i:i+2])
            u=v[i]+v[i+1]
            if q[0]!=q[1] and len(u)>=5 and clean(u):seen[q].append(u)
    return seen
def main():
    T,B,F=library()
    results=[];occur=[]
    def name(w):return ' / '.join(map(string,w))
    for mode,style in product(('index','trial','window'),styles):
        groups={k:matched(ll,mode,style) for k,ll in T.items() if k.startswith('paragraph') or k[4:] in signs and k.startswith('ring')}
        for tag in accepted:
            A={z:p for p,z in layouts[tag].items()}
            def codes(z,field):return groups['ring'+z if field=='ring' else 'paragraph'+A[z]]
            for field in ('ring','paragraph','both'):
                def pair(a,b):
                    return set.intersection(*(set(codes(z,k)) for z in [a,b] for k in (['ring','paragraph'] if field=='both' else [field])))
                def score(s):return max([sum(map(len,w)) for w in s]+[0]),len(s)
                shared=pair('Leo','Sagittarius')
                value=score(shared)
                control=[score(pair(x,y)) for x,y in combinations(signs,2)]
                meta=dict(orientation=tag,field=field,mode=mode,style=style)
                results.append(dict(**meta,count=len(shared),longest=value[0],ge=sum(x>=value for x in control),trials=len(control),
                    cancer=len(pair('Cancer','Sagittarius')&shared),terms='|'.join(sorted(map(name,shared)))))
                if field=='both':continue
                for q in sorted(shared):
                    for z in signs:
                        for u in codes(z,field).get(q,[]):
                            occur.append(dict(**meta,pattern=name(q),sign=z,**location(u)))
    savefile('nose',results)
    savefile('nose-ink',occur,'orientation field mode style pattern sign scan row ink box actual parts words tentative'.split())
if __name__=='__main__':main()
