"""Paired star names on the rays of f67v. Keep whole G13 and both sets of divisions."""
from diagram import *

def pieces(line,mode,kind):
    ws=list(units([line],mode))
    if kind=='split':
        for k in range(2,len(ws[0])-1):
            yield ws[0][:k],ws[0][k:]
    else:
        for i,(l,r) in enumerate(zip(ws,ws[1:])):
            if kind=='initial' and i:break
            if min(len(l),len(r))>=2:
                yield l,r
def matches(pp):
    rings=list(rows(ROOT/'analysis/grounding/centres/rings.tsv'))
    sign={int(r['run']):r['sign'] for r in rings}
    panels={'f'+r['folio']:r['sign'] for r in rings}
    labels={(int(r['scan']),int(r['seg'])):panels[r['panel']] for r in rows(D/'zodiac.tsv') if r['panel']}
    rays=list(segments(pp,122))
    sites=[];totals=[];outcomes=[]
    for mode,st in itertools.product(('index','trial'),(1,0)):
        index={k:defaultdict(lambda:defaultdict(list)) for k in ['bands','figures']}
        for s in range(127,135):
            for line in pp[s]:
                for z in units([line],mode):
                    if len(z)<2 or not all(m.certain for m in z):continue
                    if z[0].word in sign:
                        field='bands'
                        key=sign[z[0].word]
                        assert all(sign[m.word]==key for m in z)
                    elif (s,z[0].seg) in labels:
                        field='figures'
                        key=labels[s,z[0].seg]
                        assert all(labels.get((s,m.seg))==key for m in z)
                    else:continue
                    index[field][seq(z,st)][key].append(addr(z))
        for kind in ('initial','any','split'):
            words=defaultdict(list)
            for i,l in enumerate(rays):
                for a,b in pieces(l,mode,kind):
                    if all(m.certain for m in a+b):words[i].append((a,b))
            for field,db in index.items():
                results=defaultdict(Counter)
                for i,j in itertools.permutations(range(17),2):
                    dist=min((j-i)%17,(i-j)%17)
                    for (a,b),(c,d) in itertools.product(words[i],words[j]):
                        q,r=seq(b,st),seq(d,st)
                        if seq(a,st)!=seq(c,st) or q==r:continue
                        first,second=db[q],db[r]
                        hit='Leo' in first and 'Scorpio' in second
                        others={(x,y) for x in first for y in second if x!=y}
                        code=dict(mode=mode,strict=st,kind=kind,field=field,steps=dist)
                        sites.append(dict(**code,ray=i+1,other=j+1,ink=addr(a+b),box=boxes(a+b),
                            ink2=addr(c+d),box2=boxes(c+d),heart=' '.join(seq(a,st)),leo=' '.join(q),scorpio=' '.join(r),
                            left=' '.join(sorted(first)),right=' '.join(sorted(second)),hit=int(hit),
                            unique=int(hit and len(first)==len(second)==1),
                            lion_sites=' | '.join(first.get('Leo',[])),scorpion_sites=' | '.join(second.get('Scorpio',[]))))
                        t=results[dist]
                        t['forms']+=1
                        t['hit']+=int(hit)
                        t['unique']+=int(hit and len(first)==len(second)==1)
                        for x,y in sorted(others):
                            outcomes.append(dict(**code,ray=i+1,other=j+1,left=x,right=y,
                                                 unique=int(len(first)==len(second)==1)))
                for dist in range(1,9):
                    freq=results[dist]
                    totals.append(dict(mode=mode,strict=st,kind=kind,field=field,steps=dist,
                                       **{k:freq[k] for k in ('forms','hit','unique')}))
    out('heart',totals);out('heart-pairs',sites)
    out('heart-signs',outcomes,['mode','strict','kind','field','steps','ray','other','left','right','unique'])
if __name__=='__main__':matches(pages())
