"""Recount recurrences in the local visual index without editing the edition."""
import csv, json, subprocess
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
A='◆●▲★✚'
B='◇▲■●▲★✚'
def read(path,delimiter='\t'):
    with (ROOT/path).open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=delimiter)
def save(name,entries):
    with (HERE/name).open('w',newline='') as f:
        t=csv.DictWriter(f,fieldnames=entries[0],delimiter='\t',lineterminator='\n')
        t.writeheader()
        t.writerows(entries)

display=subprocess.check_output(['node',ROOT/'analysis/grounding/display.cjs',*map(str,range(1,214))])
print('visual book',sha256(display).hexdigest())
marks=defaultdict(list)
icons=defaultdict(set)
for m in csv.reader(display.decode().splitlines(),delimiter='\t'):
    marks[int(m[1])].append(m)
    icons[m[5]].add(m[3])
assert all(len(k)==1 and len(v)==1 for k,v in icons.items())
folds={int(d['scan']):int(d['component']) for d in read('analysis/cup-audit/design/folds.tsv')}
words={int(d['word']):d for d in read('analysis/dictionary/10-review/visual/symbols/words.tsv')}
panels=defaultdict(list)
for d in read('inventory/panels.csv',','):
    panels[int(d['scan'])].append(d)
vessels={(int(d['scan']),d['panel']) for d in read('analysis/vessel-comparison/canisters.tsv')}
star={(int(d['scan']),int(d['row'])) for d in read('analysis/blocks/tests/lines.tsv') if d['star']=='1'}
def box(ms):
    return min(int(m[7]) for m in ms),min(int(m[8]) for m in ms),max(int(m[9]) for m in ms),max(int(m[10]) for m in ms)
def panel(n,ms):
    x,y,a,b=box(ms)
    def overlap(p):
        return max(0,min(a,int(p['right']))-max(x,int(p['left'])))*max(0,min(b,int(p['bottom']))-max(y,int(p['top'])))
    return 'f'+max(panels[n],key=overlap)['panel']
def sig(ms):
    return ''.join('?' if m[6]=='1' or m[11]=='1' else m[5] for m in ms)
approved={d['site'] for d in read('analysis/cup-audit/results/observations.tsv') if d['case']=='support'}
approved.update(d['site'] for d in read('analysis/cup-audit/results/verdicts.tsv') if d['outcome']=='revised')
exclude={i for d in read('analysis/cup-audit/design/sites.tsv') if d['site'] not in approved for i in d['ids'].split()}
exclude.update(i for d in read('analysis/alternation/cups/recheck/results/verdicts.tsv') if d['action']=='open' for i in d['ids'].split())
def strict(ms):
    return int(not any(m[2] in exclude for m in ms))
labels=defaultdict(list)
for d in read('analysis/readings-g7/results/inscriptions.tsv'):
    if d['kind']=='drug' and d['candidate']=='1':
        text=sig(marks[int(d['run'])])
        if '?' not in text and 4<=len(text)<=9:
            labels[text].append(d['run'])
