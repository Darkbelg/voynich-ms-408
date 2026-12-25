"""D55. Exact-template replication, no photo or reading changes."""
import csv, json, subprocess
from collections import defaultdict, Counter
from itertools import groupby, product
from pathlib import Path

HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
CUR=A/'dictionary/10-review/visual/symbols/current'
SITES=HERE.parents[1]/'review/sites.tsv'
CLIPS={'early':range(4,114),'plant':(117,118,120,159,160,*range(165,175)),
       'pool':range(135,155)}
GROUP={n:k for k,ns in CLIPS.items() for n in ns}
SCANS=sorted(GROUP)
def read(p,sep='\t'):
    with open(p) as f:
        yield from csv.DictReader(f,delimiter=sep)
def selected(path,sep='\t'):
    # Source tables are in scan order. Do not continue into later sections.
    for r in read(path,sep):
        n=int(r['scan'])
        if n>174:break
        if n in GROUP:yield r
def save(p,fields,rows):
    with (HERE/p).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)

words={int(r['word']):r for r in selected(CUR/'words.tsv')}
positions=iter(selected(CUR/'locations.tsv'))
held={int(r['ink']) for r in selected(CUR/'held.tsv')}
outside={int(r['ink']) for r in selected(A/'parallel/outside.csv',',')}
codes={r['code'] for r in read(CUR/'key.tsv')}
runs=defaultdict(list)
with subprocess.Popen(['node', A/'parallel/inventory.cjs',*map(str,SCANS)],stdout=subprocess.PIPE) as p:
    for s in p.stdout:
        m=json.loads(s)
        row=next(positions)
        w=m['word']
        assert (int(row['ink']),row['code'],row['variant'],int(row['word']),row['status'])==(
            m['id'],m['code'] or '',m['variant'] or '',w,m['status'])
        assert not outside.intersection([m['id'],*m['aliases']])
        if words[w]['status']=='comparable':
            assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
        runs[w].append(m)
    assert p.wait()==0 and next(positions,None) is None

def seq(w):
    # G13 is one position even with its own slant and return metadata.
    return tuple(tuple(m.get(k) for k in ('code','variant','slants','returnVariant','contact')) for m in runs[w])
def mark(w):
    return runs[w][0]['id'] if w else ''
def line(w):
    m=runs[w][0]
    return (m['scan'],words[w]['segment'],m['line'])
def ready(w):
    return words[w]['status']=='comparable' and all(m['line'] is not None and m['line']==line(w)[2] for m in runs[w])
def firm(w):
    return not any(words[w][x].startswith('possible') for x in ('before','after'))
def scan(w):
    return runs[w][0]['scan']

# Assign template IDs to broad families. Exact observed details are mandatory at matching.
early={mark(w):w for w in runs if GROUP[scan(w)]=='early' and ready(w)}
families={}
seeds=defaultdict(list)
split=defaultdict(dict)
joined=defaultdict(dict)
for r in read(SITES):
    if (r['split_inner'],r['joined_inner'])!=('1','0'):continue
    a,b,c=[early[int(r[k])] for k in ('left','right','joined')]
    x,y,z=map(seq,(a,b,c))
    assert x[-1][0]==y[-1][0]=='G75'
    key=tuple(tuple(s[0] for s in t) for t in (x,y))
    assert tuple(s[0] for s in z)==key[0][:-1]+key[1]
    f=families.setdefault(key,len(families)+1)
    seeds[f].append((a,b,c,x[:-1]+y==z))
    split[x,y][f]=x[:-1]+y
    joined[z][f]=z
assert len(families)==20 and sum(map(len,seeds.values()))==154
save('families.tsv','family seed_left seed_right seed_joined old_pairs old_pairs_same_detail firm_old_pairs',
     [[f,*map(mark,v[0][:3]),len(v),sum(t[-1] for t in v),sum(all(firm(i) for i in t[:3]) for t in v)] for f,v in seeds.items()])

# Record every new opportunity. Preserve unresolved runs as barriers.
totals=Counter()
records=[]
hits=defaultdict(list)
eligible=defaultdict(set)
for f,rows in seeds.items():
    for a,b,c,_ in rows:
        eligible[f].add((a,b))
        eligible[f].add((c,))
