from stations import *
def signed():
    for source,path,start,stop in (('India','a/stations','healing','good_for'),('Pliny','a/pliny','healing','good_for'),
                 ('Agrippa','b/matrix','good_day',None),('Kankaf','d/stations','medicine','nativity_english'),
                 ('Ibn Qutayba','c/stations','stars','feature'),('Ibn Qutayba','c/stations','naw_first','naw_other')):
        r=list(rows(HERE/f'stations-{path}.tsv'))
        assert len(r)==28
        assert [int(x.get('slot',x.get('station'))) for x in r]==list(range(1,29))
        keys=list(r[0])
        for k in keys[keys.index(start):keys.index(stop) if stop else None]:
            values=[None if x[k] in ('?','.','','ref','split','comparison','except') else x[k] for x in r]
            yield source,k,values
def consistency():
    records=[];scores=[]
    for source,k,v in signed():
        for alt,a,g in (('book',A,E),('older',A,(6,10,19)),('omit20',A[:2],E),('older_omit20',A[:2],(6,10,19))):
            observed=[]
            for start,d,o in orbit():
                vals=[[v[o[i]-1] for i in p] for p in (C,g,a,B)]
                c,e,x,y=vals
                equal=same(x) and same(y)
                training=int(same(c))+int(same(e))
                med=dict(source=source,key=k,alt=alt,start=start,step=d,C=display(c),E=display(e),
                         train=training,A=display(x),B=display(y),
                         sameA=int(same(x)),sameB=int(same(y)),both=int(equal),
                         opposite=int(equal and x[0]!=y[0]),five=sum(t=='4' for t in x)+sum(t=='5' for t in y))
                observed.append(med)
            top=max(r['train'] for r in observed)
            best=[r for r in observed if r['train']==top]
            scores.append(dict(source=source,key=k,alt=alt,known=sum(t!=None for t in v),best=top,selected=len(best),
                both_selected=sum(r['both'] for r in best),opposite_selected=sum(r['opposite'] for r in best),
                **{n:sum(r[n] for r in observed) for n in ('both','opposite','sameA','sameB')}))
            records.extend(observed)
    out('all-acts',records)
    out('checks',scores)
    print([x for x in scores if x['opposite']][:6])
def compare(z):
    data=[];pieces=[]
    for start,d,o in orbit():
        at=inverse(o)
        def w(s):return z[at[s]-1]
        q=compound(w(9),w(10),w(19))
        t=compound(w(14),w(27),w(12))
        rec=dict(start=start,step=d,Pliny=len(q),both=int(bool(t and q)),birth=sum(a for s,a in q),
          Kankaf=len(t),bath=sum(a for s,a in t),slots=display([at[k] for k in (14,27,12)]),parts=' | '.join(s for s,a in t))
        data.append(rec)
        for k,pos,cc in (('Pliny',(9,10,19),q),('Kankaf',(14,27,12),t)):
            for pair,full in cc:
                if not full:continue
                l,r=[tuple(s.split()) for s in pair.split(' / ')]
                places=[at[i] for i in pos]
                mm=w(pos[-1])
                pieces.append(dict(source=k,start=start,step=d,slots=display(places),first=' '.join(l),second=' '.join(r),
                    compound=' '.join(mm),left_first=int(l+r==mm),
                    first_elsewhere=display([o[i] for i,m in enumerate(z,1) if l in slices(m) and o[i] not in pos]),
                    second_elsewhere=display([o[i] for i,m in enumerate(z,1) if r in slices(m) and o[i] not in pos]),
                    same=display([o[i] for i,m in enumerate(z,1) if mm==m and o[i] not in pos])))
    out('combined',data)
    out('divided',pieces)
if __name__=='__main__':
    consistency();compare(material(pages()))
