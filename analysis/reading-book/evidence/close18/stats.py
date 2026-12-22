from .score import *
def average(z):return round(mean(z),6)
def wins(vals):
    return sum(int(x>0) for x in vals),sum(int(x==0) for x in vals),sum(int(x<0) for x in vals)
def agg(z,k):
    by=defaultdict(list)
    for t in z:
        v=float(t[k]);by[t['scan']].append((v>0)+.5*(v==0))
    return average(map(mean,by.values()))
def main():
    stats=[]; pairs=[]; lines=[]
    for mode in ('book','px'):
        data=list(table(O/(mode+'-trials.tsv')))
        comp=list(table(O/(mode+'-pairs.tsv')))
        for role in ('end','wrap','simend','simwrap'):
            for stage in ('dev','reserve'):
                def keep(t):return t['kind']==role and (t['band']=='0')==(stage=='reserve')
                info=dict(mode=mode,stage=stage,kind=role)
                a=[t for t in data if keep(t)]
                b=[t for t in comp if keep(t)]
                for given in (0,1):
                    z=[t for t in a if int(t['known'])==given]
                    for s,h in [('all',z),('new',[t for t in z if t['exact']=='0']),('plain',[t for t in z if t['packet']=='' and t['bases']=='0']),('strong',[t for t in z if t['grade']=='strong'])]:
                        if not h:continue
                        v=[t for t in h if t['available']=='1']
                        r=dict(info,given=given,subset=s,targets=len(h),scans=len({t['scan'] for t in h}),available=len(v),
                             exact=sum(int(t['exact'])>0 for t in h),sameRole=sum(int(t['exact_role'])>0 for t in h),
                             ends=sum(int(t['ends'])>0 for t in h),endRole=sum(int(t['ends_role'])>0 for t in h))
                        for m in METHODS:
                            r[m]=round(sum(float(t[m]) for t in h),3)
                            r[m+'_log']=average(float(t[m+'_log']) for t in v) if v else ''
                        stats.append(r)
                for s,h in [('all',b),('width',[t for t in b if t['width']=='1']),('same',[t for t in b if t['same']=='1']),('different',[t for t in b if t['echo']=='0']),('both',[t for t in b if t['same']==t['width']=='1']),('equalA',[t for t in b if t['sameA']=='1'])]:
                    if not h:continue
                    for k in ('overlap','neighbor','joint','across','blind'):
                        w,tie,l=wins([float(t[k]) for t in h])
                        pairs.append(dict(info,subset=s,method=k,n=len(h),scans=len({t['scan'] for t in h}),wins=w,ties=tie,losses=l,score=round((w+tie/2)/len(h),6),byScan=agg(h,k)))
                for t in a:
                    if t['known']=='1' or float(t['role'])==float(t['joint']):continue
                    lines.append(t)
    write(O/'scores.tsv',stats);write(O/'exchange.tsv',pairs);write(O/'changes.tsv',lines)
if __name__=='__main__':main()
