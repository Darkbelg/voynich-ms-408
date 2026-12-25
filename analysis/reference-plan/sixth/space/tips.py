"""Sensitivity to tip assignments. No change to the inventory."""
from pathlib import Path
import csv,sys
from collections import Counter,defaultdict
from statistics import median,mean
D=Path(__file__).resolve().parent
A=D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c
def save(name, table):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(table[0]),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(table)
tips={r['ink']:r for r in c.rows(A/'dictionary/10-review/visual/g3/catalogue.tsv')}
obs=defaultdict(list)
for path in sorted((A/'reading-book/evidence').glob('*/observations.tsv')):
    for j,r in enumerate(c.rows(path),start=2):
        if 'ink' in r:
            x,y=(r['reading1'],r['reading2']) if 'reading1' in r else (r['first'],r['second'])
            obs[r['ink']].append((path.parent.name,j,x,y))
allrows=[]
for i,r in enumerate(c.rows(D/'sites.tsv'),start=2):
    if r['part']=='example':continue
    ink=r['ink'].split()[1+int(r['prefix'])].split('.')[0]
    t=tips.get(ink)
    assert (t['code'] if t else 'G3')==r['tip']
    source=t['source'] if t else 'unknown'
    read={k for _,_,x,y in obs[ink] for k in [x,y]}
    check=next(iter(read)) if len(read)==1 and read<={'G3a','G3b'} else ''
    final=r['tip']
    if not t and obs[ink]:
        if check:source='additional';final=check
        else:source='unclear'
    allrows.append(dict(site_row=i,scan=r['scan'],line=r['line'],prefix=r['prefix'],cups=r['cups'],
        shaft=ink,source=source,book=r['tip'],additional=check,comparison=final,
        shaft_w=int(r['shaft_w']),offset=int(r['dx']),observations=' '.join(f'{name}:{j}:{x}/{y}' for name,j,x,y in obs[ink])))
assert len({r['shaft'] for r in allrows})==len(allrows)
save('tip-sites',allrows)
print(Counter(r['source'] for r in allrows))
print('Catalogue conflicts:',[(r['shaft'],r['additional'],r['book']) for r in allrows if r['additional'] and r['book'] in ('G3a','G3b') and r['additional']!=r['book']])
def score(d): return int(d>0)+.5*int(d==0)
summary=[]
for p in ['0','1','both']:
    for name in sorted(set(r['source'] for r in allrows))+['catalogue','known']:
        rows=[r for r in allrows if (r['prefix']==p or p=='both') and (name==r['source'] or
            (name=='catalogue' and r['book']!='G3') or (name=='known' and r['comparison'] in ('G3a','G3b')))]
        counts=Counter((r['comparison'],r['cups']) for r in rows)
        valid=[r for r in rows if r['comparison'] in ('G3a','G3b')]
        def pair(a,b):return a['scan']==b['scan'] and a['prefix']==b['prefix']
        opposed=[(a,b) for a in valid for b in valid if pair(a,b) and a['comparison']=='G3a' and b['comparison']=='G3b']
        same=[(a,b) for a in valid for b in valid if pair(a,b) and a['comparison']==b['comparison'] and a['cups']=='1' and b['cups']=='2']
        summary.append(dict(prefix=p,source=name,total=len(rows),free1=counts['G3a','1'],free2=counts['G3a','2'],
           loop1=counts['G3b','1'],loop2=counts['G3b','2'],unusable=len(rows)-len(valid),
           tip_pairs=len(opposed),loop_wider=sum(score(b['shaft_w']-a['shaft_w']) for a,b in opposed),
           loop_two_free_one=sum(a['cups']=='1' and b['cups']=='2' for a,b in opposed),
           loop_one_free_two=sum(a['cups']=='2' and b['cups']=='1' for a,b in opposed),
           same_tip_pairs=len(same),two_narrower=sum(score(a['shaft_w']-b['shaft_w']) for a,b in same),
           same_tip_scans=len({a['scan'] for a,b in same})))
