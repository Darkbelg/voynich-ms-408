"""Reapply the earlier image-only pairings to the current readings; quantify local reuse."""
from base import *
from collections import Counter,defaultdict
from statistics import mean
from random import Random
fig={r['id']:r for r in rows(here/'register.tsv')}
proposals={f"F{int(r['id']):03}":r for p in (ana/'plant-label-index').glob('visual_?.tsv') for r in rows(p)}
large={r['id']:r for r in rows(ana/'herbal-index/voynich.tsv') if r['id'].startswith('H')}
assert len(large)==134 and set(proposals)==set(fig)
faces=defaultdict(list)
for key,x in large.items():
    p={'H121':'2','H122':'3','H128':'1','H129':'2','H130':'3'}.get(key,'0')
    faces[x['scan'],p].append(key)
hs=defaultdict(set)
for l in rows(current/'locations.tsv'):
    if l['code'] and int(l['segment'])<900:
        for h in faces[l['scan'],l['panels']]:hs[h].add(l['ink'])
assert len(hs)>=130
queries={r['label_id']:r for r in rows(here/'queries.tsv')}
held={r['word'] for r in rows(current/'held.tsv')}
wordinfo={r['word']:r for r in rows(current/'words.tsv')}
# Only long segments outside the candidates count as local text.
size=Counter((r['scan'],r['segment']) for r in wordinfo.values())
captions=set(w for q in queries.values() for w in q['words'].split())
targets=defaultdict(lambda:defaultdict(set))
local=defaultdict(lambda:defaultdict(list))
localrows=[]
for r in rows(here/'matches.tsv'):
    key=r['label_id']
    q=queries[key]
    if q['search']!='known' or r['tentative'] or q['role']=='component':continue
    for h in faces[r['scan'],r['panels']]:
        targets[key]['window'].add(h)
        if r['boundary']=='whole':
            targets[key]['bounded'].add(h)
            if r['match']=='same details' and int(r['same_divisions']):targets[key]['strict'].add(h)
    if r['scan'] not in scans or size[r['scan'],r['segment']]<4 or int(r['segment'])>99:continue
    if captions.intersection(r['words'].split()):continue
    if r['match']!='same details' or not int(r['same_divisions']) or r['boundary']!='whole':continue
    sf=(r['scan'],r['panels'])
    local[key][sf].append(r)
    if sf==(q['scan'],q['panels']) and q['role'] in ['clear','uncertain']:
        localrows.append(dict(id=q['drawings'],status=q['role'],other_strict=q['strict'],**r))
for r in rows(here/'one-edit.tsv'):
    w=wordinfo[r['word']]
    if w['word'] in held:continue
    s=w['scan']
    which='0'
    if s in ['164','170']:
        x,y,u,v=box(w['box'])
        which=str(1+((x+u)/2>=2960)+((x+u)/2>=5350))
    targets[r['label_id']]['edit'].update(faces[s,which])
result=[]
for i,x in fig.items():
    q=queries.get(x['label_id'],{})
    proposal=proposals[i]
    h=proposal['target']
    key=x['label_id']
    row=dict(id=i,label_id=key,attachment=x['status'],search=q.get('search','absent'),target=h,folio=large[h]['folio'],grade=proposal['grade'],
             comparison=proposal['part'],similar=proposal['shared'],different=proposal['difference'],face_has_positions=int(h in hs))
    for k in ('strict','bounded','window','edit'):
        row[k]=join(sorted(targets[key][k]))
    result.append(row)
save('large.tsv',result)
save('local.tsv',localrows)
tests=[]
for title,valid in [('clear',lambda r:r['attachment']=='clear'),('clear strong or partial',lambda r:r['attachment']=='clear' and r['grade'] in ('strong','partial'))]:
    chosen=[r for r in result if valid(r) and r['search']=='known' and r['face_has_positions']]
    for k in ['strict','bounded','window','edit']:
        hits=[r['id'] for r in chosen if r['target'] in r[k].split()]
        shifted=[sum(chosen[(j+d)%len(chosen)]['target'] in r[k].split() for j,r in enumerate(chosen)) for d in range(1,len(chosen))]
        tests.append(dict(group=title,test=k,n=len(chosen),hits=len(hits),ids=join(hits),mean_shift=round(mean(shifted),3),at_least_as_many=sum(v>=len(hits) for v in shifted),shifts=len(shifted)))
save('transfer.tsv',tests)
# Controls hold all captions and writing positions fixed, shuffle panel assignments among
# captions of equal length. Assess whole-caption reuse, not specific botanical meaning.
eligible=[q for q in queries.values() if q['role']=='clear' and q['search']=='known']
rng=Random(408)
blocks=defaultdict(list)
for q in eligible:blocks[len(q['codes'].split())].append(q)
res=[]
for rare in [False,True]:
    def count(shuffle):
        n=0
        for group in blocks.values():
            faces=[(q['scan'],q['panels']) for q in group]
            if shuffle:rng.shuffle(faces)
            n+=sum(bool(local[q['label_id']].get(f)) for q,f in zip(group,faces) if not rare or int(q['strict'])==1)
        return n
    real=count(False)
    null=[count(True) for _ in range(9999)]
    res.append(dict(group='one strict elsewhere' if rare else 'all',n=sum(not rare or int(q['strict'])==1 for q in eligible),local=real,
                    avg=round(mean(null),4),geq=(sum(x>=real for x in null)+1)/10000))
save('local-controls.tsv',res)
print('large',len(hs), 'without',set(large)-set(hs))
