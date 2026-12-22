from .base import *
def main():
    data=list(table(OUT/'predictions.tsv'))
    check={(t['mode'],t['first']):t for t in table(OUT/'swaps/reserve.tsv')}
    for t in data:
        if t['band']!='0':continue
        u=check.pop((t['mode'],t['first']))
        for k in ('pool','available','row','scan','last','head'):assert u[k]==t[k]
        for x,y in [('base','freq'),('flank','flank'),('opening','own')]:
            assert float(u[x])==float(t[y]),(u,t)
            if t['available']=='1':
                assert abs(float(u[x+'_log2'])-float(t[y+'_log']))<1e-7
    assert not check
    scores=[]
    def report(g,scope):
        if not g:return
        out=dict(cuts=cut,panel=p,subset=scope,n=len(g),rows=len({(t['scan'],t['row']) for t in g}),heads=len({(t['scan'],t['head']) for t in g}),scans=len({t['scan'] for t in g}),covered=sum(int(t['available']) for t in g))
        for method in ('freq','flank','own','echo','prior','next','near','later','same'):
            out[method]=out[method+'_log']=''
            if not all(t[method] for t in g):continue
            out[method]=round(sum(float(t[method]) for t in g),4)
            logs=[float(t[method+'_log']) for t in g if t[method+'_log']]
            if logs:out[method+'_log']=round(mean(logs),5)
        for ref in ('flank','prior','next','near','later','same'):
            byscan=defaultdict(list)
            for t in g:
                if t[ref]:byscan[t['scan']].append(float(t['own'])-float(t[ref]))
            diffs=list(map(mean,byscan.values()))
            out['gain_'+ref]=round(mean(diffs),5) if diffs and out[ref]!='' else ''
            out['wins_'+ref]=sum(x>0 for x in diffs) if out[ref]!='' else ''
            out['losses_'+ref]=sum(x<0 for x in diffs) if out[ref]!='' else ''
        scores.append(out)
    for cut in ('book','px'):
        for p in ('reserve','development',*range(1,7)):
            z=[t for t in data if t['mode']==cut and (t['band']==str(p) or p==('reserve' if t['band']=='0' else 'development'))]
            report(z,'all')
            report([t for t in z if t['echoed']=='0'],'different')
            report([t for t in z if t['open']=='0'],'resolved')
            report(list({(t['scan'],t['row']):t for t in reversed(z)}.values()),'first')
            for k in ('prior','next','near','later','same'):
                report([t for t in z if t[k]],k)
            report([t for t in z if t['next'] and t['prior']],'surrounded')
            report([t for t in z if t['next'] and int(t['next_row'])-int(t['row'])==int(t['row'])-int(t['head'])],'midway')
    write(OUT/'results.tsv',scores)
if __name__=='__main__':main()
