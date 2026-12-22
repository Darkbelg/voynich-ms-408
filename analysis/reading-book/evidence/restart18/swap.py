from .base import *
A='G2 G87 G54'.split()
B='G64 G57+G8+G8+G9'.split()
def main():
    ps=edition()
    code=[]
    windows=[]
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line':continue
            u=r.sites
            w=[full(a) for a in u]
            def interval(i):
                if i==0 or i>=len(u):return 'edge'
                return gap(u[i-1],u[i]) if u[i-1].seg==u[i].seg else 'join'
            for i in range(len(u)-4):
                z=w[i:i+5]
                q=u[i:i+5]
                d=[interval(j) for j in range(i,i+6)]
                if all(a.codes for a in q) and 'join' not in d[1:-1]:
                    windows.append((s,z,q,d[1:-1]))
                for order,family,k in [('AB',A+B,3),('BA',B+A,2)]:
                    if z.count('?')>1 or any(x!='?' and x!=y for x,y in zip(z,family)):continue
                    a=q[k-1]
                    j=z.index('?') if '?' in z else None
                    mark=dict(scan=s,folio=p['label'],band=panel(s),row=r.n,order=order,first=q[0].ink,cut=a.ink,last=q[-1].ink,box=box(q),inks=text([str(x.ink) for x in q]),
                        question=q[j].ink if j!=None else '',predicted=family[j] if j!=None else '',doubt=int(not eligible(r,p) or not all(a.codes or full(a)=='?' for a in q)),
                        left=w[i-1] if i else '',right=w[i+5] if i+5<len(w) else '',gaps=text(list(map(str,d))),middle=d[k],decision=p['evidence'][a.idx][0],
                        clean=int(all(isinstance(x,int) for x in d[1:-1])),
                        outside=sum(isinstance(x,int) and x>=15 for x in [d[0],d[5]]),
                        edges=sum(isinstance(x,int) for x in [d[0],d[5]]))
                    mark['wins']=int(d[k]>max(d[1:k]+d[k+1:-1])) if mark['clean'] else ''
                    code.append(mark)
    write(OUT/'family.tsv',code)
    ctrl=[]
    for order,z,k in [('AB',A+B,3),('BA',B+A,2)]:
        for mask in ['all','reserve','rest']:
            cases=[t for t in code if t['order']==order and not t['question'] and not t['doubt'] and t['clean'] and (mask=='all' or (t['band']==0)==(mask=='reserve'))]
            others=[d for s,w,q,d in windows if w!=z and w[k-1:k+1]==z[k-1:k+1] and (mask=='all' or (panel(s)==0)==(mask=='reserve'))]
            ctrl.append(dict(order=order,sample=mask,n=len(cases),largest=sum(t['wins'] for t in cases),wide=sum(t['middle']>=15 for t in cases),dots=sum(t['decision']=='space' for t in cases),closed=sum(t['edges']==2 for t in cases),both=sum(t['outside']==2 for t in cases),control=len(others),clargest=sum(d[k-1]>max(d[:k-1]+d[k:]) for d in others),cwide=sum(d[k-1]>=15 for d in others)))
    write(OUT/'family-scores.tsv',ctrl)
    guesses=[]
    by={a.ink:a for rr in rows(ps).values() for r in rr for a in r.sites}
    for t in code:
        if not t['question']:continue
        seq=A+B if t['order']=='AB' else B+A
        j=t['inks'].split().index(str(t['question']))
        size=lambda a:(a.box[2]-a.box[0],a.box[3]-a.box[1])
        x,y=size(by[t['question']])
        for method in ('known','near','size','near_size'):
            votes=Counter()
            for s,z,q,d in windows:
                if panel(s) in {t['band'],0}:continue
                if method=='known' and z[:j]+z[j+1:]!=seq[:j]+seq[j+1:]:continue
                if 'near' in method and any(z[h]!=seq[h] for h in sorted([a for a in range(5) if a!=j],key=lambda a:abs(j-a))[:2]):continue
                a,b=size(q[j])
                if 'size' in method and max(abs(x-a),abs(y-b))>10:continue
                votes[z[j]]+=1
            guesses.append(dict(ink=t['question'],expected=t['predicted'],method=method,total=votes.total(),support=votes[seq[j]],other=' '.join(k+'='+str(v) for k,v in votes.most_common(5))))
    write(OUT/'family-guesses.tsv',guesses)
if __name__=='__main__':main()
