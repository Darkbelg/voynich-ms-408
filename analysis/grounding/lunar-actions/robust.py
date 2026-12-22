"""Exploratory checks and evidence for the offline viewer."""
import actions as a
from actions import *
import json,sys
def eligible(seq,strict):
    return all(r['known']=='1' and (not strict or 'possible' not in r['gaps']) for r in seq)
def frames(strict):
    short=co.defaultdict(list); long=co.defaultdict(list)
    for (f,n),gs in bands.items():
        for i in range(len(gs)):
            x,y,z=(gs*3)[i:i+3]
            if eligible([x,y],strict):
                short[x['signs'],y['signs']].append((x,y))
            if eligible([x,y,z],strict):
                long[x['signs'],z['signs']].append((x,y,z))
    ins=[]
    for k in sorted(short.keys()&long.keys()):
        for (x,y),(p,q,r) in it.product(short[k],long[k]):
            if x['sign']==p['sign']:continue
            ins.append(dict(strict=int(strict),base=x['sign'],expanded=p['sign'],left=k[0],added=q['signs'],right=k[1],short=x['run']+' '+y['run'],long=p['run']+' '+q['run']+' '+r['run']))
    print('insertions',strict,len(ins),co.Counter(r['added'] for r in ins).most_common(10))
    for k,v in co.Counter((row['base'],row['expanded']) for row in ins).items():print(k,v)
    for i in [0,1]:
        signs=co.defaultdict(set)
        for k,runs in short.items():
            for rs in runs:signs[k[i]].add(rs[0]['sign'])
        print('cue position',i,sorted(((len(v),k) for k,v in signs.items()),reverse=True)[:4])
    print('both rams',sum({'70v1','71r'}<={p['folio'] for p,q in seq} for seq in short.values()))
    return ins
def audit():
    ins=frames(False)+frames(True)
    (d/'insertions.tsv').write_text('strict\tbase\texpanded\tleft\tadded\tright\tshort\tlong\n')
    if ins:save('insertions.tsv',ins)
    allgroups,firm=census(),census(True)
    forms=[]
    for mode,c in [('all',allgroups),('firm',firm)]:
        for t,signs in targets.items():
            for k in shared(c,signs):
                if len(c[k])==2:
                    forms.append(dict(mode=mode,test=t,form=k,all=' '.join(allgroups[k]),firm=' '.join(firm.get(k,{})),runs=' '.join(r['run'] for rs in allgroups[k].values() for r in rs)))
    save('stability.tsv',forms)
    original=a.targets
    a.targets={k:v for k,v in original.items() if k!='bath'}
    for c in [allgroups,firm]:print('excluding bath',a.baseline(c))
    a.targets=original
def web():
    sys.path.insert(0,str(d.parent/'bull-test'))
    from windows import window
    forms=list(read('candidates.tsv'))
    signlist=list(dict.fromkeys(panels.values()))
    atlas={'wheels':list(panels.items()),'signs':signlist,'tests':forms,'sites':{}}
    dest=d/'examples';dest.mkdir(exist_ok=True)
    for test in forms:
        for group in bands.values():
            for r in group:
                if r['known']!='1' or r['signs']!=test['form']:continue
                atlas['sites'][r['run']]=r
                x,y,X,Y=map(int,r['box'].split())
                link=dest/(r['run']+'.png')
                if not link.exists():window(link,int(r['scan']),(x+X)//2,(y+Y)//2,int(r['rotation']),370,194)
    assert len(atlas['sites'])==sum(len(test['sites'].split()) for test in forms)
    (d/'atlas.js').write_text('const atlas='+json.dumps(atlas,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':audit();web()
