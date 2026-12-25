"""Positions of five conditional plant readings, no sign assignments changed."""
from pathlib import Path
from collections import Counter,defaultdict
import csv, subprocess, io, json
from itertools import combinations, product
here=Path(__file__).resolve().parent
a=here.parents[3]
trace=here.parent.parent/'trace'
c=a/'dictionary/10-review/visual/symbols/current'
def read(p):
    with open(p) as f:
        yield from csv.DictReader(f,delimiter='\t')
def save(stem,fields,rows):
    with (here/(stem+'.tsv')).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)
def cat(xs):
    return ' '.join(map(str,xs))
def firm(w):
    return int(runs[w]['before'] in ('clear','start') and runs[w]['after'] in ('clear','end'))
def loc(ws):
    ms=[m for w in ws for m in marks[w]]
    box=cat(op(int(m[j]) for m in ms) for j,op in enumerate((min,min,max,max),14))
    return cat(m[1]+('.'+m[5] if m[5] else '') for m in ms),box
raw=subprocess.check_output(['node',a/'rescan/shared/inventory.cjs'],text=True)
marks=defaultdict(list)
for m in csv.reader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE):
    marks[m[2]].append(m)
held={r['word'] for r in read(c/'held.tsv')}
codes={r['code'] for r in read(c/'key.tsv')}
runs={}
detail={}
for r in read(c/'words.tsv'):
    w=r['word']
    ms=marks[w]
    if r['register']!='leaf' or int(r['segment'])>=900 or not ms:continue
    runs[w]=r
    if r['status']!='comparable':continue
    assert w not in held and [m[1] for m in ms]==r['ink'].split()
    assert all(m[7] in codes and m[6]=='form' and m[12]=='0' for m in ms)
    detail[w]=tuple(tuple(m[7:12]) for m in ms)
