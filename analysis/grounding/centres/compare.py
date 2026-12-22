"""Check the same positions and alternate divisions in every wheel."""
from elsewhere import *
from itertools import combinations
def intervals(items,inner):
    for band in sorted(set(r['band'] for r in items)):
        sub=[r for r in items if r['band']==band and (not inner or r['innermost'])]
        for a,b in zip(sub,sub[1:]+sub[:1]):
            if a['known'] and b['known']:yield a,b
def doubles(sub,inner):
    return {a['codes']+' / '+b['codes']:(a,b) for a,b in intervals(sub,inner)}
def windows(sub,length):
    seen=set()
    for band in sorted(set(r['band'] for r in sub)):
        chars=[g for r in sub if r['band']==band for g in (r['codes'].split() if r['known'] else ['?'])]
        for k in range(len(chars)):
            run=tuple((chars*2)[k:k+length])
            if '?' not in run:seen.add(run)
    return seen
def tests():
    results=[]
    for mode in ('inner-pair','any-pair','inner','any','firm','eleven'):
        def pool(sub):
            if mode=='eleven':return windows(sub,11)
            if mode.endswith('-pair'):return set(doubles(sub,mode=='inner-pair'))
            return {r['codes'] for r in sub if r['known'] and (mode!='inner' or r['innermost']) and (mode!='firm' or 'possible' not in r['gaps'])}
        sets=[pool(sub) for sub in rings]
        for i,j in combinations(range(len(sets)),2):
            both=sets[i]&sets[j]
            only=both-set().union(*(s for k,s in enumerate(sets) if k not in (i,j)))
            def show(c):return ' | '.join(' '.join(t) if type(t)==tuple else t for t in sorted(c))
            results.append(dict(test=mode,first=panels[i][1],second=panels[j][1],shared=len(both),unique_pair=len(only),pair_only=show(only),matches=show(both)))
    save('comparisons.tsv',results)
    save('rings.tsv',list(itertools.chain(*rings)))
    for r in results:
        if r['first'] in ['70v1','71v'] and r['second'] in ['71r','72r1'] and (r['first']=='70v1')==(r['second']=='71r'):
            print(*list(r.values())[:6])
def guide():
    data=[]
    for p,(num,annotations) in zip(panels,sorted(months.items()),strict=True):
        scan,folio,name,month,description,x,y,width,bands=p
        box=bounds([[int(r[a]) for a in ('left','top','right','bottom')] for r in annotations])
        assert int(annotations[0]['scan'])==scan
        data.append(dict(scan=scan,folio=folio,name=name,month=month,description=description,x=x,y=y,width=width,
                         ink=annotations[0]['ink'],box=box,note=annotations[0]['note'],source=next((here.parents[2]/'images').glob(str(scan)+'_*.tif')).name))
    (here/'wheels.js').write_text('const wheels='+json.dumps(data,ensure_ascii=False,indent=2)+';\n')
if __name__=='__main__':tests();guide()