print('candidate labels',sum(map(len,labels.values())),len(labels),'distinct, including',labels[A])
layout=json.loads((ROOT/'analysis/parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
rows={}
seen=set()
for scan,p in layout.items():
    for line,ws in p['rows'].items():
        assert not set(ws)&seen
        seen.update(ws)
        ms=[m for w in ws for m in marks[w]]
        if ms:
            assert all(m[0]==scan for m in ms)
            rows[int(scan),int(line)]=ms
print('mapped rows',len(rows),'scans',len({n for n,i in rows}))
hits=defaultdict(list)
for loc,ms in rows.items():
    text=sig(ms)
    for j in range(len(text)-11):
        t=text[j:j+12]
        if '?' not in t:
            hits[t].append((loc,j))
print('windows',sum(map(len,hits.values())),len(hits),'different')
repeats={}
for t,positions in hits.items():
    if len(positions)<2:continue
    occ=[]
    for (n,i),j in positions:
        ms=rows[n,i]
        q=ms[j:j+12]
        gaps=[int(b[7])-int(a[9]) for a,b in zip(q,q[1:])]
        cuts=[k for k in range(1,12) if q[k][1]!=q[k-1][1]]
        left=int(j==0 or ms[j-1][1]!=q[0][1])
        right=int(j+12==len(ms) or ms[j+12][1]!=q[-1][1])
        intact=int((j==0 or ms[j-1][2]!=q[0][2]) and (j+12==len(ms) or ms[j+12][2]!=q[-1][2]))
        single=int(len({words[int(m[1])]['segment'] for m in q})==1)
        p=panel(n,q)
        region='vessel' if (n,p) in vessels else 'late' if 183<=n<=205 else 'other'
        occ.append(dict(signs=t,scan=n,panel=p,leaf_group=folds[n],row=i,position=j+1,first=q[0][2],last=q[-1][2],
            box=' '.join(map(str,box(q))),strict=strict(q),single_segment=single,intact_ids=intact,
            gaps=' '.join(map(str,gaps)),widest=max(gaps),split=gaps.index(max(gaps))+1 if gaps.count(max(gaps))==1 and max(gaps)>0 else 0,
            cuts=' '.join(map(str,cuts)),left_edge=left,right_edge=right,region=region,star=int((n,i) in star),
            label_runs=' '.join(labels.get(t[:5],[])),ink=' '.join(m[2] for m in q)))
    repeats[t]=occ
save('locations.tsv',[d for t in sorted(repeats) for d in repeats[t]])
def vlate(x,y):
    return {x['region'],y['region']}=={'vessel','late'}
def five(x,y):
    return x['split']==y['split']==5
def divided(x,y):
    return five(x,y) and x['cuts']==y['cuts']=='5'
def labelled(x,y):
    return vlate(x,y) and five(x,y) and x['label_runs']!=''
def original_shape(x,y):
    return labelled(x,y) and divided(x,y) and x['right_edge']==y['right_edge']==1 and (y if y['region']=='late' else x)['star']==1
rules={'any':lambda x,y:True,
       'widest after 5':five,'widest and only cut at 5':divided,
       'also both right edges':lambda x,y:divided(x,y) and x['right_edge'] and y['right_edge'],
       'also both outer edges':lambda x,y:divided(x,y) and all(v['left_edge'] and v['right_edge'] for v in (x,y)),
       'vessel to late':vlate,'vessel to late, widest after 5':lambda x,y:vlate(x,y) and five(x,y),
       'vessel to late, widest and only cut at 5':lambda x,y:vlate(x,y) and divided(x,y),
       'vessel to late, widest after 5, candidate label':labelled,
       'plus both right edges, sole cut at 5, star':original_shape}
summary=[]
for condition in ['display','strict','strict, one segment']:
    matches={}
    for t,occ in repeats.items():
        subset=[d for d in occ if (condition=='display' or d['strict']) and (condition!='strict, one segment' or d['single_segment'])]
        if len(subset)>=2:matches[t]=subset
    print(condition,'repeated incl same leaf',len(matches),'max frequency',max(map(len,matches.values())))
    options={t:[(x,y) for x,y in combinations(seq,2) if x['leaf_group']!=y['leaf_group']] for t,seq in matches.items()}
    for rule,check in rules.items():
        qualified={t:[(x,y) for x,y in pp if check(x,y)] for t,pp in options.items()}
        qualified={k:v for k,v in qualified.items() if v}
        tally=dict(mode=condition,rule=rule,strings=len(qualified),pairs=sum(map(len,qualified.values())),prefixes=len({t[:5] for t in qualified}),
                   suffixes=len({t[5:] for t in qualified}),includes_example=int(A+B in qualified))
        summary.append(tally)
        print(rule,tally['strings'],tally['pairs'],tally['includes_example'])
        if condition=='display' and check==divided:
            save('five-seven.tsv',[d for t in sorted(qualified) for d in matches[t] if any(d in pair for pair in qualified[t])])
        if condition=='strict' and check==five:
            # One pair per distinct sequence, keeping ink IDs disjoint across pairs.
            taken=set()
            chosen=[]
            offers={t:[(x,y) for x,y in pairs if all(v['widest']>=24 and v['intact_ids'] and v['leaf_group'] not in {folds[162],folds[199]} for v in (x,y))] for t,pairs in qualified.items()}
            for t,opts in sorted(offers.items(),key=lambda z:(len(z[1]),tuple(next(iter(icons[c])) for c in z[0]))):
                for x,y in opts:
                    ids=set(x['ink'].split()+y['ink'].split())
                    if taken.isdisjoint(ids):
                        chosen.extend([x,y])
                        taken.update(ids)
                        break
            print('nonoverlapping pairs constructed',len(chosen)//2,'prefixes',len({v['signs'][:5] for v in chosen}))
            save('disjoint.tsv',chosen)
save('summary.tsv',summary)
# Include isolated labels by matching inside each indexed segment.
segments=defaultdict(list)
for w,info in words.items():
    n,s=int(info['scan']),int(info['segment'])
    if s>=900 or (n,s)==(130,79) or not 3<=n<=206:continue
    ms=marks[w]
    if not ms or info['features'] or info['span'] or any(m[11]=='1' for m in ms):continue
    segments[n,s].append(w)
individual=[]
for (n,s),ws in segments.items():
    ms=[m for w in sorted(ws) for m in marks[w]]
    text=sig(ms)
    for t in (A,B,A+B):
        offset=text.find(t)
        while offset!=-1:
            stop=offset+len(t)
            q=ms[offset:stop]
            if all(int(b[1])-int(a[1]) in (0,1) for a,b in zip(q,q[1:])):
                w=int(q[0][1])
                individual.append(dict(signs=t,scan=n,panel=panel(n,q),segment=s,first=q[0][2],last=q[-1][2],
                    box=' '.join(map(str,box(q))),whole=int(len(marks[w])==len(q) and int(q[-1][1])==w),strict=strict(q),ink=' '.join(m[2] for m in q)))
            offset=text.find(t,offset+1)
save('parts.tsv',individual)
for t in (A,B,A+B):
    occ=[d for d in individual if d['signs']==t]
    print(t,len(occ),'of which whole',sum(d['whole'] for d in occ),'stricter',sum(d['strict'] for d in occ))
    if t==A+B:print(occ)

# Compare small drawings via a shared large comparator. No species or transcription.
atlas={r['id']:r for r in read('analysis/plant-label-index/index.csv',',')}
slots=[r for r in read('analysis/recipe-parallels/formulas/slots.tsv') if r['drawing']]
sizes=Counter(r['canister'] for r in slots)
components=[r for r in slots if sizes[r['canister']]>1]
def key(r):
    a=atlas[r['drawing']]
    return a['visual_id'],a['part']
def companions(r):
    return sorted(key(s) for s in components if s['canister']==r['canister'] and s!=r)
inscribed={r['canister'] for r in read('analysis/vessel-comparison/inscriptions.tsv')}
near=defaultdict(list)
for d in read('analysis/vessel-comparison/identification/exterior.tsv'):
    if d['place']=='clear' and d['run']:
        near[d['drawing']].append(d['run'])
def caption(r):
    return ' '.join(sig(marks[int(w)]) for w in near[r['drawing']])
plants=[]
for x,y in combinations(components,2):
    if x['canister']==y['canister'] or key(x)!=key(y):continue
    a,b=atlas[x['drawing']],atlas[y['drawing']]
    both=int(a['grade']!='weak' and b['grade']!='weak')
    clear=int(a['confidence']==b['confidence']=='clear')
    inside=int(x['canister'] in inscribed and y['canister'] in inscribed)
    plants.append(dict(first=a['id'],second=b['id'],vessel1=x['canister'],vessel2=y['canister'],
        scan1=a['source_scan'],scan2=b['source_scan'],box1=a['source_box'],box2=b['source_box'],
        comparator=a['visual_id'],folio=a['target_folio'],part=a['part'],grade1=a['grade'],grade2=b['grade'],
        at_least_partial=both,both_strong=int(a['grade']==b['grade']=='strong'),both_clear=clear,both_inscribed=inside,
        different_companions=int(companions(x)!=companions(y)),runs1=' '.join(near[a['id']]),runs2=' '.join(near[b['id']]),
        nearby1=caption(x),nearby2=caption(y)))
save('plants.tsv',plants)
c=[p for p in plants if p['at_least_partial']]
print('plant comparisons',len(components),len(plants),len(c),sum(d['both_clear'] for d in c),sum(d['both_strong'] for d in c),
      sum(d['different_companions'] for d in c),len({(d['comparator'],d['part']) for d in c}))
for d in c:
    if d['both_clear'] and d['both_inscribed']:print(d['first'],d['second'],d['nearby1'],d['nearby2'])
