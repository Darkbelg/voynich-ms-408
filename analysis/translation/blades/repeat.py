from leek import *
def catalogue(pp):
    selected=chapters(pp)
    owner={m.ink:k for k,ll in selected.items() for l in ll for m in l}
    totals=[];ink=[];pairs=[];freq=[];slots=[]
    B=('G63','G13.2');A=('G13.1','G75')
    for mode in ('index','trial'):
        have=defaultdict(Counter)
        for k,ll in selected.items():
            n=have[k]
            for l in ll:
                z=word(l)
                for name,t in [('caption',F),('opening',milk+F),('dose',A),('after',F+B)]:
                    n[name]+=sum(clean(l[i:i+len(t)]) for i in span(z,t))
            totals.append(dict(mode=mode,entry=k,**{n:have[k][n] for n in ('caption','opening','dose','after')}))
        for s,ll in pp.items():
            previous=[]
            for l in ll:
                z=word(l);v=list(units([l],mode))
                if mode=='index':
                    for i in span(z,F):
                        g=l[i:i+4]
                        ink.append(dict(kind=l[0].kind,entry=owner.get(g[0].ink,''),complete=int(g in v),second=int(len(v)>1 and v[1]==g),
                            before=string(z[max(0,i-3):i]),after=string(z[i+4:i+9]),**location(g)))
                if l[0].kind!='line':
                    previous=[];continue
                if previous and l[0].line==previous[0][0].line+1:
                    for j,(a,b) in enumerate(zip(previous,v)):
                        if len(a)<4 or word(a)!=word(b) or not clean(a+b):continue
                        if j>=min(len(v),len(previous))-1:continue
                        first=previous[j+1];second=v[j+1]
                        x,y=word(first),word(second)
                        trim=lambda u:u[1:] if u[:1]==('G1',) else u
                        common=trim(x)[:-1]==trim(y)[:-1] and len(trim(x))>=2 and x[-1].startswith('G13.') and y[-1].startswith('G13.')
                        pairs.append(dict(mode=mode,slot=j+1,repeat=string(word(a)),entry=owner.get(a[0].ink,''),entry2=owner.get(b[0].ink,''),
                            earlier=addr(a),previous_form=string(x),later_form=string(y),same=int(x==y),bowl=int(common),
                            flanked=int(j>0 and word(v[j-1])==y),**location(b)))
                previous=v
    put('repeated',pairs);put('starred',totals);put('caption',ink)
if __name__=='__main__':catalogue(pages())
