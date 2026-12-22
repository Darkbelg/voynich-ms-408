"""What else follows or precedes the proposed juice term?"""
from juice import *
def main():
    pp=pages()
    h=herbal(pp,plants())
    mapping={id(m):k for k in h_context() for l in h[k] for m in l}
    ss={}
    for x in rows(HERE/'formulas/stars.tsv'):
        if x['rule']=='group' and x['pooled']=='0':
            for j in range(int(x['start']),int(x['end'])+1):ss[int(x['scan']),j]=x['scan']+'-'+x['start']
    measures=[];sequences=[];slots=[]
    for mode,strict in product(('index','trial'),(1,0)):
        ring=('G87','G3a','G13.2') if strict else ('G87','G3','G13')
        forms0={'long':a,'short':b,'ring':ring,'poppy':forms['poppy']}
        lines=[];where=defaultdict(list);fwd=Counter();rev=Counter()
        for s,ll in pp.items():
            for l in ll:
                if not l or l[0].kind!='line':continue
                u=list(units([l],mode))
                z=[seq(v,strict) if all(m.certain for m in v) else () for v in u]
                tag='herbal' if id(l[0]) in mapping else 'stars' if (s,l[0].line) in ss else 'other'
                for j,(x,y) in enumerate(zip(z,z[1:])):
                    if not x or not y:continue
                    where[tag,j].append((x,y))
                    if y==Y:fwd[x]+=1
                    if x==Y:rev[y]+=1
                lines.append((s,l[0].line,tag,u,z))
        for k in range(12):
            sub=[y for _,_,_,_,z in lines for y in z[k:k+1] if y]
            slots.append(dict(mode=mode,strict=strict,slot=k+1,n=len(sub),target=sub.count(Y),rate=round(sub.count(Y)/len(sub),6)))
        for key,q in forms0.items():
            for inverse in (0,1):
                pair=(Y,q) if inverse else (q,Y)
                cnt=sum(x==pair[0] and y==pair[1] for vec in where.values() for x,y in vec)
                null=sum(sum(v==pair[0] for v,w in vec)*sum(w==pair[1] for v,w in vec)/len(vec) for vec in where.values())
                measures.append(dict(mode=mode,strict=strict,candidate=key,juice_first=inverse,observed=cnt,slot_expected=round(null,4),
                    other_three=sum(n>=cnt for p,n in (rev if inverse else fwd).items() if len(p)==3 and p!=q and n),
                    distinct_three=sum(len(p)==3 and p!=q for p in (rev if inverse else fwd))))
                for s,t,tag,u,z in lines:
                    for j in range(len(u)-1):
                        if (z[j],z[j+1])!=pair:continue
                        if inverse:
                            pos=[v for v in range(j+2,min(len(z)-1,j+5)) if z[v]==Y and z[v+1] and z[v+1]!=q]
                        else:
                            pos=[v for v in range(j+3,min(len(z),j+6)) if z[v]==Y and z[v-1] and z[v-1]!=q]
                        right=pos[0]+(2 if inverse else 1) if pos else j+2
                        mm=[m for unit in u[j:right] for m in unit]
                        sequences.append(dict(mode=mode,strict=strict,candidate=key,juice_first=inverse,scan=s,line=t,context=mapping.get(id(u[j][0]),ss.get((s,t),'')),
                            slot=j+1,repeat=int(bool(pos)),immediate=int(bool(pos) and pos[0]==j+(2 if inverse else 3)),ink=addr(mm),box=boxes(mm),
                            codes=' / '.join(' '.join(q) for q in z[j:right])))
    output('repeat-scores',measures)
    output('repeat-locations',sequences)
    output('repeat-slots',slots)
if __name__=='__main__':main()
