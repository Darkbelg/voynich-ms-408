from diagram import *
def searchrays(pp):
    outdata=[]
    prior={int(r['scan']) for r in rows(HERE/'doses/positions.tsv')}
    for s,ll in pp.items():
        for j,l in enumerate(ll):
            for i,m in enumerate(l):
                if seq(l[i:i+2],False)!=('G87','G3'):continue
                k=i+2
                while k<len(l) and l[k].base=='G296':k+=1
                end=k
                oval=int(k<len(l) and l[k].base=='G87')
                if oval:end+=1
                if end>=len(l) or l[end].base!='G64':continue
                end+=1
                body=l[i:end]
                if not all(x.certain for x in body):continue
                nxt=l[end] if end<len(l) else None
                close=int(nxt is not None and nxt.certain and nxt.base=='G75')
                z=l[i:end+close]
                a=all(not x.after for x in z[:-1]); b=all(x.trial=='none' for x in z[:-1])
                before=not i or l[i-1].trial!='none'
                after=end+close==len(l) or z[-1].trial!='none'
                outdata.append(dict(scan=s,row=j+1,seg=m.seg,type=m.kind,tip=l[i+1].strict,cups=k-i-2,
                    oval=oval,close=close,following=nxt.strict if nxt else '',strict=' '.join(seq(z)),ink=addr(z),
                    first=m.ink,box=boxes(z),indexed=int(m.before and a and z[-1].after),
                    trial=int(before and b and after),inside_index=int(a),inside_trial=int(b),
                    start=int(i==0),same_segment=int(m.seg==z[-1].seg),
                    dose=int(s in prior),calendar=int(127<=s<=136)))
    out('rays',outdata)
    summary=[]
    for oval in (1,0):
        for close in (1,0):
            for strict in (1,0):
                data=[r for r in outdata if r['oval']==oval and (r['close'] or not close) and (not strict or r['tip']=='G3')]
                for num in sorted({r['cups'] for r in data}):
                    z=[r for r in data if r['cups']==num]
                    summary.append(dict(oval=oval,require_end=close,strict=strict,cups=num,n=len(z),
                        **{k:sum(r[k] for r in z) for k in ('indexed','trial','inside_index','inside_trial','start','same_segment','dose','calendar')},
                        sky_ink=' '.join(str(r['first']) for r in z if 121<=r['scan']<=136)))
    out('rays-counts',summary)
    pairs=[]
    for a,b in itertools.combinations(outdata,2):
        if a['scan']!=b['scan'] or a['oval']!=b['oval'] or b['row']-a['row']>2:continue
        pairs.append(dict(scan=a['scan'],distance=b['row']-a['row'],first=a['first'],second=b['first'],
             oval=a['oval'],closed=a['close']*b['close'],tip1=a['tip'],tip2=b['tip'],cups1=a['cups'],cups2=b['cups'],
             indexed=a['indexed']*b['indexed'],trial=a['trial']*b['trial'],difference=b['cups']-a['cups']))
    out('rays-pairs',pairs)
    print([x for x in pairs if x['oval'] and x['closed'] and x['difference']][:6])
def geometry():
    arches={int(r['arch']):r['fill']=='dotted' for r in rows(HERE/'sets-a/arches126.tsv')}
    assert len(arches)==58 and sum(arches.values())==29
    z=list(rows(HERE/'sets-a/wedges126.tsv'))
    tip=[int(r['first_tip_arch']) for r in z]
    data=[]
    for side in ['between','preceding','following']:
        n=[]
        for i,r in enumerate(z):
            cells=list(map(int,r['arches_in_order'].split(',')))
            assert sum(arches[a] for a in cells)==int(r['dotted_between'])
            if side=='preceding':cells.append(tip[(i+1)%6])
            if side=='following':cells.insert(0,tip[i])
            dots=sum(arches[a] for a in cells)
            n.append((dots,len(cells)-dots,len(cells)))
        for i,counts in enumerate(n):
            prev=n[i-1]
            data.append(dict(rule=side,wedge=i+1,dotted=counts[0],plain=counts[1],all=counts[2],
                dotted_change=counts[0]-prev[0],plain_change=counts[1]-prev[1],total_change=counts[2]-prev[2]))
    out('rays-arches',data)
if __name__=='__main__':searchrays(pages());geometry()
