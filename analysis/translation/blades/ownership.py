"""Preserve caption sets, sequence and actual text of each prose block."""
from neck import *

def extract(ll,mode,style):
    result=defaultdict(list)
    for l in ll:
        i=0
        for slot,g in enumerate(units([l],mode),1):
            j=i+len(g)
            if len(g)>=4 and clean(g):
                def triple(z):
                    return encode(z,style) if len(z)==3 and clean(z) else ()
                result[encode(g,style)].append((triple(l[max(i-3,0):i]),triple(l[j:j+3]),slot,g))
            i=j
    return result

def outcomes(scans,scores,skip):
    dist={0:1}
    true=0
    for s,blocks in scans.items():
        if s==skip:continue
        sample=scores[s]
        assert len(sample)==len(blocks)
        true+=sample[0]
        temp=Counter()
        for value,times in dist.items():
            for n in sample:temp[value+n]+=times
        dist=temp
    total=sum(dist.values())
    return dict(observed=true,mean=round(sum(n*c for n,c in dist.items())/total,6),max=max(dist),
                rotations=total,as_high=sum(c for n,c in dist.items() if n>=true),
                tail=round(sum(c for n,c in dist.items() if n>=true)/total,6))

def run(pp):
    scans=defaultdict(list)
    shelf=shelves(pp)
    for k,ll in sorted(shelf.items()):
        scans[ll[0][0].scan].append(k)
    targets=defaultdict(dict)
    for t in rows(HERE/'crowns/captions.tsv'):
        if t['mode']!='index' or t['certain']!='1' or t['role']!='mapped' or int(t['length'])<4:continue
        targets[t['assigned']][t['caption']]=t
    stars=chapters(pp)
    starrows=[l for ll in stars.values() for l in ll]
    table=[];found=[];summary=[]
    for mode,style in product(['index','trial'],['tips','strict']):
        other=extract(starrows,mode,style)
        texts={k:extract(ll,mode,style) for k,ll in shelf.items()}
        amounts={key:defaultdict(list) for key in ['local','prev3','next3','second']}
        for s,blocks in scans.items():
            for shift in range(len(blocks)):
                hits=Counter()
                num=0
                for j,k in enumerate(blocks):
                    b=blocks[(j+shift)%len(blocks)]
                    for name,t in targets[k].items():
                        z=tuple(t['code' if style=='tips' else 'actual'].split())
                        num+=1
                        if z not in texts[b]:continue
                        hits['local']+=1
                        record=Counter()
                        for m,n,idx,g in texts[b][z]:
                            prev=[v for x,y,q,v in other[z] if m and m==x]
                            after=[v for x,y,q,v in other[z] if n and n==y]
                            second=[v for x,y,q,v in other[z] if q==idx==2]
                            record.update(dict(prev3=bool(prev),next3=bool(after),second=bool(second)))
                            def ids(items):return ' / '.join(addr(v) for v in items)
                            found.append(dict(mode=mode,style=style,shift=shift,label=name,assigned=k,actual_block=b,
                                              slot=idx,star_before=ids(prev),star_after=ids(after),star_second=ids(second),**location(g)))
                        hits.update(k for k in record if record[k])
                table.append(dict(mode=mode,style=style,scan=s,blocks=string(blocks),shift=shift,eligible=num,**{k:hits[k] for k in amounts}))
                for key in amounts:amounts[key][s].append(hits[key])
        for key,d in amounts.items():
            for skip in [None,163]:
                summary.append(dict(mode=mode,style=style,test=key,without=skip or '',**outcomes(scans,d,skip)))
    put('rotations',table);put('local-ink',found);put('ownership',summary)
if __name__=='__main__':run(pages())