for loc,g in groupby(runs,line):
    name=GROUP[loc[0]]
    row=list(g)
    for i,w in enumerate(row):
        if not ready(w):continue
        totals[name]+=1
        for width in (1,2):
            end=i+width-1
            if end>=len(row) or not ready(row[end]):continue
            block=tuple(row[i:end+1])
            templates=joined.get(seq(w),{}) if width==1 else split.get((seq(w),seq(row[end])),{})
            for f,detail in templates.items():
                if name=='early' and block not in eligible[f]:continue
                l=row[i-1] if i and ready(row[i-1]) else None
                r=row[end+1] if end+1<len(row) and ready(row[end+1]) else None
                certain=all(map(firm,block))
                kind='split' if width==2 else 'joined'
                hits[name,kind,f].append((w,l,r,detail,certain))
                records.append([name,f,kind,words[w]['folio'],*loc,mark(w),mark(row[end]) if width==2 else '',
                                 runs[row[end]][-1]['id'],int(certain),mark(l),mark(r),words[w]['before'],words[row[end]]['after']])
assert totals['early']==9141
save('locations.tsv','sample family form folio scan segment line first second last firm previous next before after',records)

def side(s,t):
    return '' if not s or not t else int(seq(s)==seq(t))
comparisons=[]
for a,b in [('plant','plant'),('pool','pool'),('plant','early'),('early','plant'),('pool','early'),('early','pool')]:
    for f in seeds:
        for (u,l,r,d,k),(v,x,y,e,h) in product(hits[a,'split',f],hits[b,'joined',f]):
            if scan(u)==scan(v) or d!=e:continue
            prev,nxt=side(l,x),side(r,y)
            comparisons.append([a,b,f,mark(u),mark(v),int(k and h),mark(l),mark(r),mark(x),mark(y),prev,nxt])
save('comparisons.tsv','split_sample joined_sample family split joined firm split_previous split_next joined_previous joined_next same_previous same_next',comparisons)

summary=[]
for target in ('plant','pool'):
    for secure in (False,True):
        def counts(kind):
            by_family=[sum(not secure or a[-1] for a in hits[target,kind,f]) for f in seeds]
            return sum(by_family),sum(n>0 for n in by_family)
        for category in ('fresh','vs_early'):
            batch=[r for r in comparisons if target in r[:2] and (r[0]==r[1])==(category=='fresh') and (not secure or r[5])]
            possible=[r for r in batch if '' not in r[-2:]]
            wins=[r for r in possible if r[-2:]==[1,1]]
            def byfamily(rows):return len({r[2] for r in rows})
            summary.append([target,category,'firm' if secure else 'all',totals[target],
                            *counts('split'),*counts('joined'),
                            len(batch),byfamily(batch),len(possible),byfamily(possible),len(wins),byfamily(wins),
                            *[q for n in (-2,-1) for q in (sum(r[n]!='' for r in batch),sum(r[n]==1 for r in batch))]])
save('summary.tsv','sample comparison boundaries runs split_sites split_families joined_sites joined_families pairs families two_sides families_two_sides exact exact_families previous_known previous_match next_known next_match',summary)
print((HERE/'summary.tsv').read_text())
print('Any side match:',[r for r in comparisons if 1 in r[-2:]][:15])

# Book references and boxes for each new target, retaining alias and split-part information.
new_first={mark(w):w for w in runs if GROUP[scan(w)]!='early' and ready(w)}
assert len(new_first)==totals['plant']+totals['pool']
spans=[]
for sample,f,kind,folio,scan_id,segment,row,first,part,last,*_ in records:
    if sample=='early':continue
    for ink in (first,part):
        if not ink:continue
        for m in runs[new_first[ink]]:
            spans.append([sample,f,kind,first,folio,scan_id,row,m['word'],m['id'],m['part'] or '',
                          ' '.join(map(str,m['aliases'])),*m['box'],m['variant'] or '',m.get('slants') if m.get('slants') is not None else '',
                          m.get('returnVariant') or '',m.get('contact') or ''])
save('details.tsv','sample family form first folio scan line run ink part aliases x1 y1 x2 y2 variant slants return_variant contact',spans)
