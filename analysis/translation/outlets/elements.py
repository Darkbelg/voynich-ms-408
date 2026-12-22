"""Identify the streams by a contrast independent of picture colour."""
from parallel import *
from itertools import groupby

expected=dict(air={'Gemini','Libra'},water={'Cancer','Scorpio','Pisces'},
              fire={'Aries','Leo','Sagittarius'},earth={'Taurus','Virgo'})
sides=dict(left=[2,3,5,6],right=[3,4,6,8])
def sky(pp):
    rr=list(rows(HERE.parent/'grounding/centres/rings.tsv'))
    signs={int(r['run']):r['sign'] for r in rr}
    panels={'f'+r['folio']:r['sign'] for r in rr}
    register={(int(r['scan']),int(r['segment'])):panels[r['panel']] for r in rows(HERE.parent/'grounding/frequency/sky-register.tsv') if r['section']=='zodiac' and r['site']=='figure'}
    for s in range(127,135):
        for l in pp[s]:
            if l[0].kind=='ring':
                sign=signs[l[0].word]
                assert all(signs[m.word]==sign for m in l)
                yield sign,l
            else:
                for seg,g in groupby(l,key=lambda m:m.seg):
                    yield register.get((s,seg),'unplaced'),list(g)

def compare_sky(pp,caps):
    entries=[];score=[];table=[]
    samples=list(sky(pp))
    for mode in ('index','trial','line'):
        index=defaultdict(list)
        for k,l in samples:
            for g in units([l],mode):
                for size in range(4,9) if mode=='line' else [len(g)]:
                    for i in range(len(g)-size+1):
                        t=g[i:i+size]
                        if ok(t):index[size].append((k,code(t),t))
        for pref in (0,1):
            hit=defaultdict(set)
            for name,key in caps.items():
                target=('G1',)*pref+key
                for sign,form,t in index[len(target)]:
                    d=sum(a!=b for a,b in zip(form,target))
                    if d>1 or (pref and form[0]!='G1'):continue
                    entries.append(dict(mode=mode,prefix=pref,site=name,changes=d,sign=sign,**loc(t)))
                    if sign!='unplaced':
                        for j in range(d,2):hit[name,j].add(sign)
            for j in (0,1):
                for name in sorted(caps):
                    table.append(dict(mode=mode,prefix=pref,changes=j,site=name,signs=string(sorted(hit[name,j]))))
                for side,labels in sides.items():
                    for order in permutations(expected):
                        right=[len(hit[n,j]&expected[k]) for n,k in zip(labels,order)]
                        score.append(dict(mode=mode,prefix=pref,changes=j,side=side,assignment=string(order),target=int(list(order)==list(expected)),
                            counts=string(map(str,right)),at_least_two=sum(i>=2 for i in right),correct=sum(right),wrong=sum(len(hit[n,j]) for n in labels)-sum(right)))
    put('element-ink',entries);put('elements',score);put('signs',table)
def plants_and_pools(pp,cp,caps):
    dr=plants();h=herbal(pp,dr);sample=prepare(pp,cp)
    types={int(r['scan']):r['class'].split('_')[0] for r in rows(HERE/'baths/scans.tsv') if int(r['scan']) in S}
    props={r['property']:{int(i) for i in r if i.isdigit() and r[i]=='attested'} for r in rows(HERE/'properties.tsv')}
    presence=defaultdict(set);counts=Counter();evidence=[];table=[]
    for mode in ('index','trial'):
        words={('G1',)*p+w:(n,p) for n,w in caps.items() for p in (0,1)}
        for id,ll in list(h.items())+[(s,sample[s]) for s in sorted(S)]:
            if id in dr and 'plant' not in dr[id]:continue
            for u in units(ll,mode):
                key=code(u)
                if key not in words or not ok(u):continue
                n,p=words[key];item=dr[id]['plant'] if id in dr else id
                presence[n,p].add(item);counts[n,p,item]+=1
                evidence.append(dict(mode=mode,site=n,prefix=p,source=id,plant=item if id in dr else '',**loc(u)))
        attested={v['plant'] for k,v in dr.items() if k in h and 'plant' in v}
        sets={k:attested&props[k] for k in ('hot','cold','dry','moist','wet habitat','wet ground','water habitat','bath','warm','water','wine','vinegar')}
        sets.update({k:{s for s in S-{139,150} if types[s]==k} for k in sorted(set(types.values()))})
        sets['discovery']={139,150}
        for n,p in product(sorted(caps),(0,1)):
            for category,source in sets.items():
                x=source&presence[n,p]
                table.append(dict(mode=mode,site=n,prefix=p,category=category,eligible=len(source),found=len(x),
                              items=string(map(str,sorted(x))),hits=sum(counts[n,p,i] for i in x)))
        presence.clear();counts.clear()
    put('plant-ink',evidence);put('contrasts',table)
if __name__=='__main__':
    pp=pages();cp=caption_list(pp)
    caps={u[0].seg:code(u) for u in cp[139] if u[0].seg<=8}
    assert caps[3]==M and caps[5]==N and len(caps)==8
    compare_sky(pp,caps);plants_and_pools(pp,cp,caps)
