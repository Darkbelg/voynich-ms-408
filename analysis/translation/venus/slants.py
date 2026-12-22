from common import *
from orders import whole
def change(l,strict,n):
    return tuple(m.strict if strict and n==0 else 'G13.'+str(int(m.strict[4])+n)+(m.strict[5:] if strict else '') if m.base=='G13' else m.strict if strict else m.base for m in l)
def main():
    pp=pages()
    stars={(int(r['scan']),j):r['start'] for r in rows(HERE/'formulas/stars.tsv') if r['rule']=='group' and r['pooled']=='0' for j in range(int(r['start']),int(r['end'])+1)}
    sign={int(r['run']):r['sign']+' '+r['band'] for r in rows(HERE.parent/'grounding/centres/rings.tsv')}
    labels=[l for ll in pp.values() for l in ll if l[0].kind=='label' and len(l)>=3 and clean(l) and any(m.base=='G13' for m in l)]
    ids=dict(zip(spots[121],order))
    matches=[];test=[];controls=[];pairhits=[];source=[]
    for strict in (1,0):
        names={};by=defaultdict(list)
        for l in labels:
            w=change(l,strict,1)
            lab=ids.get(l[0].line,'') if l[0].scan==121 else ''
            if lab:names[w]=lab
            by[w].append(addr(l))
            source.append(dict(strict=strict,name=lab,prediction=string(w),**location(l)))
        lengths=sorted(set(map(len,by)))
        tables=defaultdict(list)
        for s,ll in pp.items():
            for n,l in enumerate(ll):
                entry=stars.get((s,l[0].line),'')
                text=change(l,strict,0)
                for i in range(len(l)):
                    for j in lengths:
                        if i+j>len(l):break
                        q=text[i:i+j]
                        if q not in by:continue
                        if not entry and q not in names:continue
                        u=l[i:i+j]
                        if not clean(u):continue
                        k=dict(strict=strict,name=names.get(q,''),query=string(q),entry=entry,
                            zone=sign.get(u[0].word,''),kind=l[0].kind,**location(u),
                            before=string(seq(l[max(0,i-5):i])),after=string(seq(l[i+j:i+j+5])),
                            unit=whole(l,i,i+j,'index'),trial=whole(l,i,i+j,'trial'),left=i,right=len(l)-i-j)
                        matches.append(k)
                        tables[q].append(k)
        for q,p in names.items():
            hits=tables[q]
            test.append(dict(strict=strict,prediction=string(q),name=p,book=len(hits),
                stars=sum(bool(r['entry']) for r in hits),starred_units=sum(bool(r['entry']) and r['unit'] for r in hits),
                zodiac=string(r['zone'] for r in hits if r['zone']),scans=string(str(r['scan']) for r in hits)))
        for unit in ('all','unit','trial'):
            for scope in ('all','outside191'):
                valid={q:[r for r in results if r['entry'] and (scope=='all' or r['scan']!=191) and (unit=='all' or r[unit])] for q,results in tables.items()}
                valid={q:r for q,r in valid.items() if r}
                close=same=0
                for a,b in combinations(valid,2):
                    pairs=[(x,y) for x in valid[a] for y in valid[b] if x['scan']==y['scan'] and abs(x['row']-y['row'])<=3 and not set(x['ink'].split())&set(y['ink'].split())]
                    close+=bool(pairs)
                    same+=any(x['entry']==y['entry'] for x,y in pairs)
                    for x,y in pairs:
                        pairhits.append(dict(strict=strict,unit=unit,scope=scope,a=x['query'],b=y['query'],scan=x['scan'],
                                  rows=str(x['row'])+' '+str(y['row']),entry1=x['entry'],entry2=y['entry'],ink1=x['ink'],ink2=y['ink']))
                controls.append(dict(strict=strict,unit=unit,scope=scope,labels=len(labels),distinct=len(by),hitting=len(valid),
                   eligible_pairs=len(valid)*(len(valid)-1)//2,close=close,same_entry=same))
    for k,data in [('slants',test),('slants-ink',matches),('slants-pairs',pairhits),('slants-summary',controls),('slants-labels',source)]:
        save(D/(k+'.tsv'),data)
if __name__=='__main__':main()
