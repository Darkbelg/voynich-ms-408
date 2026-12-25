"""Run from the root with the visual book and regional Latin texts available."""
from collections import Counter, defaultdict
import csv, sys, re, unicodedata, hashlib
from pathlib import Path
out=Path(__file__).resolve().parent
analysis=out.parents[1]
sys.path.insert(0,str(analysis/'handmer'))
from book import collect
words,runs,segments=collect()

def dump(file,header,rows):
    with (out/file).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split()); w.writerows(rows)

def group(w):
    r=words[w]
    if r['before'] not in ['start','clear'] or r['after'] not in ['clear','end']:return 0
    return 2 if r['before']==r['after']=='clear' else 1

allruns={w:tuple(m['code'] for m in ms) for w,ms in runs.items()}
hor={w:s for w,s in allruns.items() if all(m['line'] is not None for m in runs[w])}
sets={'all':allruns,'horizontal':hor,'firm':{w:s for w,s in hor.items() if group(w)},'clear_both':{w:s for w,s in hor.items() if group(w)==2}}
summary=[]
for name,units in sets.items():
    c=Counter(g for s in units.values() for g in s)
    for g,total in c.most_common():
        if total<100 and g!='G75':continue
        targets=[s for s in units.values() if g in s]
        longer=[s for s in targets if len(s)>1]
        opening=[s for s in longer if s[0]==g]
        closing=[s for s in longer if s[-1]==g]
        both=[s for s in opening if s[-1]==g]
        medial=sum(s[1:-1].count(g) for s in longer)
        alone=len(targets)-len(longer)
        assert total==len(opening)+len(closing)+alone+medial
        summary.append([name,len(units),g,total,len(targets),alone,len(opening),len(closing),len(both),sum(len(s)>2 for s in both),medial,sum(s[1]=='G3' for s in opening),sum('G75' in s[1:-1] for s in longer) if g=='G75' else ''])
dump('positions.tsv','sample runs group occurrences runs_containing alone opens_longer closes_longer both both_with_interior medial_instances G3_after_open G75_medial_runs',summary)

both=[]
for w,s in allruns.items():
    if len(s)<2 or s[0]!='G75' or s[-1]!='G75':continue
    r=words[w]
    both.append([r['scan'],r['folio'],r['segment'],w,r['ink'],r['box'],r['before'],r['after'],int(w in hor),' '.join(s)])
dump('both.tsv','scan folio segment run ink box before after horizontal groups',both)

# Edge counts ignore word divisions. Only the actual outermost mark in each physical row is eligible.
rows=defaultdict(list)
for (scan,segment),ms in segments.items():
    for m in ms:
        if m['line'] is not None: rows[scan,m['line']].append(m)
edges=[]
for key,ms in rows.items():
    ms.sort(key=lambda m:(m['box'][0]+m['box'][2])/2)
    for edge,m in [('left',ms[0]),('right',ms[-1])]:
        if m['status']=='form' and not m['tentative']:
            edges.append([*key,edge,m['id'],m['code']])
dump('edges.tsv','scan line side ink group',edges)
for which in ['left','right']:
    selected=[r for r in edges if r[2]==which]
    print(which,len(selected),sum(r[4]=='G75' for r in selected))
latin=analysis/'germanic/alps/latin'
totals=[]
examples=[]
for r in csv.DictReader(open(latin/'works.tsv'),delimiter='\t'):
    file=latin/r['source']
    raw=file.read_text()
    tokens=[]
    for i,line in enumerate(raw.splitlines(),1):
        for m in re.finditer(r'[^\W\d_]+',unicodedata.normalize('NFC',line),re.UNICODE):
            a=m[0].lower()
            tokens.append(a)
            if a.startswith(('con','com','cum','cun')) and a.endswith('s'):
                examples.append([r['id'],i,m.start()+1,m[0]])
    for tag,prefs in [('con',('con',)),('broad',('con','com','cum','cun'))]:
        prefix=[t for t in tokens if t.startswith(prefs) and len(t)>3]
        count=lambda candidates,suffix:sum(t.endswith(suffix) and len(t)>len(suffix) for t in candidates)
        totals.append([r['id'],tag,len(tokens),len(prefix),tokens.count('cum'),count(tokens,'us'),sum(t.endswith(('us','os','is')) and len(t)>2 for t in tokens),count(tokens,'s'),count(prefix,'us'),count(prefix,'s'),sum(t.endswith('s') and len(t)>4 for t in prefix),sum(t.endswith(('cum','con','com','cun')) or t.endswith('s') for t in tokens),hashlib.sha256(file.read_bytes()).hexdigest()])
dump('latin.tsv','work prefix_rule words starts cum us us_os_is s both_us both_s both_s_interior s_or_cum_con_com_cun source_sha256',totals)
dump('latin-examples.tsv','work paragraph column original',examples)
print(*[r for r in summary if r[2]=='G75'],sep='\n')
print(*[r[:-1] for r in totals],sep='\n')

# Post hoc sensitivities. The extra m is a deliberately different convention.
extra=[]
for item in csv.DictReader(open(latin/'works.tsv'),delimiter='\t'):
    raw=(latin/item['source']).read_text()
    tokens=re.findall(r'[^\W\d_]+',unicodedata.normalize('NFC',raw).lower(),re.UNICODE)
    broad=('con','com','cum','cun')
    end=[t for t in tokens if len(t)>1 and t.endswith(('s','m'))]
    extra.append([item['id'],len(tokens),len(end),sum(len(t)>4 and t.startswith(broad) for t in end)])
dump('extra.tsv','work words s_or_m broad_both_s_or_m',extra)

prior=analysis/'grounding/zodiac130'
indices=defaultdict(list)
for r in csv.DictReader(open(prior/'runs.tsv'),delimiter='\t'):
    if r['role'] in ['label','ring']:
        w=int(r['word'])
        assert words[w]['scan']=='130'
        indices[r['role']].append(w)
res=[]
def report(tag,seq,n):
    res.append([tag,n,len(seq),sum(s[0]=='G75' for s in seq),sum(s[-1]=='G75' for s in seq),sum(len(s)==1 and s[0]=='G75' for s in seq),sum(len(s)>1 and s[0]==s[-1]=='G75' for s in seq)])
for role,ids in indices.items():
    report(role,[allruns[w] for w in ids if w in allruns],len(ids))
intervals=[]
for r in csv.DictReader(open(prior/'spaces.tsv'),delimiter='\t'):
    ids=list(map(int,r['refs'].split()))
    intervals.append([g for w in ids for g in allruns.get(w,())] if ids and all(w in allruns for w in ids) else [])
report('whole_intervals',[s for s in intervals if s],len(intervals))
dump('layout.tsv','sample indexed comparable initial_including_alone final_including_alone alone both_longer',res)
print(extra,res)