def base(k):return tuple(t[:2] for t in k)
labels={r['drawing']:r for r in read(trace/'captions.tsv') if r['predicted_panel']}
refs={n:detail[r['run']] for n,r in labels.items()}
ids={r['anchor_run']:n for n,r in labels.items()}
assert len(refs)==5
single={r['run']:ids[r['anchor_run']] for r in read(trace/'occurrences.tsv') if r['anchor_run'] in ids}
assert all(base(detail[w])==base(refs[n]) for w,n in single.items())
layout=json.loads((a/'parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
rows={(s,line):list(map(str,ws)) for s,t in layout.items() for line,ws in t['rows'].items()}
byrow={w:(s,line,i+1,len(ws)) for (s,line),ws in rows.items() for i,w in enumerate(ws)}
stars={(r['scan'],int(r['row'])):r for r in read(a/'reading-book/evidence/succession/alignment.tsv')}
intervals={}
for r in read(a/'sentences/intervals.tsv'):
    if r['rule']!='excess' or r['sample'] not in ('fit','check'):continue
    s=r['scan']
    f,l=int(r['start']),int(r['end'])
    if s=='199' and f<=10<=l:continue
    ws=[w for i in range(f,l+1) for w in rows[s,str(i)]]
    intervals[s,f,l]=ws
assert len(intervals)==255
byentry={w:(s,f,l,i+1,len(ws)) for (s,f,l),ws in intervals.items() for i,w in enumerate(ws)}
# Compare the earlier same-run and redivided evidence without turning two runs into one.
matches=[]
for n,ref in refs.items():
    for w in single:
        if single[w]==n:matches.append((n,[w]))
    for r in read(a/'translation/labels/matches.tsv'):
        if r['label_id']!='L'+labels[n]['run'] or r['boundary']!='whole' or r['match']!='same details':continue
        ww=r['words'].split()
        if len(ww)==1:
            assert single[ww[0]]==n
            continue
        assert sum((detail[w] for w in ww),())==ref
        matches.append((n,ww))
summary=[]
for n,ww in matches:
    w=ww[0]
    run=runs[w]
    s=run['scan']
    line,i,t=byrow.get(w,('',)*4)[1:]
    exact=int(sum((detail[v] for v in ww),())==refs[n])
    f,l,j,k,fill,star,starxy,alt=['']*8
    if w in byentry:
        _,f,l,j,k=byentry[w]
        z=stars[s,f]
        fill,star,starxy,alt=z['fill'],z['order'],z['x']+' '+z['y'],z['alternate']
    summary.append([n,labels[n]['predicted_panel'],len(ww),exact,s,run['folio'],line,i,t,run['before'],runs[ww[-1]]['after'],f,l,j,k,fill,star,starxy,alt,cat(ww),*loc(ww)])
save('places','caption assigned_panel runs identical_details scan folio line line_group_start line_groups before after entry_first entry_last entry_group_start entry_groups fill star_order star_xy second_nearest_row words ink box',summary)
for r in summary:
    print(*r[:17],r[19])
# Control by scan, same row within entry, four positions and boundary quality.
controls=[]
for s,num,edge in [('189',2,1),('200',1,0)]:
    for (scan,f,l),ws in intervals.items():
        if scan!=s:continue
        for w in ws:
            if w not in detail or len(detail[w])!=4 or firm(w)!=edge or int(byrow[w][1])-f+1!=num or w in single: continue
            controls.append([s,f,l,num,stars[s,f]['fill'],edge,w,*loc([w])])
save('colour','scan entry_first entry_last row_in_entry fill firm run ink box',controls)
for s in ('189','200'):
    cts=Counter(r[4] for r in controls if r[0]==s)
    print(s,cts)
    pairs=[(u,v) for u,v in combinations([r for r in controls if r[0]==s],2) if u[1]!=v[1]]
    print('pairs',len(pairs),'pale',sum(u[4]==v[4]=='pale' for u,v in pairs),'red',sum(u[4]==v[4]=='red' for u,v in pairs))
# Compare the endpoint with other nonisolated G799 endings.
ends=[]
for w,(s,line,i,t) in byrow.items():
    if s not in ('144','191') or w not in detail or t<2 or w in single:continue
    ends.append([s,line,w,len(detail[w]),int(detail[w][-1][0]=='G799'),int(i==t),*loc([w])])
save('ends','scan line run length last_is_G799 row_end ink box',ends)
for s in ('144','191','both'):
    e=[r for r in ends if r[0]==s or s=='both']
    print(s,Counter((r[4],r[5]) for r in e))
# Compare complete isolated figure inscriptions to single-run captions.
q={r['id']:r for r in read(a/'translation/labels/large.tsv')}
caps={r['id']:r['words'] for r in read(a/'translation/labels/register.tsv') if r['status']=='clear' and q[r['id']]['search']=='known' and r['words'] in detail}
assert len(caps)==87
zo=[]
for r in read(a/'reference-plan/third/zodiac/labels.tsv'):
    if r['complete']!='1':continue
    ww=r['runs'].split()
    if not all(w in detail for w in ww):continue
    d=sum((detail[w] for w in ww),())
    e=cat(n for n,v in caps.items() if detail[v]==d)
    b=cat(n for n,v in caps.items() if base(detail[v])==base(d))
    zo.append([r['position'],len(ww),len(d),e,b,r['runs'],*loc(ww)])
save('figures','figure runs positions same_details pooled words ink box',zo)
print('figures',len(zo),'single',sum(z[1]==1 for z in zo))
for r in zo:
    if r[4]:print(r[:6])
# Whole clear captions in the six starred intervals, no reinterpretation of endpoints.
labels_by_form=defaultdict(list)
drawings={f:r['vessel'] for r in read(a/'translation/vessels/vessels.tsv') for f in r['drawings'].split()}
for r in read(a/'translation/labels/queries.tsv'):
    if r['role']=='clear' and r['search']=='known':
        form=tuple(detail[w] for w in r['words'].split())
        labels_by_form[form].append(r['drawings'])
assert sum(map(len,labels_by_form.values()))==101
contexts=[]
bycaption=defaultdict(set)
totals=Counter()
candidate_keys=set()
for (s,f,l),ws in intervals.items():
    anchors=[w for w in ws if w in single]
    for j,w in enumerate(ws):
        for length in (1,2,3):
            piece=ws[j:j+length]
            if len(piece)!=length or any(byrow[z][1]!=byrow[w][1] or runs[z]['segment']!=runs[w]['segment'] for z in piece):continue
            for n in labels_by_form.get(tuple(detail.get(z) for z in piece),[]):
                totals[n]+=1
                bycaption[s,f,l].add(n)
                for target in anchors:
                    cand=single[target]
                    contexts.append([s,f,l,cand,byrow[target][1],n,drawings.get(n,''),byrow[w][1],j+1,cat(piece),*loc(piece),int(all(firm(x) for x in piece))])
                    candidate_keys.add(n)
save('companions','scan first last proposed_name name_row caption vessel row group_start words ink box firm',contexts)
for r in contexts:
    print('companion',*r[:10])
print('all slots',sum(map(len,intervals.values())))
print({n:totals[n] for n in sorted(candidate_keys)})
print('same details entire book',sum(detail[w]==detail['16210901'] for w in detail))
print('same pooled form entire book',sum(base(detail[w])==base(detail['16210901']) for w in detail))
print('f106r row2',[(s,f,l) for s,f,l in intervals.keys() if s=='189' and l>f and any(detail.get(w)==detail['16210901'] for w in rows[s,str(f+1)])])
save('bounded','scan first last group_count fill captions',((s,f,l,len(ws),stars[s,f]['fill'],cat(sorted(bycaption[s,f,l]))) for (s,f,l),ws in intervals.items()))
# The two earlier scans had an F019 match in each of four intervals. Count other
# intervals on those scans with the same or any shared eligible companion.
for s in ('189','191','200','all'):
    choices=[i for i in intervals if s=='all' or i[0]==s]
    print(s,len(choices),sum('F019' in bycaption[i] for i in choices))
checks=[]
for mode in ('all','same_lengths'):
    def pairs(scan):
        choices=[i for i in intervals if i[0]==scan]
        return [p for p in combinations(choices,2) if mode=='all' or sorted(l-f+1 for _,f,l in p)==[3,5]]
    scores=Counter()
    for pair in product(pairs('189'),pairs('191')):
        ids=pair[0]+pair[1]
        shared=set.intersection(*(bycaption[i] for i in ids))-set(labels)
        scores['all']+=1
        scores['F019']+=int('F019' in shared)
        scores['any']+=int(bool(shared))
    checks.append([mode,scores['all'],scores['F019'],scores['any']])
print(checks)
save('checks','sampling draws F019 any_other_caption',checks)