save('tips',summary)
sites=list(c.rows(D/'sites.tsv'))
for i in allrows:
    i['overhang']=int(sites[i['site_row']-2]['ring_w'])-i['offset']
save('tip-sites',allrows)
contrasts=[]
pages=[]
for tag in ['known','catalogue','additional','unknown']:
    for p in ['0','1']:
        use=[r for r in allrows if r['prefix']==p and (tag==r['source'] or tag=='known' and r['comparison'] in ('G3a','G3b') or tag=='catalogue' and r['book'] in ('G3a','G3b'))]
        for t in (['assigned'] if tag!='unknown' else [])+[4,8,12]:
            def loop(i):return i['comparison']=='G3b' if t=='assigned' else i['overhang']>t
            def cases(code):return [r for r in use if r['comparison']==code]
            success=0
            reverse=0
            deltas=[]
            used=set()
            for s in sorted({int(i['scan']) for i in use}):
                rr=[r for r in use if int(r['scan'])==s]
                def matches(val):return [(i,j) for i in rr for j in rr if loop(i) and not loop(j) and i['cups']==val and j['cups']!=val]
                f,b=matches('1'),matches('2')
                if not f and not b:continue
                success+=len(f)
                reverse+=len(b)
                used.update(i['shaft'] for z in f+b for i in z)
                deltas.append(len(f)-len(b))
                pages.append(dict(source=tag,prefix=p,threshold=t,scan=s,one_with_loop=len(f),two_with_loop=len(b),
                    loop_one=' '.join(r['shaft'] for r in rr if loop(r) and r['cups']=='1'),
                    loop_two=' '.join(r['shaft'] for r in rr if loop(r) and r['cups']=='2'),
                    free_one=' '.join(r['shaft'] for r in rr if not loop(r) and r['cups']=='1'),
                    free_two=' '.join(r['shaft'] for r in rr if not loop(r) and r['cups']=='2')))
            contrasts.append(dict(source=tag,prefix=p,threshold=t,total=len(use),free=len(cases('G3a')),free_correct=sum(not loop(r) for r in cases('G3a')),
                loop=len(cases('G3b')),loop_correct=sum(loop(r) for r in cases('G3b')),used_sites=len(used),one_with_loop=success,two_with_loop=reverse,
                positive_scans=sum(d>0 for d in deltas),even_scans=deltas.count(0),negative_scans=sum(d<0 for d in deltas)))
save('overhang',contrasts)
save('by-scan',pages)
selected=[]
for tag in ['known','unknown']:
    for p in ['0','1']:
        use=[r for r in allrows if r['prefix']==p and (tag==r['source'] or tag=='known' and r['comparison'] in ('G3a','G3b'))]
        def loop(r):return r['comparison']=='G3b' if tag=='known' else r['overhang']>8
        def pos(r):return int(sites[r['site_row']-2]['ring_x'])
        matches=sorted(((i,j) for i in use for j in use if i['scan']==j['scan'] and loop(i) and not loop(j)),
            key=lambda ij:(abs(int(ij[0]['line'])-int(ij[1]['line'])),abs(pos(ij[0])-pos(ij[1])),ij[0]['site_row'],ij[1]['site_row']))
        used=set()
        for i,j in matches:
            if i['shaft'] in used or j['shaft'] in used:continue
            used.update([i['shaft'],j['shaft']])
            row=dict(source=tag,prefix=p,scan=i['scan'],result='tie' if i['cups']==j['cups'] else 'one' if i['cups']=='1' else 'two')
            for label,r in [('projecting_',i),('other_',j)]:
                row.update({label+k:r[k] for k in ('site_row','line','shaft','overhang','cups')})
            selected.append(row)
        print(tag,p,Counter(r['result'] for r in selected if r['source']==tag and r['prefix']==p))
save('disjoint',selected)
