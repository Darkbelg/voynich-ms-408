"""Cross-reference selected historical combinations with the revised drawings."""
from corpus import *
from random import Random
from itertools import combinations
HIST=HERE.parent/'recipe-parallels'
aliases={1:'deadly nightshade',2:'vervain',3:'henbane',7:'water lily',8:'poppy|white poppy|red poppy|opium poppy',
    12:'borage',13:"dove's foot cranesbill",16:'black cumin',18:'yarrow',25:'plantain',30:'houseleek',
    31:'thistle',32:'dragon arum',38:'burdock',39:'elecampane',41:'ground ivy',44:'asarabacca|hazelwort',
    46:'licorice|licorice wood|liquorice',49:'germander|mountain germander|wall germander',50:'peony',
    52:'wormwood',54:'nettle',55:'sorrel',57:'orchid',59:'maidenhair fern',60:'white bryony',61:'columbine',
    62:'ivy',63:'polypody|polypody fern',64:'cinquefoil|creeping cinquefoil|tormentil',66:'lily',68:'cypress',
    69:'cyclamen',70:'mint'}
def ingredients():
    terms={r['term']:r for r in rows(HIST/'test/terms.tsv')}
    rev={v:k for k,vs in aliases.items() for v in vs.split('|')}
    collection={}
    for rec in rows(HIST/'test/lists.tsv'):
        s=rec['source']
        tab=HIST/s/'recipes.tsv'
        if s not in collection:collection[s]=list(rows(tab))
        item=collection[s][int(rec['source_row'])-2]
        assert item['id']==rec['id']
        chosen=[]
        for term in rec['ingredients'].split(' + '):
            row=terms.get(term)
            if row and row['tentative']=='0' and row['key'] in rev:
                chosen.append((rev[row['key']],term))
        filename=(HIST/s/item['local'].split('#')[0]).resolve()
        assert filename.is_file(),filename
        yield dict(id=item['id'],work=item['work'],date=item['date'],locator=item['location'],
            complete=rec['complete'],original_names=item['names'],editorial=item['english'],purpose=item['purpose'],
            plants=' '.join(str(i) for i,t in chosen),selected=' | '.join(t for i,t in chosen),
            notes=item['notes'],source=str(tab.relative_to(ROOT))+'#L'+rec['source_row'],
            local=str(filename.relative_to(ROOT))+('#'+item['local'].split('#')[1] if '#' in item['local'] else ''),url=item['url'])

def test(pp,h,d,lists):
    edges=defaultdict(list)
    for r in lists:
        if r['complete']!='yes':continue
        for a,b in combinations(sorted(set(map(int,r['plants'].split()))),2):
            edges[a,b].append(r['id'])
            edges[b,a].append(r['id'])
    labels={r['id']:r for r in rows(HERE/'labels/register.tsv') if
        r['status']=='clear' and 'plant' in d[r['id']] and r['codes'] and '?' not in r['codes'] and not r['tentative']}
    targets=[k for k in h if 'plant' in d[k] and int(d[k]['scan']) not in {53,80,83,86,160}
             and k not in ('H112','H037','H009','H040','H010','H091','H121','H122')]
    maps={k:[] for k in targets}
    for l in labels.values():
        idx=set(map(int,l['words'].split()))
        mm=[m for ll in pp[int(l['scan'])] for m in ll if m.word in idx]
        assert list(seq(mm,False))==l['codes'].split(),l['id']
        for k in targets:
            recs=edges[d[l['id']]['plant'],d[k]['plant']]
            maps[k].append(bool(recs))
            for strict in (True,False):
                q=seq(mm,strict)
                for shape,term in [('all',q),('prefix',('G1',)+q)]:
                    hits=[]; bounded=[]
                    for line in h[k]:
                        z=seq(line,strict)
                        for i in range(len(line)-len(term)+1):
                            if z[i:i+len(term)]!=term: continue
                            win=line[i:i+len(term)]
                            if not all(m.certain for m in win):continue
                            hits.append(addr(win))
                            if win[0].before and win[-1].after:bounded.append(addr(win))
                    yield dict(label=l['id'],partner=k,documented=int(bool(recs)),records=' '.join(recs),
                        shape=shape,strict=int(strict),codes=' '.join(term),bounded=len(bounded),inside=len(hits),
                        ink=' / '.join(hits))
def shuffle(h,tests):
    rng=Random(408390)
    for strict in (1,0):
        for shape in ('all','prefix'):
            for field in ('bounded','inside'):
                lines=[r for r in tests if r['strict']==strict and r['shape']==shape]
                query={(r['label'],r['partner']) for r in lines if r['documented']}
                hits={(r['label'],r['partner']) for r in lines if r[field]}
                groups=defaultdict(list)
                ids=sorted({r['partner'] for r in lines})
                ordered=sorted(ids,key=lambda k:sum(map(len,h[k])))
                for j,half in enumerate((ordered[:len(ids)//2],ordered[len(ids)//2:])):
                    def proportion(k):
                        return sum(m.base=='G1' for l in h[k] for m in l)/sum(map(len,h[k]))
                    for z,k in enumerate(sorted(half,key=proportion)):
                        groups[j,z>=len(half)//2].append(k)
                count=len(query&hits)
                sims=[]
                for _ in range(9999):
                    move={}
                    for pool in groups.values():
                        move.update(zip(pool,rng.sample(pool,len(pool))))
                    sims.append(sum((l,move[k]) in hits for l,k in query))
                yield dict(strict=strict,shape=shape,field=field,labels=len(set(l for l,k in query)),
                   eligible=len(query),hits=count,other_hits=len(hits)-count,others=len(lines)-len(query),
                   examples=' '.join('-'.join(t) for t in sorted(query&hits)),expected=sum(sims)/len(sims),
                   fraction=(1+sum(n>=count for n in sims))/10000)
if __name__=='__main__':
    lists=list(ingredients())
    save('combinations.tsv',lists)
    pp=pages()
    d=plants()
    h=herbal(pp,d)
    tt=list(test(pp,h,d,lists))
    save('companions.tsv',tt)
    save('companion-tests.tsv',shuffle(h,tt))
